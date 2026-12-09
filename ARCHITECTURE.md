# Architecture technique — Kinetik

> Ce document décrit l'état **actuel** du squelette et la **cible** visée par le backlog.

## 1. Vue d'ensemble

```
 ┌──────────────┐   HTTPS / JSON    ┌──────────────────────────┐   SQL    ┌──────────────┐
 │  Navigateur  │ ────────────────▶ │  API FastAPI (Python)    │ ───────▶ │ PostgreSQL 16│
 │ React + Vite │ ◀──────────────── │  routers → services      │ ◀─────── │              │
 └──────────────┘                   │  (pandas)                │          └──────────────┘
                                    └────────────┬─────────────┘
                                                 │ OAuth 2 + REST (KIN-012/013)
                                                 ▼
                                        ┌──────────────────┐
                                        │  API Strava v3   │──▶ webhooks (KIN-020)
                                        └──────────────────┘
```

### Points d'attention

- **Toute la logique métier de calcul vit dans `app/services/`**, sans dépendance à FastAPI ni à la base. Ça la rend testable en isolation (et lisible par des débutants).
- **Isolation des données par utilisateur** (règle R-01) : chaque requête SQL sur `activities` filtre sur `user_id = utilisateur courant`. Une revue de code doit le vérifier systématiquement.
- Tant que l'authentification n'existe pas, `get_current_user` renvoie l'utilisatrice de démo (id 1).

## 2. Choix techniques

