# Utiliser l'API Strava dans Kinetik

> ⚠️ **À lire avant de traiter KIN-012, KIN-013, KIN-019 ou KIN-020.**
> Strava peut couper l'accès d'une application qui ne respecte pas son accord d'utilisation. Les textes officiels font foi et évoluent régulièrement : relisez-les avant chaque ticket Strava.
>
> - [Strava API Agreement](https://www.strava.com/legal/api)
> - [Strava API Policy](https://www.strava.com/legal/api_policy)
> - [Brand Guidelines](https://developers.strava.com/guidelines/)
> - [Référence de l'API v3](https://developers.strava.com/docs/reference/)

## 1. Les règles qui structurent le produit

| Règle Strava (résumé) | Conséquence dans Kinetik |
|---|---|
| Les données d'un utilisateur ne peuvent être affichées **qu'à cet utilisateur**, même si elles sont publiques sur Strava. | Règle **R-01** : pas de classement, pas de partage, pas de comparaison entre athlètes. Chaque requête filtre sur `user_id`. |
| Les données obtenues via l'API ne doivent pas servir à des **modèles d'IA** ou applications similaires. | Règle **R-02** : tous les indicateurs sont des formules explicites (TRIMP, moyennes exponentielles, seuils). Pas de LLM, pas de ML sur ces données. |
| Respect de la charte graphique : logos officiels, bouton « Connect with Strava », mention « Powered by Strava ». | Règle **R-09** ; KIN-012 remplace le bouton provisoire par le bouton officiel. |
| Respect des choix de confidentialité de l'utilisateur et suppression de ses données à sa demande. | Règle **R-08** ; KIN-019 (déconnexion = révocation + suppression). |
| Quotas d'appels (par 15 minutes et par jour). | KIN-013 lit les en-têtes `X-RateLimit-Limit` / `X-RateLimit-Usage` et s'arrête proprement. |

> Les politiques Strava encadrent aussi la **durée de conservation** des données mises en cache. Vérifiez la règle en vigueur dans l'API Policy avant KIN-013 et KIN-017 ; si besoin, Kinetik peut re-télécharger les activités plutôt que les conserver indéfiniment.

## 2. Créer sa propre application Strava (une fois par développeur)

1. Se connecter sur strava.com (un compte gratuit suffit).
2. Aller sur https://www.strava.com/settings/api et créer une application :
   - **Nom** : `Kinetik dev <vos initiales>`
   - **Site web** : `http://localhost:5173`
   - **Domaine du rappel d'autorisation** : `localhost`
3. Copier le **Client ID** et le **Client Secret** dans votre `.env` :
   ```env
   STRAVA_CLIENT_ID=12345
   STRAVA_CLIENT_SECRET=...
   USE_MOCK_STRAVA=false
   ```
4. `docker compose up` puis Réglages → « Connecter Strava ».

**Ne partagez jamais votre Client Secret** (ni dans une issue, ni dans une PR, ni sur Slack). En cas de fuite, régénérez-le depuis la page Strava.

## 3. Le flux OAuth (KIN-012)

```
Front ──▶ GET /api/strava/connect
             └─ 302 vers https://www.strava.com/oauth/authorize?client_id=…&redirect_uri=…&response_type=code&scope=read,activity:read&state=…
Utilisateur accepte sur Strava
Strava ──▶ GET /api/strava/callback?code=…&state=…&scope=…
             ├─ vérifie state (anti-CSRF)
             ├─ POST https://www.strava.com/oauth/token  (code → access_token + refresh_token + expires_at + athlete)
             ├─ enregistre StravaToken
             └─ 302 vers http://localhost:5173/reglages?strava=ok
```

Le jeton d'accès expire au bout de quelques heures : avant chaque appel, si `expires_at` est proche, appeler `/oauth/token` avec `grant_type=refresh_token` et **remplacer** le refresh token stocké par le nouveau.

## 4. Travailler sans Strava

Avec `USE_MOCK_STRAVA=true` (valeur par défaut), le seed génère ~6 mois d'activités factices au format Strava. Tous les tickets sauf KIN-012, KIN-013, KIN-019 et KIN-020 se font sans compte Strava. Pour tester l'import sans réseau, mockez les réponses HTTP (`respx`) à partir des exemples JSON de la référence de l'API.
