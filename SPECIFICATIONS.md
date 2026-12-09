# Cahier des charges fonctionnel — Kinetik

## 1. Contexte

Des millions de sportifs amateurs enregistrent leurs séances sur Strava. Ils ont beaucoup de données, mais peu de réponses à des questions simples : *« Est-ce que je progresse ? Est-ce que j'en fais trop ? Suis-je prêt pour ma course dans trois semaines ? »*

Les outils qui y répondent sont souvent payants, complexes, ou opaques (« score de forme » sans explication). Kinetik propose un tableau de bord **simple, gratuit et transparent** : chaque indicateur repose sur une formule publique et chaque alerte cite la règle qui l'a déclenchée.

Kinetik est aussi un **projet d'apprentissage** : il sert de terrain d'entraînement à des consultants d'ESN (dans le cadre du programme Beezzy) pour pratiquer Python, la data, les API tierces et React sur un produit crédible.

### Objectifs

- Calculer chaque jour, pour un athlète, sa **charge**, sa **forme**, sa **fatigue** et sa **fraîcheur**.
- **Alerter** sur les situations à risque (progression trop rapide, fatigue accumulée).
- Rester **conforme** à l'accord d'utilisation de l'API Strava (voir [docs/STRAVA.md](docs/STRAVA.md)).
- Offrir un backlog progressif pour faire monter en compétences des développeurs de tous niveaux.

## 2. Personas