| Choix | Pourquoi |
|---|---|
| **FastAPI** | Typage natif, validation Pydantic, doc Swagger générée automatiquement (`/docs`). |
| **pandas** | Les indicateurs sont des séries temporelles : `groupby`, `reindex`, `resample`, `shift` couvrent 90 % du besoin. |
| **SQLAlchemy 2 + Alembic** | ORM standard de l'écosystème Python, migrations versionnées. |
| **PostgreSQL** | Robuste, gratuit ; prêt pour du partitionnement ou TimescaleDB si les volumes grossissent. |
| **React + Vite** | Démarrage instantané, TypeScript strict, pas de framework serveur à apprendre en plus. |
| **Graphique SVG fait main** | Pas de dépendance ; les juniors voient comment un graphique est construit (KIN-015 l'enrichit). |

## 3. Arborescence

```
Kinetik/
├── docker-compose.yml          # db, backend, frontend, adminer
├── .env.example
├── docs/STRAVA.md              # règles d'utilisation de l'API Strava
├── backend/
│   ├── app/
│   │   ├── main.py             # création de l'app FastAPI, CORS, routers
│   │   ├── models.py           # User, Activity, StravaToken (SQLAlchemy)
│   │   ├── schemas.py          # schémas Pydantic d'entrée / sortie
│   │   ├── seed.py             # données de démo factices (déterministes)
│   │   ├── core/
│   │   │   ├── config.py       # variables d'environnement (pydantic-settings)
│   │   │   ├── db.py           # engine, session, get_db
│   │   │   └── auth.py         # get_current_user (démo → JWT en KIN-010)
│   │   ├── routers/            # une route = une fonction courte qui délègue aux services
│   │   │   ├── health.py  activities.py  fitness.py  auth.py  strava.py
│   │   └── services/           # logique métier pure, testée unitairement
│   │       ├── training_load.py   # TRIMP, charges journalières, CTL / ATL / TSB
│   │       └── alerts.py          # moteur de règles R-04 à R-06
│   ├── alembic/versions/       # migrations
│   └── tests/
└── frontend/
    └── src/
        ├── App.tsx             # routes
        ├── pages/              # Home, Dashboard, Activities, Settings
        ├── components/         # Header, FitnessChart, AlertList, StatTile, ActivityTable…
        ├── lib/                # api.ts (avec repli sur données factices), format.ts, mockData.ts
        └── types/api.ts        # miroir des schémas Pydantic
```

## 4. Modèle de données

```
┌──────────────────────┐        ┌───────────────────────────────┐
│ users                │ 1    * │ activities                    │
├──────────────────────┤────────├───────────────────────────────┤
│ id            PK     │        │ id                  PK        │
│ email         UNIQUE │        │ user_id             FK users  │
│ password_hash        │        │ strava_id           UNIQUE ?  │
│ first_name           │        │ name, sport_type              │
│ hr_rest, hr_max      │        │ start_date          INDEX     │
│ sex (M|F)            │        │ moving_time_s, distance_m     │
│ created_at           │        │ total_elevation_gain_m        │
└──────────┬───────────┘        │ average_heartrate   NULL ?    │
           │ 1                  │ load (TRIMP calculé)          │
           │                    └───────────────────────────────┘
           │ 0..1
┌──────────┴───────────┐
│ strava_tokens        │   jetons OAuth ; chiffrés au repos en KIN-019
├──────────────────────┤
│ user_id   PK, FK     │
│ athlete_id UNIQUE    │
│ access_token         │
│ refresh_token        │
│ expires_at, scope    │
└──────────────────────┘
```

Les noms de champs d'`activities` reprennent ceux de la `SummaryActivity` Strava pour que l'import (KIN-013) soit un simple mapping.

**Évolution (KIN-017)** : une table `daily_fitness (user_id, day, load, ctl, atl, tsb)` servira de cache, pour ne recalculer que les jours postérieurs à la dernière activité importée.

## 5. Algorithme de charge

```
activités ──▶ activity_load() ──▶ daily_loads() ──▶ fitness_series() ──▶ compute_alerts()
             TRIMP par séance    somme par jour,      CTL, ATL (boucle      règles R-04..R-06
                                 jours vides = 0      exponentielle), TSB
```

1. **TRIMP de Banister** : `durée_min × ratio × a × e^(b × ratio)` avec `ratio = (FC_moy − FC_repos) / (FC_max − FC_repos)`, `a, b = 0,64 ; 1,92` (homme) ou `0,86 ; 1,67` (femme).
2. **Charges journalières** : un `groupby` par jour puis un `reindex` sur toute la période, pour que les jours de repos comptent (charge 0).
3. **CTL / ATL** : `X(j) = X(j−1) + (charge(j) − X(j−1)) / τ`, avec τ = 42 et 7, en partant de 0.
4. **TSB** : `CTL(j−1) − ATL(j−1)` (KIN-003).
5. L'API calcule sur `jours affichés + 90 jours` de préchauffage, sinon la CTL démarrerait artificiellement à 0 au début du graphique.

## 6. API REST

| Méthode | Route | Description | État |
|---|---|---|---|
| GET | `/health` | Santé de l'API et de la base | ✅ |
| GET | `/api/activities?limit=` | Activités de l'utilisateur courant | ✅ (filtres : KIN-005) |
| GET | `/api/activities/{id}` | Détail d'une activité | 🚧 KIN-004 |
| GET | `/api/fitness?days=` | Points CTL / ATL / TSB, ramp rate, alertes | ✅ (TSB : KIN-003) |
| GET | `/api/fitness/weekly` | Volume par semaine ISO | 🚧 KIN-014 |
| POST | `/api/auth/register` · `/login` · GET `/me` | Authentification JWT | 🚧 KIN-010 |
| PATCH | `/api/me/profile` | Profil physiologique + recalcul | 🚧 KIN-016 |
| GET | `/api/strava/status` | Mode démo / configuré / connecté | ✅ (partiel) |
| GET | `/api/strava/connect` · `/callback` | OAuth Strava | 🚧 KIN-012 |
| POST | `/api/strava/sync` | Import des nouvelles activités | 🚧 KIN-013 |
| DELETE | `/api/strava` | Déconnexion + suppression des données | 🚧 KIN-019 |
| GET/POST | `/api/strava/webhook` | Abonnement et événements push | 🚧 KIN-020 |

### Codes de statut utilisés

`200` OK · `201` créé · `204` supprimé · `400`/`422` validation · `401` non connecté · `404` introuvable **ou appartenant à un autre utilisateur** · `501` pas encore implémenté · `503` base indisponible.

### Cheminement d'une requête

`router` (validation des paramètres, dépendances `get_db` / `get_current_user`) → requête SQLAlchemy filtrée sur l'utilisateur → `services/` (calcul pur) → schéma Pydantic de sortie.

## 7. Authentification (cible, KIN-010 / KIN-011)

- Mot de passe haché avec `passlib[bcrypt]`.
- JWT HS256 signé avec `JWT_SECRET`, contenant `sub` (id utilisateur), valable 24 h.
- Le front stocke le jeton en mémoire + `sessionStorage` et l'envoie dans `Authorization: Bearer`.
- `get_current_user` décode le jeton ; absent ou invalide → `401`.

## 8. Configuration

Toutes les variables sont listées et commentées dans [.env.example](.env.example). Les secrets Strava sont **personnels à chaque développeur** (chacun crée sa propre application Strava) et ne sont jamais commités.

## 9. Stratégie de tests

| Niveau | Outil | Exemple |
|---|---|---|
| Unitaire (services) | pytest + doctests | `tests/test_training_load.py` : TRIMP, charges, CTL/ATL, alertes |
| API | `fastapi.testclient` + `dependency_overrides` | `tests/test_health.py` : base simulée |
| Intégration Strava | `respx` / `httpx.MockTransport` | KIN-013 : pagination, quotas, rafraîchissement du jeton |
| Front | Vitest + Testing Library | KIN-018 |

Les tests marqués `@pytest.mark.skip(reason="KIN-0XX ...")` décrivent le comportement attendu d'un ticket : retirez le `skip` quand vous le traitez.

## 10. Évolutions envisagées

- Cache `daily_fitness` et recalcul incrémental (KIN-017).
- Webhooks Strava plutôt que synchronisation manuelle (KIN-020).
- Tâches de fond (import initial long) avec une file (RQ / Celery) si besoin.
- Déploiement (Render, Fly.io ou Scaleway) avec base managée.
