# Backlog initial — Kinetik

> Chaque ticket existe aussi en **issue GitHub** et sur le **kanban** du projet (onglet *Projects* du dépôt).
> Dans le code, `grep -rn "KIN-0XX" .` montre les endroits où intervenir.

| Niveau | Pour qui | Tickets | Total |
|---|---|---|---|
| 🟢 Débutant (good first issue) | Premiers pas : une seule couche, peu de fichiers | KIN-001, KIN-002, KIN-003, KIN-004, KIN-006, KIN-007 | 7 j |
| 🟡 Intermédiaire | Une fonctionnalité complète, souvent front + back | KIN-005, KIN-008, KIN-009, KIN-010, KIN-011, KIN-012, KIN-013, KIN-014, KIN-015, KIN-016 | 30 j |
| 🔴 Avancé | Performance, sécurité, intégrations, DevOps | KIN-017, KIN-018, KIN-019, KIN-020, KIN-021, KIN-022 | 22 j |

**Total estimé : 59 jours-développeur.**

**Ordre conseillé :** KIN-003 → KIN-009 → KIN-010 → KIN-011 → KIN-012 → KIN-013 → KIN-019. Le reste peut se faire en parallèle.

### Dépendances principales

```
KIN-003 (TSB) ──▶ KIN-009 (alertes fatigue) ──┐
KIN-014 (bilan hebdo) ────────────────────────┴──▶ KIN-021 (semaine conseillée)
KIN-010 (auth API) ──▶ KIN-011 (auth front)
      └──▶ KIN-012 (OAuth Strava) ──▶ KIN-013 (sync) ──▶ KIN-020 (webhooks)
                      └──▶ KIN-019 (jetons chiffrés, suppression)
KIN-022 (CI) ──▶ KIN-018 (types OpenAPI + tests front)
```

---

## 🟢 Débutant (good first issue)

### [KIN-001] Créer une page 404 personnalisée

**Labels :** `good first issue` `niveau: débutant` `frontend` `estimation: 1j`

**User Story**
> En tant que **visiteur**, je veux voir une page claire quand je me trompe d'URL, afin de retrouver facilement mon chemin.

**Critères d'acceptation**
- [ ] Étant donné une URL inexistante (ex. `/abc`), quand je l'ouvre, alors une page « Hors parcours ! 🏃💨 » s'affiche.
- [ ] La page contient un bouton vers `/tableau-de-bord` et un lien vers l'accueil.
- [ ] Le Header et le pied de page restent visibles.
- [ ] La page est lisible sur mobile (360 px).

**Fichiers concernés :** `frontend/src/pages/NotFoundPage.tsx` (à créer), `frontend/src/App.tsx`
**💡 Indices :** route `path="*"` de React Router ; maquette : WIREFRAMES.md §6.

---

### [KIN-002] Afficher l'allure ou la vitesse selon le sport

**Labels :** `good first issue` `niveau: débutant` `frontend` `estimation: 1j`

**User Story**
> En tant que **sportif**, je veux voir mon allure dans l'unité de mon sport, afin de comparer mes séances d'un coup d'œil.

**Critères d'acceptation**
- [ ] `formatPace(10000, 3000, "Run")` renvoie `5'00"/km`.
- [ ] `formatPace(30000, 3600, "Ride")` renvoie `30,0 km/h` (virgule française).
- [ ] `formatPace(1000, 1200, "Swim")` renvoie `2'00"/100 m`.
- [ ] Distance nulle → `—`.
- [ ] La colonne « Allure » de `ActivityTable` utilise la fonction.

**Fichiers concernés :** `frontend/src/lib/format.ts`, `frontend/src/components/ActivityTable.tsx`
**💡 Indices :** attention à l'arrondi des secondes : `4'60"` ne doit jamais apparaître.

---

### [KIN-003] Calculer la fraîcheur (TSB)

**Labels :** `good first issue` `niveau: débutant` `backend` `data` `estimation: 1j`
**Spécifications :** R-03, F-21

