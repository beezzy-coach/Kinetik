"""Modèle de données (voir le wiki, page Architecture §4 : https://github.com/beezzy-coach/Kinetik/wiki/Architecture)."""

from __future__ import annotations

import enum
from datetime import datetime

from sqlalchemy import BigInteger, DateTime, Enum, Float, ForeignKey, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base


class Sex(str, enum.Enum):
    M = "M"
    F = "F"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    # TODO: À implémenter par le développeur (KIN-010) — stocker un vrai hash (passlib/bcrypt)
    password_hash: Mapped[str] = mapped_column(String(255))
    first_name: Mapped[str] = mapped_column(String(100))

    # Profil physiologique, utilisé par le calcul du TRIMP
    hr_rest: Mapped[int] = mapped_column(Integer, default=55)
    hr_max: Mapped[int] = mapped_column(Integer, default=190)
    sex: Mapped[Sex] = mapped_column(Enum(Sex, name="sex"), default=Sex.M)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    activities: Mapped[list[Activity]] = relationship(back_populates="user", cascade="all, delete-orphan")
    strava_token: Mapped[StravaToken | None] = relationship(back_populates="user", cascade="all, delete-orphan")


class Activity(Base):
    """Une séance. Les noms de champs suivent l'API Strava (SummaryActivity) pour simplifier l'import."""

    __tablename__ = "activities"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    strava_id: Mapped[int | None] = mapped_column(BigInteger, unique=True)

    name: Mapped[str] = mapped_column(String(255))
    sport_type: Mapped[str] = mapped_column(String(50))  # Run, Ride, Swim, Walk...
    start_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    moving_time_s: Mapped[int] = mapped_column(Integer)
    distance_m: Mapped[float] = mapped_column(Float, default=0)
    total_elevation_gain_m: Mapped[float] = mapped_column(Float, default=0)
    average_heartrate: Mapped[float | None] = mapped_column(Float)

    # Charge calculée au moment de l'import (TRIMP). Recalculée si le profil change (KIN-016).
    load: Mapped[float] = mapped_column(Float, default=0)

    user: Mapped[User] = relationship(back_populates="activities")


class StravaToken(Base):
    """Jetons OAuth Strava d'un utilisateur (KIN-012). Un seul par utilisateur."""

    __tablename__ = "strava_tokens"

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    athlete_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    # TODO: À implémenter par le développeur (KIN-019) — chiffrer ces jetons au repos
    access_token: Mapped[str] = mapped_column(String(255))
    refresh_token: Mapped[str] = mapped_column(String(255))
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    scope: Mapped[str] = mapped_column(String(255))

    user: Mapped[User] = relationship(back_populates="strava_token")
