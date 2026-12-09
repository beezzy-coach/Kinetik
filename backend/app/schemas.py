"""Schémas Pydantic : ce que l'API reçoit et renvoie (jamais les modèles SQLAlchemy directement)."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict


class ActivityOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    sport_type: str
    start_date: datetime
    moving_time_s: int
    distance_m: float
    total_elevation_gain_m: float
    average_heartrate: float | None
    load: float


class FitnessPoint(BaseModel):
    day: date
    load: float
    ctl: float
    atl: float
    tsb: float


class AlertOut(BaseModel):
    code: str
    severity: str
    message: str


class FitnessOut(BaseModel):
    points: list[FitnessPoint]
    ramp_rate: float
    alerts: list[AlertOut]


class HealthOut(BaseModel):
    status: str
    database: str
    version: str