**User Story**
> En tant que **sportif**, je veux connaître ma fraîcheur du jour, afin de savoir si je suis reposé avant une course.

**Critères d'acceptation**
- [ ] La colonne `tsb` de `fitness_series` vaut `CTL(veille) − ATL(veille)`.
- [ ] Le premier jour, `tsb` vaut 0.
- [ ] Le test `test_tsb_is_yesterday_ctl_minus_yesterday_atl` n'est plus `skip` et passe.
- [ ] La tuile « Fraîcheur » du tableau de bord affiche une valeur non nulle avec les données de démo.

**Fichiers concernés :** `backend/app/services/training_load.py`, `backend/tests/test_training_load.py`
**💡 Indices :** `Series.shift(1)` puis `fillna(0)`. Règle R-03.

---

### [KIN-004] API — Détail d'une activité

**Labels :** `good first issue` `niveau: débutant` `backend` `estimation: 1j`
**Spécifications :** R-01

**User Story**
> En tant que **sportif**, je veux consulter le détail d'une séance, afin de comprendre sa charge.

**Critères d'acceptation**
- [ ] `GET /api/activities/{id}` renvoie `200` et l'activité si elle appartient à l'utilisateur courant.
- [ ] Une activité inexistante **ou appartenant à un autre utilisateur** renvoie `404` (jamais `403`, règle R-01).
- [ ] Deux tests couvrent ces cas (base simulée par `dependency_overrides`, comme `test_health.py`).

**Fichiers concernés :** `backend/app/routers/activities.py`, `backend/tests/`
**💡 Indices :** `db.get(Activity, activity_id)` puis vérifier `user_id`.

---

### [KIN-006] Lien « Pourquoi ? » sur chaque alerte

**Labels :** `good first issue` `niveau: débutant` `frontend` `documentation` `estimation: 1j`
**Spécifications :** F-23

**User Story**
> En tant que **sportif**, je veux comprendre pourquoi une alerte s'affiche, afin de faire confiance à l'outil.

**Critères d'acceptation**
- [ ] Chaque alerte affiche un lien « Pourquoi ? ».
- [ ] Le lien ouvre une explication (modale ou page `/aide#<code>`) : la règle, le seuil, et un conseil.
- [ ] Les textes couvrent `RAMP_RATE_HIGH`, `FATIGUE` et `INACTIVITY`.
- [ ] La modale se ferme avec Échap et rend le focus au lien.

**Fichiers concernés :** `frontend/src/components/AlertList.tsx`, nouveau composant
**💡 Indices :** les seuils sont dans SPECIFICATIONS.md §5.

---

### [KIN-007] Rendre l'interface responsive (menu burger, cartes)

**Labels :** `good first issue` `niveau: débutant` `frontend` `accessibilité` `estimation: 2j`

**User Story**
> En tant que **sportif sur mobile**, je veux utiliser Kinetik sur mon téléphone, afin de consulter ma forme après une séance.

**Critères d'acceptation**
- [ ] Sous 640 px, la navigation passe dans un menu burger accessible (`aria-expanded`).
- [ ] Sous 640 px, le tableau des activités devient une liste de cartes.
- [ ] Aucun défilement horizontal à 360 px sur toutes les pages.

**Fichiers concernés :** `frontend/src/components/Header.tsx`, `frontend/src/styles.css`, `ActivityTable.tsx`
**💡 Indices :** maquettes mobiles dans WIREFRAMES.md §2 et §3.

---


## 🟡 Intermédiaire

### [KIN-005] Filtrer et paginer les activités

**Labels :** `niveau: intermédiaire` `backend` `frontend` `estimation: 3j`

**User Story**
> En tant que **sportif**, je veux filtrer mes activités par sport et par période, afin de retrouver une séance rapidement.

