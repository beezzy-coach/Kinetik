# Maquettes (wireframes) — Kinetik

> Maquettes en texte : elles fixent la **structure** et le **contenu** des écrans, pas le style final.
> Les éléments marqués `(KIN-0XX)` n'existent pas encore dans le code.

---

## 1. Accueil — `/`

### Desktop

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ ⚡ Kinetik                          Tableau de bord   Activités   Réglages   │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│                    Ta forme, sans boîte noire.                               │
│   Kinetik transforme tes activités Strava en indicateurs simples : es-tu en  │
│   train de progresser, de saturer, ou prêt pour ta course ?                  │
│                                                                              │
│                [ Voir le tableau de bord de démo ]                           │
│                                                                              │
│  ┌────────────────────┐  ┌────────────────────┐  ┌────────────────────┐      │
│  │ 🔗 Connecte Strava │  │ 📈 Suis ta forme   │  │ 🛟 Évite la blessure│      │
│  │ Lecture seule.     │  │ Forme, fatigue,    │  │ Des alertes claires │      │
│  │ Visible par toi    │  │ fraîcheur chaque   │  │ et des règles       │      │
│  │ uniquement.        │  │ jour.              │  │ explicites.         │      │
│  └────────────────────┘  └────────────────────┘  └────────────────────┘      │
├──────────────────────────────────────────────────────────────────────────────┤
│ Kinetik · projet open source                               Powered by Strava │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Tableau de bord — `/tableau-de-bord`

### Desktop

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ ⚡ Kinetik                          Tableau de bord   Activités   Réglages   │
├──────────────────────────────────────────────────────────────────────────────┤
│ ⚠️ API injoignable : données factices affichées.          (si mode factice)  │
│                                                                              │
│ Ma forme                                              [ 42 j | 90 j | 180 j ]│
│                                                                              │
│ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌──────────────┐          │
│ │ Forme (CTL)  │ │ Fatigue (ATL)│ │Fraîcheur TSB │ │Progression 7j│          │
│ │    48.2      │ │    61.7      │ │   -13.5      │ │    +5.6      │          │
│ │ moy. 42 j    │ │ moy. 7 j     │ │forme − fatigue│ │points de CTL │          │
│ └──────────────┘ └──────────────┘ └──────────────┘ └──────────────┘          │
│                                                                              │
│ ┌──────────────────────────────────────────────────────────────────────────┐ │
│ │  80 ┤                                    ╭╮  ATL                          │ │
│ │     │                 ╭──╮     ╭─╮      ╭╯╰╮╭─                            │ │
│ │  40 ┤ ────────────────────────────────────────── CTL                      │ │
│ │   0 ┤- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -  │ │
│ │ -30 ┤          ╰──╯          ╰─╯    TSB                                   │ │
│ │     ▁▃▅▁▇▂▁▅▃▁▆▂ ← barres de charge quotidienne (KIN-015)                 │ │
│ │  ● Forme (CTL)   ● Fatigue (ATL)   ● Fraîcheur (TSB)                      │ │
│ │  [infobulle au survol : « mar. 3 déc. — CTL 47 · ATL 66 · TSB -18 »] (KIN-015)│
│ └──────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│ ┌──────────────────────────────────────────────────────────────────────────┐ │
│ │ Alertes du jour                                                          │ │
│ │ ⚠️ Progression rapide (+5.6 points en 7 jours)…          Pourquoi ? (KIN-006)│
│ │ ⚠️ Fatigue accumulée : fraîcheur à -24.  (KIN-009)                        │ │
│ └──────────────────────────────────────────────────────────────────────────┘ │
│                                                                              │
│ ┌───────────────────────────────────┐ ┌────────────────────────────────────┐ │
│ │ Volume par semaine (KIN-014)      │ │ Ma semaine conseillée (KIN-021)    │ │
│ │ ▇ ▅ ▆ ▂ ▇ █ ▆ ▃                   │ │ Charge cible : 320 → 360           │ │
│ │ S45 S46 S47 S48 S49 S50 …         │ │ 1 séance longue, 1 qualité, 2 easy │ │
│ │ [charge | durée | distance]       │ │ ⚠️ Semaine de récup conseillée     │ │
│ └───────────────────────────────────┘ └────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Mobile (360 px)