| Persona | Profil | Besoin principal |
|---|---|---|
| **Camille, 34 ans, coureuse** | Prépare un semi-marathon, 4 séances par semaine, montre cardio | Savoir si elle peut augmenter son volume sans se blesser |
| **Karim, 46 ans, cycliste du dimanche** | Vélotaf en semaine, grosses sorties le week-end | Comprendre pourquoi il est « cuit » le lundi |
| **Léa, 27 ans, triathlète débutante** | Course, vélo, natation (sans cardio dans l'eau) | Une vue unique de sa charge, tous sports confondus |
| **Consultant contributeur** | Développeur junior à confirmé, en intercontrat | Un ticket clair, un environnement qui démarre en une commande, une revue de code bienveillante |

## 3. Périmètre

### Inclus dans le MVP

- Connexion à un compte Kinetik (email + mot de passe).
- Connexion d'un compte Strava (OAuth, lecture seule) et import des activités.
- Calcul de la charge par séance et des indicateurs CTL / ATL / TSB.
- Tableau de bord : tuiles, courbe forme / fatigue / fraîcheur, alertes du jour.
- Liste des activités avec filtres.
- Profil physiologique (FC de repos, FC max, sexe).
- Suppression du compte et de toutes les données importées.

### Hors MVP (évolutions)

- Plan d'entraînement complet sur plusieurs mois.
- Import d'autres sources (Garmin, fichiers FIT/GPX).
- Application mobile.
- Toute fonction **sociale** (classements, partage, comparaison entre athlètes) : **interdite** avec les données Strava (règle R-01).
- Toute fonction d'**IA / machine learning** entraînée sur les données Strava : **interdite** (règle R-02).

## 4. Exigences fonctionnelles

Les identifiants `F-xx` sont référencés dans [BACKLOG.md](BACKLOG.md).

### 4.1 Module « Compte »

| Id | Exigence |
|---|---|
| F-01 | Un visiteur crée un compte avec email, mot de passe (8 caractères minimum) et prénom. |
| F-02 | Un utilisateur se connecte ; la session dure 24 h. |
| F-03 | Un utilisateur renseigne sa FC de repos, sa FC max et son sexe (valeurs par défaut : 55, 190, M). |
| F-04 | Modifier le profil physiologique **recalcule** la charge de toutes les activités. |
| F-05 | Un utilisateur supprime son compte : toutes ses données (activités, jetons Strava) sont effacées immédiatement. |

### 4.2 Module « Strava »

| Id | Exigence |
|---|---|
| F-10 | L'utilisateur connecte Strava via le bouton officiel « Connect with Strava » (scope `read,activity:read`). |
| F-11 | À la connexion, les activités des 6 derniers mois sont importées. |
| F-12 | Un bouton « Synchroniser » importe les nouvelles activités ; l'import est idempotent (pas de doublon). |
| F-13 | L'utilisateur déconnecte Strava : les jetons sont révoqués et les données issues de Strava supprimées. |
| F-14 | Évolution : les nouvelles activités arrivent automatiquement via les webhooks Strava. |

### 4.3 Module « Forme »

| Id | Exigence |
|---|---|
| F-20 | Chaque activité a une **charge** (TRIMP si FC disponible, estimation par sport sinon). |
| F-21 | Le tableau de bord affiche CTL, ATL, TSB du jour et la progression sur 7 jours. |
| F-22 | Une courbe montre l'évolution sur 42, 90 ou 180 jours. |
| F-23 | Les alertes du jour sont listées, chacune avec un lien « Pourquoi ? » vers la règle appliquée. |
| F-24 | Un graphique en barres montre le volume (charge, durée, distance) par semaine. |
| F-25 | Évolution : une carte « Ma semaine conseillée » propose charge cible et répartition. |

## 5. Règles métier

| Id | Règle |
|---|---|
| **R-01** | Les données d'un athlète ne sont **visibles que par lui-même**. Aucun écran, aucune route d'API ne renvoie les données d'un autre utilisateur, même agrégées. *(Accord API Strava)* |
| **R-02** | Les données Strava ne sont **jamais** utilisées pour entraîner ou alimenter un modèle d'IA. Les indicateurs reposent sur des formules explicites. *(Accord API Strava)* |
| R-03 | CTL = moyenne exponentielle des charges sur **42 jours** ; ATL sur **7 jours** ; TSB = CTL(veille) − ATL(veille). |
| R-04 | Progression de la CTL sur 7 jours ≥ **5** → alerte *warning* ; ≥ **8** → alerte *danger*. |
| R-05 | TSB ≤ **−20** → alerte fatigue *warning* ; TSB ≤ **−30** → *danger*. |
| R-06 | Aucune activité depuis **10 jours** → alerte *info* « reprise en douceur ». |
| R-07 | Une activité sans FC a une charge estimée = durée (min) × coefficient du sport (course 1,0 · vélo 0,7 · natation 0,8 · marche 0,3 · autre 0,5). |
| R-08 | Les données issues de Strava sont supprimées quand l'utilisateur déconnecte Strava ou supprime son compte. |
| R-09 | Le logo / la mention « Powered by Strava » est affiché sur toute page montrant des données Strava. |

## 6. Exigences non fonctionnelles

- **Performance** : `GET /api/fitness?days=180` répond en moins de 300 ms pour 2 ans d'historique.
- **Sécurité** : mots de passe hachés (bcrypt), jetons Strava chiffrés au repos, secrets uniquement dans `.env`.
- **Accessibilité** : contrastes WCAG AA, graphiques avec texte alternatif, navigation au clavier.
- **Responsive** : utilisable dès 360 px de large.
- **Qualité** : chaque ticket backend est livré avec au moins un test ; la CI doit être verte pour fusionner.
- **Langue** : interface en français ; code (variables, fonctions) en anglais.

## 7. Glossaire

| Terme | Définition |
|---|---|
| **Charge** | Coût d'une séance pour l'organisme, sans unité. Ici le TRIMP. |
| **TRIMP** | *Training Impulse* de Banister : durée × réserve cardiaque utilisée × facteur exponentiel. |
| **CTL** | *Chronic Training Load*, la « forme de fond » : moyenne exponentielle des charges sur 42 jours. |
| **ATL** | *Acute Training Load*, la « fatigue » : moyenne exponentielle des charges sur 7 jours. |
| **TSB** | *Training Stress Balance*, la « fraîcheur » : CTL − ATL. Négative = fatigué, positive = reposé. |
| **Ramp rate** | Progression de la CTL sur 7 jours. Trop élevée = risque de blessure. |
| **FC de réserve** | FC max − FC de repos. |
| **OAuth** | Protocole par lequel l'utilisateur autorise Kinetik à lire son compte Strava sans donner son mot de passe. |