**Critères d'acceptation**
- [ ] `GET /api/activities?sport_type=Run&from=2026-10-01&to=2026-10-31` filtre côté SQL.
- [ ] Pagination par curseur : `?before=<id>&limit=20` ; la réponse permet de savoir s'il reste des pages.
- [ ] Dates invalides → `422`.
- [ ] Le front propose un select « Sport », deux champs date et un bouton « Charger plus ».
- [ ] Tests API sur chaque filtre.

**Fichiers concernés :** `backend/app/routers/activities.py`, `frontend/src/components/ActivityTable.tsx`, `frontend/src/pages/ActivitiesPage.tsx`
**💡 Indices :** maquette : WIREFRAMES.md §3.

---

### [KIN-008] Estimer la charge des séances sans cardio

**Labels :** `niveau: intermédiaire` `backend` `data` `estimation: 2j`
**Spécifications :** R-07, F-20

**User Story**
> En tant que **triathlète qui nage sans cardio**, je veux que mes séances de natation comptent dans ma charge, afin d'avoir une vue complète.

**Critères d'acceptation**
- [ ] Sans FC, charge = durée (min) × coefficient du sport (règle R-07).
- [ ] Les coefficients sont dans un dictionnaire unique, documenté, avec une valeur par défaut.
- [ ] Le test `test_activity_without_heartrate_has_estimated_load` n'est plus `skip`.
- [ ] Un test par sport + un test « sport inconnu ».

**Fichiers concernés :** `backend/app/services/training_load.py`, `backend/tests/test_training_load.py`

---

### [KIN-009] Alertes de fatigue et d'inactivité

**Labels :** `niveau: intermédiaire` `backend` `data` `estimation: 2j`
**Dépend de :** KIN-003 · **Spécifications :** R-05, R-06

**User Story**
> En tant que **sportif**, je veux être prévenu quand je suis trop fatigué ou que je reprends après une coupure, afin d'éviter la blessure.

**Critères d'acceptation**
- [ ] TSB ≤ −20 → alerte `FATIGUE` warning ; TSB ≤ −30 → danger (règle R-05).
- [ ] Aucune activité depuis 10 jours → alerte `INACTIVITY` info (règle R-06).
- [ ] Les seuils sont des constantes nommées.
- [ ] Tests avec des séries construites à la main pour chaque seuil (valeur limite incluse).

**Fichiers concernés :** `backend/app/services/alerts.py`, `backend/tests/`

---

### [KIN-010] API — Inscription et connexion (bcrypt + JWT)

**Labels :** `niveau: intermédiaire` `backend` `sécurité` `estimation: 4j`
**Spécifications :** F-01, F-02

**User Story**
> En tant que **visiteur**, je veux créer un compte et me connecter, afin de retrouver mes données.

**Critères d'acceptation**
- [ ] `POST /api/auth/register` `{ email, password, first_name }` → `201`, sans `password_hash` dans la réponse.
- [ ] Email déjà utilisé → `409` ; mot de passe < 8 caractères ou email invalide → `422`.
- [ ] `POST /api/auth/login` → `{ access_token, token_type: "bearer" }` ; identifiants faux → `401` générique.
- [ ] JWT HS256 avec `sub` = id, signé avec `JWT_SECRET`, valable 24 h.
- [ ] `get_current_user` lit le jeton ; absent/invalide → `401`.
- [ ] `GET /api/auth/me` renvoie l'utilisateur.
- [ ] Le seed utilise un vrai hash ; le mot de passe de démo est documenté dans le README.
- [ ] Tests : inscription OK, doublon, login OK/KO, `/me` sans jeton.

**Fichiers concernés :** `backend/app/routers/auth.py`, `backend/app/core/auth.py`, `backend/app/seed.py`, `requirements.txt`
**💡 Indices :** `passlib[bcrypt]`, `PyJWT`. Voir ARCHITECTURE.md §7.

---

### [KIN-011] Frontend — Connexion, session et routes protégées

**Labels :** `niveau: intermédiaire` `frontend` `sécurité` `estimation: 3j`
**Dépend de :** KIN-010 · **Spécifications :** F-01, F-02

