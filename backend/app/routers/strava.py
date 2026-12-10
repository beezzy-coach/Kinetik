"""Connexion à Strava (OAuth 2) et import des activités.

Lire la page wiki « API Strava » (https://github.com/beezzy-coach/Kinetik/wiki/API-Strava) AVANT de toucher à ce fichier : l'accord d'utilisation de l'API Strava
impose des règles strictes (affichage réservé à l'athlète, pas d'IA, marque « Powered by Strava »).
"""

from fastapi import APIRouter, HTTPException

from app.core.config import settings

router = APIRouter()

STRAVA_AUTHORIZE_URL = "https://www.strava.com/oauth/authorize"
STRAVA_TOKEN_URL = "https://www.strava.com/oauth/token"
STRAVA_API_URL = "https://www.strava.com/api/v3"
SCOPES = "read,activity:read"


@router.get("/status")
def strava_status():
    """Indique au front si Strava est configuré ou si l'on travaille sur les données factices."""
    return {
        "mock": settings.use_mock_strava,
        "configured": bool(settings.strava_client_id and settings.strava_client_secret),
        "connected": False,  # TODO (KIN-012) : vrai si l'utilisateur a un StravaToken
    }


@router.get("/connect")
def connect():
    # TODO: À implémenter par le développeur (KIN-012)
    # Rediriger (302) vers STRAVA_AUTHORIZE_URL avec client_id, redirect_uri, response_type=code,
    # approval_prompt=auto, scope=SCOPES et un paramètre `state` anti-CSRF.
    raise HTTPException(status_code=501, detail="Pas encore implémenté (KIN-012)")


@router.get("/callback")
def callback(code: str | None = None, state: str | None = None):
    # TODO: À implémenter par le développeur (KIN-012)
    # Vérifier `state`, échanger `code` contre des jetons (POST STRAVA_TOKEN_URL, httpx),
    # enregistrer un StravaToken, puis rediriger vers le front (/reglages?strava=ok).
    raise HTTPException(status_code=501, detail="Pas encore implémenté (KIN-012)")


@router.post("/sync")
def sync():
    # TODO: À implémenter par le développeur (KIN-013)
    # Rafraîchir le jeton s'il expire dans moins d'une heure, appeler GET /athlete/activities
    # page par page (per_page=100, after=<dernière activité connue>), upsert par strava_id,
    # calculer `load` pour chaque nouvelle activité. Respecter les quotas (en-têtes X-RateLimit-*).
    raise HTTPException(status_code=501, detail="Pas encore implémenté (KIN-013)")
