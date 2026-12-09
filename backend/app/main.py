"""Point d'entrée de l'API Kinetik.

    uvicorn app.main:app --reload          # http://localhost:8000/docs pour la doc interactive
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.routers import activities, auth, fitness, health, strava

app = FastAPI(
    title="Kinetik API",
    version="0.1.0",
    description="Coach de forme open source : charge d'entraînement, forme, fatigue, fraîcheur.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.cors_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(activities.router, prefix="/api/activities", tags=["activities"])
app.include_router(fitness.router, prefix="/api/fitness", tags=["fitness"])
app.include_router(strava.router, prefix="/api/strava", tags=["strava"])