**User Story**
> En tant que **sportif**, je veux me connecter depuis l'interface, afin d'accéder à mon tableau de bord.

**Critères d'acceptation**
- [ ] Page `/connexion` avec onglets « Se connecter » / « Créer un compte » (WIREFRAMES.md §5).
- [ ] Le jeton est stocké en `sessionStorage` et envoyé dans `Authorization: Bearer` par `lib/api.ts`.
- [ ] Les pages Tableau de bord, Activités, Réglages redirigent vers `/connexion` sans session.
- [ ] Une réponse `401` déconnecte et redirige.
- [ ] Bouton « Déconnexion » dans le Header.

**Fichiers concernés :** `frontend/src/lib/api.ts`, `frontend/src/pages/LoginPage.tsx` (à créer), `App.tsx`, `Header.tsx`

---

### [KIN-012] Connecter un compte Strava (OAuth 2)

**Labels :** `niveau: intermédiaire` `backend` `frontend` `strava` `sécurité` `estimation: 4j`
**Dépend de :** KIN-010 · **Spécifications :** F-10, R-09

**User Story**
> En tant que **sportif**, je veux connecter mon compte Strava en un clic, afin de ne pas saisir mes séances à la main.

**Critères d'acceptation**
- [ ] `GET /api/strava/connect` redirige vers l'autorisation Strava avec `scope=read,activity:read` et un `state` anti-CSRF.
- [ ] `GET /api/strava/callback` vérifie `state`, échange le `code`, enregistre un `StravaToken`, redirige vers `/reglages?strava=ok`.
- [ ] Refus de l'utilisateur ou `state` invalide → redirection avec un message d'erreur, rien n'est enregistré.
- [ ] `/api/strava/status` renvoie `connected: true` quand un jeton existe.
- [ ] Le bouton officiel « Connect with Strava » remplace le bouton provisoire (charte Strava).
- [ ] Les appels HTTP à Strava sont mockés dans les tests (`respx`).

**Fichiers concernés :** `backend/app/routers/strava.py`, `backend/app/services/strava_client.py` (à créer), `frontend/src/pages/SettingsPage.tsx`
**💡 Indices :** lire **docs/STRAVA.md** en entier avant de commencer.

---

### [KIN-013] Synchroniser les activités Strava

**Labels :** `niveau: intermédiaire` `backend` `strava` `data` `estimation: 4j`
**Dépend de :** KIN-012 · **Spécifications :** F-11, F-12

**User Story**
> En tant que **sportif**, je veux importer mes nouvelles séances, afin que ma forme soit à jour.

**Critères d'acceptation**
- [ ] `POST /api/strava/sync` rafraîchit le jeton s'il expire dans moins d'une heure (et remplace le refresh token).
- [ ] Appelle `GET /athlete/activities` page par page (`per_page=100`, `after=<dernière activité connue>`).
- [ ] Upsert par `strava_id` : relancer la synchro ne crée aucun doublon.
- [ ] La charge est calculée pour chaque activité importée.
- [ ] Les quotas Strava (`X-RateLimit-*`) sont respectés : arrêt propre et message si la limite est proche.
- [ ] Bouton « Synchroniser » sur la page Activités avec état de chargement.
- [ ] Tests : pagination, doublon, jeton expiré, quota atteint (réponses mockées).

**Fichiers concernés :** `backend/app/routers/strava.py`, `backend/app/services/strava_client.py`, `frontend/src/pages/ActivitiesPage.tsx`

---

### [KIN-014] Bilan hebdomadaire (API + graphique en barres)

**Labels :** `niveau: intermédiaire` `backend` `frontend` `data` `estimation: 3j`
**Spécifications :** F-24

**User Story**
> En tant que **sportif**, je veux voir mon volume semaine par semaine, afin de repérer mes semaines trop chargées.

