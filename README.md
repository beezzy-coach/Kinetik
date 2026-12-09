# ⚡ Kinetik

> Un **coach de forme open source** : Kinetik lit tes activités Strava et calcule chaque jour ta **forme**, ta **fatigue** et ta **fraîcheur**, puis t'alerte quand tu en fais trop, trop vite. Des règles explicites, pas de boîte noire.

**Kinetik est un projet "bac à sable" open source porté par [Beezzy](https://www.beezzy.fr)** : son objectif premier est de permettre à des consultants d'ESN de contribuer à des projets vitrines et de **monter en compétences sur un vrai projet full-stack Python / React orienté data**, ticket après ticket, avec revue de code.

Le squelette fonctionne déjà de bout en bout (base → API → calcul pandas → interface). Les fonctionnalités manquantes sont marquées dans le code par :

```python
# TODO: À implémenter par le développeur (KIN-0XX)
```

… et chaque `KIN-0XX` correspond à une User Story détaillée dans [BACKLOG.md](BACKLOG.md) et à une **issue GitHub** suivie sur le **kanban du projet**.

> 💡 **Pas besoin de compte Strava pour commencer.** L'API sert ~6 mois d'activités **factices** générées par le seed. Seuls les tickets d'intégration Strava (KIN-012, KIN-013, KIN-020) demandent de créer sa propre application Strava.

---

## 🧱 Stack

| Couche | Techno |
|---|---|
| Frontend | React 18, TypeScript, Vite, React Router |
| Backend | Python 3.12, FastAPI, Pydantic v2 |
| Data | pandas (séries temporelles, moyennes exponentielles) |
| Base de données | PostgreSQL 16, SQLAlchemy 2, Alembic |
| Tests | pytest (+ doctests), TestClient FastAPI |
| Infra locale | Docker Compose |
| Source de données | [API Strava v3](https://developers.strava.com/docs/reference/) (OAuth 2) |

## 🚀 Démarrage rapide

**Prérequis :** [Docker Desktop](https://www.docker.com/products/docker-desktop/) et Git. C'est tout.

```bash
git clone https://github.com/beezzy-coach/Kinetik.git
cd Kinetik
cp .env.example .env
docker compose up --build
```

Puis ouvrir :

| Service | URL |
|---|---|
| 🖥️ Application | http://localhost:5173 |
| 📘 API — doc interactive (Swagger) | http://localhost:8000/docs |
| 🔌 API — santé | http://localhost:8000/health |
| 📈 API — forme | http://localhost:8000/api/fitness?days=90 |
| 🗄️ Adminer (UI SQL) | http://localhost:8080 — système *PostgreSQL*, serveur `db`, utilisateur/mot de passe/base `kinetik` |

Au démarrage, le backend applique les migrations et injecte les **données de démo** : l'athlète fictive *Camille* (`demo@kinetik.dev`) et environ 180 jours de course, vélo, natation et marche.

### Sans Docker (optionnel)

```bash
# Terminal 1 — base de données seule
docker compose up db

# Terminal 2 — API
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements-dev.txt
alembic upgrade head && python -m app.seed
uvicorn app.main:app --reload

# Terminal 3 — frontend
cd frontend
npm install
npm run dev
```

> 💡 Si l'API n'est pas joignable, le frontend affiche des **données factices** (avec un bandeau d'avertissement) : vous pouvez travailler sur l'UI seule.

### Commandes utiles

```bash
cd backend && pytest                    # tests (dont les doctests de app/services)
cd backend && ruff check . && mypy app  # lint + typage
cd backend && alembic revision --autogenerate -m "..."   # nouvelle migration
cd frontend && npm run build            # build de production du front
docker compose exec backend pytest      # les tests, dans le conteneur
docker compose down -v                  # tout arrêter ET effacer la base
```

## 📚 Documentation

| Document | Contenu |
|---|---|
| [SPECIFICATIONS.md](SPECIFICATIONS.md) | Cahier des charges fonctionnel : personas, règles métier, périmètre, glossaire |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Architecture technique, modèle de données, API, algorithme de charge |
| [WIREFRAMES.md](WIREFRAMES.md) | Maquettes texte des écrans principaux et arbre de composants |
| [BACKLOG.md](BACKLOG.md) | User Stories classées par difficulté, avec estimation |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Comment prendre un ticket, conventions Git, revue de code, kanban |
| [docs/STRAVA.md](docs/STRAVA.md) | ⚠️ Règles d'utilisation de l'API Strava à respecter — **à lire avant KIN-012** |

## ✅ Ce qui est déjà fait / 🚧 ce qui reste à faire

| Fonctionnalité | État |
|---|---|
| Docker Compose (PostgreSQL, API, front, Adminer) | ✅ |
| `GET /health` avec vérification de la base | ✅ |
| Modèles `User`, `Activity`, `StravaToken` + migration Alembic + seed factice | ✅ |
| Calcul de charge (TRIMP de Banister), forme (CTL) et fatigue (ATL) avec pandas | ✅ |
| `GET /api/activities`, `GET /api/fitness` + alerte « progression trop rapide » | ✅ |
| Pages Accueil, Tableau de bord (graphique SVG), Activités, Réglages | ✅ (partielles) |
| Fraîcheur (TSB), charge sans cardio, alertes fatigue | 🚧 KIN-003, KIN-008, KIN-009 |
| Authentification (inscription, connexion, JWT) | 🚧 KIN-010, KIN-011 |
| Connexion Strava (OAuth) et synchronisation des activités | 🚧 KIN-012, KIN-013, KIN-020 |
| Bilan hebdomadaire, profil physiologique, semaine conseillée | 🚧 KIN-014, KIN-016, KIN-021 |
| Sécurité des jetons et suppression des données | 🚧 KIN-019 |
| CI GitHub Actions | 🚧 KIN-022 |

## 💬 Communication

L'équipe échange dans **[Discussions](https://github.com/beezzy-coach/Kinetik/discussions)** (annonces, questions techniques, entraide, idées, points hebdo, sondages). Commencez par le [message de bienvenue](https://github.com/beezzy-coach/Kinetik/discussions/52) et présentez-vous ! Les règles d'usage sont dans [CONTRIBUTING.md](CONTRIBUTING.md).

## 🤝 Contribuer

Lisez [CONTRIBUTING.md](CONTRIBUTING.md), choisissez un ticket `good first issue` dans la colonne **À faire** du kanban et lancez-vous !

## 📄 Licence

MIT. Kinetik n'est ni affilié à Strava, ni approuvé par Strava.
