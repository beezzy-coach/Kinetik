"""Calcul de la charge d'entraînement et du modèle forme / fatigue.

Vocabulaire (voir le wiki, page Cahier des charges §7) :
- **Charge** d'une séance : un nombre sans unité qui résume « combien la séance a coûté ».
  Ici on utilise le TRIMP de Banister quand la fréquence cardiaque est connue.
- **CTL** (Chronic Training Load, « forme de fond ») : moyenne exponentielle des charges sur 42 jours.
- **ATL** (Acute Training Load, « fatigue ») : moyenne exponentielle des charges sur 7 jours.
- **TSB** (Training Stress Balance, « fraîcheur ») : CTL de la veille - ATL de la veille.

Ce module ne dépend NI de FastAPI NI de la base de données : il prend des objets simples
et renvoie des DataFrame pandas. C'est ce qui le rend facile à tester (tests/test_training_load.py).

⚠️ Conformité Strava : ces calculs sont des règles explicites, pas de l'IA / du machine learning.
Les données Strava ne doivent JAMAIS servir à entraîner un modèle (voir la page wiki « API Strava »).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date, datetime

import pandas as pd

CTL_DAYS = 42
ATL_DAYS = 7


@dataclass(frozen=True)
class AthleteProfile:
    """Paramètres physiologiques nécessaires au calcul du TRIMP."""

    hr_rest: int = 55
    hr_max: int = 190
    sex: str = "M"  # "M" ou "F" : le coefficient du TRIMP de Banister diffère


@dataclass(frozen=True)
class ActivityInput:
    """Sous-ensemble d'une activité utile au calcul de charge."""

    start_date: datetime
    sport_type: str
    moving_time_s: int
    average_heartrate: float | None = None


def banister_trimp(moving_time_s: int, avg_hr: float, profile: AthleteProfile) -> float:
    """TRIMP de Banister : durée (min) x réserve cardiaque x facteur de pondération exponentiel.

    >>> round(banister_trimp(3600, 150, AthleteProfile(hr_rest=50, hr_max=190)), 1)
    108.1
    """
    if profile.hr_max <= profile.hr_rest:
        raise ValueError("hr_max doit être supérieure à hr_rest")
    hr_ratio = (avg_hr - profile.hr_rest) / (profile.hr_max - profile.hr_rest)
    hr_ratio = min(max(hr_ratio, 0.0), 1.0)
    a, b = (0.64, 1.92) if profile.sex == "M" else (0.86, 1.67)
    duration_min = moving_time_s / 60
    return duration_min * hr_ratio * a * math.exp(b * hr_ratio)


def activity_load(activity: ActivityInput, profile: AthleteProfile) -> float:
    """Charge d'une activité.

    - Avec fréquence cardiaque : TRIMP de Banister.
    - Sans fréquence cardiaque : on renvoie 0 pour l'instant.
    """
    if activity.average_heartrate:
        return banister_trimp(activity.moving_time_s, activity.average_heartrate, profile)
    # TODO: À implémenter par le développeur (KIN-008)
    # Estimer la charge sans cardio à partir de la durée et d'un coefficient par sport
    # (ex. course 1.0, vélo 0.7, marche 0.3). Aujourd'hui ces séances comptent pour 0.
    return 0.0


def daily_loads(
    activities: list[ActivityInput],
    profile: AthleteProfile,
    start: date | None = None,
    end: date | None = None,
) -> pd.Series:
    """Somme des charges par jour, jours sans séance inclus (charge 0).

    Index : DatetimeIndex journalier. Nom de la série : "load".
    """
    if not activities and (start is None or end is None):
        return pd.Series(dtype=float, name="load")

    frame = pd.DataFrame(
        {
            "day": [pd.Timestamp(a.start_date.date()) for a in activities],
            "load": [activity_load(a, profile) for a in activities],
        }
    )
    per_day = frame.groupby("day")["load"].sum() if not frame.empty else pd.Series(dtype=float)

    first = pd.Timestamp(start) if start else per_day.index.min()
    last = pd.Timestamp(end) if end else per_day.index.max()
    full_range = pd.date_range(first, last, freq="D")
    return per_day.reindex(full_range, fill_value=0.0).rename("load")


def fitness_series(loads: pd.Series) -> pd.DataFrame:
    """Calcule CTL (forme) et ATL (fatigue) jour par jour.

    Formule classique : X_aujourd'hui = X_hier + (charge_du_jour - X_hier) / constante.
    C'est exactement une moyenne exponentielle avec alpha = 1 / constante.
    """
    df = pd.DataFrame({"load": loads})
    df["ctl"] = _exponential_average(loads, CTL_DAYS)
    df["atl"] = _exponential_average(loads, ATL_DAYS)

    # TODO: À implémenter par le développeur (KIN-003)
    # Ajouter la colonne "tsb" (fraîcheur) = CTL de la VEILLE - ATL de la VEILLE.
    # Indice : pandas Series.shift(1). Le premier jour, TSB vaut 0.
    df["tsb"] = 0.0

    return df.round(1)


def _exponential_average(loads: pd.Series, time_constant: int) -> pd.Series:
    """Moyenne exponentielle qui part de 0 (athlète « vierge » avant la première séance).

    On écrit la boucle à la main plutôt que `Series.ewm` pour que la formule reste lisible.
    TODO: À implémenter par le développeur (KIN-017) — accepter une valeur initiale
    (CTL/ATL du dernier jour déjà calculé) pour ne recalculer que les nouveaux jours.
    """
    values: list[float] = []
    current = 0.0
    for load in loads:
        current = current + (load - current) / time_constant
        values.append(current)
    return pd.Series(values, index=loads.index, dtype=float)


def ramp_rate(fitness: pd.DataFrame, days: int = 7) -> float:
    """Progression de la CTL sur les `days` derniers jours (points de CTL gagnés)."""
    if len(fitness) <= days:
        return 0.0
    return round(float(fitness["ctl"].iloc[-1] - fitness["ctl"].iloc[-1 - days]), 1)