**Critères d'acceptation**
- [ ] `GET /api/fitness/weekly?weeks=12` renvoie, par semaine ISO : charge, durée, distance, nombre de séances.
- [ ] Les semaines sans activité sont présentes (valeurs à 0).
- [ ] Calcul avec pandas (`resample("W-MON")`), testé unitairement.
- [ ] Graphique en barres SVG sur le tableau de bord avec un sélecteur charge / durée / distance.

**Fichiers concernés :** `backend/app/services/training_load.py`, `backend/app/routers/fitness.py`, nouveau composant front

---

### [KIN-015] Graphique de forme : infobulle et barres de charge

**Labels :** `niveau: intermédiaire` `frontend` `data` `accessibilité` `estimation: 2j`

**User Story**
> En tant que **sportif**, je veux lire la valeur exacte d'un jour sur la courbe, afin de comprendre l'effet d'une séance.

**Critères d'acceptation**
- [ ] Au survol (ou au focus clavier), une infobulle affiche le jour, CTL, ATL et TSB.
- [ ] Des barres de charge quotidienne apparaissent en arrière-plan, discrètes.
- [ ] Une ligne verticale suit la souris.
- [ ] Un tableau des valeurs, masqué visuellement, est disponible pour les lecteurs d'écran.

**Fichiers concernés :** `frontend/src/components/FitnessChart.tsx`

---

### [KIN-016] Profil physiologique et recalcul des charges

**Labels :** `niveau: intermédiaire` `backend` `frontend` `data` `estimation: 3j`
**Spécifications :** F-03, F-04

**User Story**
> En tant que **sportif**, je veux renseigner ma FC de repos et ma FC max, afin que ma charge soit juste.

**Critères d'acceptation**
- [ ] `PATCH /api/me/profile` `{ hr_rest, hr_max, sex }` avec validation (30 ≤ repos < max ≤ 230).
- [ ] Après modification, la charge de toutes les activités de l'utilisateur est recalculée en une transaction.
- [ ] Formulaire dans Réglages (WIREFRAMES.md §4) avec message de confirmation.
- [ ] Tests : validation, recalcul effectif.

**Fichiers concernés :** `backend/app/routers/` (nouveau `me.py`), `frontend/src/pages/SettingsPage.tsx`

---


## 🔴 Avancé

### [KIN-017] Cache des indicateurs et recalcul incrémental

**Labels :** `niveau: avancé` `backend` `base de données` `data` `performance` `estimation: 4j`
**Spécifications :** Exigences non fonctionnelles

**User Story**
> En tant que **sportif avec des années d'historique**, je veux un tableau de bord qui s'affiche instantanément, afin de ne pas attendre.

**Critères d'acceptation**
- [ ] Nouvelle table `daily_fitness (user_id, day, load, ctl, atl, tsb)` + migration Alembic.
- [ ] Après un import, seuls les jours à partir de la plus ancienne activité modifiée sont recalculés (valeur initiale = jour précédent).
- [ ] `GET /api/fitness` lit le cache ; résultat identique au calcul complet (test de non-régression).
- [ ] Benchmark documenté : 2 ans d'historique en moins de 300 ms.

**Fichiers concernés :** `backend/app/services/training_load.py` (`_exponential_average`), `models.py`, `alembic/versions/`
**💡 Indices :** vérifier la politique Strava sur la durée de conservation (docs/STRAVA.md).

---

### [KIN-018] Types TypeScript générés depuis l'OpenAPI + tests front

**Labels :** `niveau: avancé` `frontend` `tests` `devops` `estimation: 3j`
**Dépend de :** KIN-022

**User Story**
> En tant que **développeur**, je veux que les types du front suivent automatiquement l'API, afin d'éviter les décalages silencieux.

**Critères d'acceptation**
- [ ] Script `npm run gen:api` qui génère `src/types/api.gen.ts` depuis `http://localhost:8000/openapi.json` (openapi-typescript).
- [ ] `src/types/api.ts` réexporte les types générés.
- [ ] Vitest + Testing Library installés ; tests de `format.ts` et d'`AlertList`.
- [ ] La CI vérifie que les types générés sont à jour.

