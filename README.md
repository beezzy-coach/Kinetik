# ⚡ Kinetik

> Un **coach de forme open source** : Kinetik lit tes activités Strava et calcule chaque jour ta **forme**, ta **fatigue** et ta **fraîcheur**, puis t'alerte quand tu en fais trop, trop vite. Des règles explicites, pas de boîte noire.

**Kinetik est un projet open source** développé ticket après ticket, avec une revue de code systématique.

Le squelette fonctionne déjà de bout en bout (base → API → calcul pandas → interface). Les fonctionnalités manquantes sont marquées dans le code par :

```python
# TODO: À implémenter par le développeur (KIN-0XX)
```

… et chaque `KIN-0XX` correspond à une User Story détaillée dans le [backlog du wiki](https://github.com/beezzy-coach/Kinetik/wiki/Backlog) et à une **issue GitHub** suivie sur le **kanban du projet**.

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

Toute la documentation du projet vit dans le **[wiki](https://github.com/beezzy-coach/Kinetik/wiki)**. Chaque membre de l'équipe peut la compléter et la corriger directement, sans passer par une Pull Request (règles dans [CONTRIBUTING.md](CONTRIBUTING.md#documentation-wiki)).

| Page du wiki | Contenu |
|---|---|
| [Cahier des charges](https://github.com/beezzy-coach/Kinetik/wiki/Cahier-des-charges) | Personas, règles métier, périmètre, glossaire |
| [Architecture technique](https://github.com/beezzy-coach/Kinetik/wiki/Architecture) | Modèle de données, API, arborescence, configuration |
| [Maquettes](https://github.com/beezzy-coach/Kinetik/wiki/Maquettes) | Maquettes texte des écrans et arbre de composants |
| [Backlog](https://github.com/beezzy-coach/Kinetik/wiki/Backlog) | User Stories classées par difficulté |
| [Utiliser l'API Strava](https://github.com/beezzy-coach/Kinetik/wiki/API-Strava) | ⚠️ Règles d'utilisation de l'API Strava — **à lire avant tout ticket Strava** |
| [Contribuer](CONTRIBUTING.md) | Prendre un ticket, workflow Git, revue de code, documentation |

## ✅ Avancement

L'état des fonctionnalités (fait / à faire) est tenu à jour sur la [page d'accueil du wiki](https://github.com/beezzy-coach/Kinetik/wiki), et le détail ticket par ticket dans les [issues](https://github.com/beezzy-coach/Kinetik/issues).

## 💬 Communication

L'équipe échange dans **[Discussions](https://github.com/beezzy-coach/Kinetik/discussions)** (annonces, questions techniques, entraide, idées, points hebdo, sondages). Commencez par le [message de bienvenue](https://github.com/beezzy-coach/Kinetik/discussions/53) et présentez-vous ! Les règles d'usage sont dans [CONTRIBUTING.md](CONTRIBUTING.md).

## 🤝 Contribuer

Lisez [CONTRIBUTING.md](CONTRIBUTING.md), choisissez un ticket `good first issue` dans la colonne **À faire** du kanban et lancez-vous !

## 📄 Licence

MIT. Kinetik n'est ni affilié à Strava, ni approuvé par Strava.
