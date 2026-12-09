"""Configuration lue dans les variables d'environnement (voir .env.example)."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://kinetik:kinetik@localhost:5432/kinetik"
    cors_origin: str = "http://localhost:5173"

    # Authentification (KIN-010)
    jwt_secret: str = "change-me-in-dev"
    jwt_expires_hours: int = 24

    # Strava (KIN-012) — à créer sur https://www.strava.com/settings/api
    strava_client_id: str = ""
    strava_client_secret: str = ""
    strava_redirect_uri: str = "http://localhost:8000/api/strava/callback"

    # Tant que l'OAuth Strava n'est pas branché, l'API sert les activités factices du seed.
    use_mock_strava: bool = True


settings = Settings()