**Fichiers concernés :** `frontend/package.json`, `frontend/src/types/`

---

### [KIN-019] Sécuriser les jetons Strava et supprimer les données

**Labels :** `niveau: avancé` `backend` `strava` `sécurité` `estimation: 3j`
**Dépend de :** KIN-012 · **Spécifications :** F-05, F-13, R-08

**User Story**
> En tant que **sportif**, je veux pouvoir déconnecter Strava et effacer mes données, afin de garder le contrôle sur ma vie privée.

**Critères d'acceptation**
- [ ] `access_token` et `refresh_token` sont chiffrés au repos (Fernet, clé dans `.env`).
- [ ] `DELETE /api/strava` révoque l'accès (`POST /oauth/deauthorize`), supprime le jeton et toutes les activités importées.
- [ ] `DELETE /api/me` supprime le compte et toutes les données.
- [ ] Bouton « Déconnecter et supprimer mes données » avec confirmation.
- [ ] Tests : chiffrement aller-retour, suppression complète.

**Fichiers concernés :** `backend/app/models.py`, `backend/app/routers/strava.py`, `frontend/src/pages/SettingsPage.tsx`

---

### [KIN-020] Synchronisation automatique par webhooks Strava

**Labels :** `niveau: avancé` `backend` `strava` `devops` `estimation: 5j`
**Dépend de :** KIN-013 · **Spécifications :** F-14

**User Story**
> En tant que **sportif**, je veux que mes séances apparaissent sans cliquer, afin de voir ma forme juste après l'entraînement.

**Critères d'acceptation**
- [ ] `GET /api/strava/webhook` répond au défi de validation (`hub.challenge`).
- [ ] `POST /api/strava/webhook` traite les événements `create`, `update`, `delete` d'activité et `deauthorize` d'athlète.
- [ ] Le traitement est asynchrone (tâche de fond) et idempotent.
- [ ] Guide de test local documenté (tunnel type ngrok / cloudflared).
- [ ] Tests avec des événements simulés.

**Fichiers concernés :** `backend/app/routers/strava.py`, `docs/STRAVA.md`

---

### [KIN-021] « Ma semaine conseillée » : planificateur à règles

**Labels :** `niveau: avancé` `backend` `frontend` `data` `estimation: 5j`
**Dépend de :** KIN-009, KIN-014 · **Spécifications :** F-25, R-02

**User Story**
> En tant que **sportif**, je veux savoir combien m'entraîner la semaine prochaine, afin de progresser sans me blesser.

**Critères d'acceptation**
- [ ] Charge cible = charge moyenne des 4 dernières semaines × facteur (1,05 à 1,10), plafonnée par la règle de progression.
- [ ] Toutes les 4 semaines, ou si TSB ≤ −25, une semaine de récupération (−30 à −40 %) est proposée.
- [ ] Répartition suggérée en séances (longue / qualité / facile) selon le sport principal.
- [ ] Chaque recommandation affiche la règle qui la justifie (**pas d'IA**, règle R-02).
- [ ] Carte « Ma semaine conseillée » sur le tableau de bord ; moteur testé unitairement.

**Fichiers concernés :** `backend/app/services/planner.py` (à créer), route + composant front

---

### [KIN-022] Intégration continue GitHub Actions

**Labels :** `niveau: avancé` `devops` `tests` `estimation: 2j`

**User Story**
> En tant que **développeur**, je veux que chaque PR soit vérifiée automatiquement, afin de fusionner sereinement.

**Critères d'acceptation**
- [ ] Workflow sur chaque PR : `ruff`, `mypy`, `pytest` (avec un service PostgreSQL) côté backend.
- [ ] `npm ci && npm run build` côté frontend (après ajout d'un `package-lock.json`).
- [ ] Cache pip et npm.
- [ ] Badge de statut dans le README ; règle de protection de `main` documentée dans CONTRIBUTING.md.

**Fichiers concernés :** `.github/workflows/ci.yml` (à créer)