```
┌──────────────────────────┐
│ ⚡ Kinetik           ☰   │  ← menu burger (KIN-007)
├──────────────────────────┤
│ Ma forme                 │
│ [ 42 j | 90 j | 180 j ]  │
│ ┌──────────┐┌──────────┐ │
│ │CTL 48.2  ││ATL 61.7  │ │
│ └──────────┘└──────────┘ │
│ ┌──────────┐┌──────────┐ │
│ │TSB -13.5 ││+5.6 / 7j │ │
│ └──────────┘└──────────┘ │
│ ┌──────────────────────┐ │
│ │   courbe (pleine     │ │
│ │   largeur)           │ │
│ └──────────────────────┘ │
│ Alertes du jour          │
│ ⚠️ Progression rapide…   │
└──────────────────────────┘
```

### Arbre de composants

```
DashboardPage
├── MockDataNotice
├── segmented (choix de période)
├── StatTile × 4
├── FitnessChart            (+ Tooltip, DailyLoadBars — KIN-015)
├── AlertList               (+ lien « Pourquoi ? » — KIN-006)
├── WeeklyVolumeChart       (KIN-014)
└── SuggestedWeekCard       (KIN-021)
```

---

## 3. Activités — `/activites`

### Desktop

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ Mes activités                                  [ ⟳ Synchroniser ] (KIN-013)  │
│ Sport : [Tous ▾]   Du [01/10/2026] au [09/12/2026]   (KIN-005)               │
│ ┌──────────────────────────────────────────────────────────────────────────┐ │
│ │ Date        Séance                   Durée   Distance  Allure  FC  Charge│ │
│ │ lun. 8 déc. 🏃 Sortie longue          1 h 37  16,9 km  5'44"/km 147  143 │ │
│ │ dim. 7 déc. 🚴 Sortie vélo du dimanche 2 h 45 76,2 km  27,7 km/h 136 176 │ │
│ │ ven. 5 déc. 🏊 Natation               45 min  1 650 m 2'44"/100m  —    0 │ │
│ │ …                                                                        │ │
│ └──────────────────────────────────────────────────────────────────────────┘ │
│                                                   [ Charger plus ] (KIN-005) │
└──────────────────────────────────────────────────────────────────────────────┘
```

### Mobile (360 px) — une carte par activité (KIN-007)

```
┌──────────────────────────┐
│ 🏃 Sortie longue         │
│ lun. 8 déc. · 1 h 37     │
│ 16,9 km · 5'44"/km       │
│ FC 147 · charge 143      │
└──────────────────────────┘
```

---

## 4. Réglages — `/reglages`

```
┌──────────────────────────────────────────────────────────────────────────────┐
│ Réglages                                                                     │
│ ┌──────────────────────────────────────────────────────────────────────────┐ │
│ │ Strava                                                                   │ │
│ │ État : ● Connecté en tant que Camille D. (depuis le 2 déc.)              │ │
│ │ [ Connect with Strava ]  ← bouton officiel (KIN-012)                     │ │
│ │ [ Déconnecter et supprimer mes données Strava ]  (KIN-019)               │ │
│ └──────────────────────────────────────────────────────────────────────────┘ │
│ ┌──────────────────────────────────────────────────────────────────────────┐ │
│ │ Profil physiologique (KIN-016)                                           │ │
│ │ FC de repos  [ 52 ] bpm     FC max [ 188 ] bpm     Sexe ( ) H  (•) F     │ │
│ │ ℹ️ Modifier ces valeurs recalcule la charge de toutes tes activités.     │ │
│ │                                                       [ Enregistrer ]    │ │
│ └──────────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Connexion / inscription — `/connexion` (KIN-011)

```
┌───────────────────────────────┐
│ ⚡ Kinetik                     │
│ [ Se connecter | Créer un compte ]
│ Email        [              ] │
│ Mot de passe [              ] │
│ (Prénom      [              ])│  ← onglet inscription
│ [        Continuer          ] │
│ Compte démo : demo@kinetik.dev│
└───────────────────────────────┘
```

---

## 6. Page 404 (KIN-001)

```
┌───────────────────────────────────────┐
│        🏃💨  Hors parcours !          │
│ Cette page n'existe pas (ou plus).    │
│ [ Retour au tableau de bord ]         │
└───────────────────────────────────────┘
```
