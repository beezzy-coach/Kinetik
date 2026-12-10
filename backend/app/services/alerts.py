"""Moteur de règles : transforme la courbe forme / fatigue en alertes lisibles.

Les seuils sont volontairement explicites et documentés (wiki, page Cahier des charges §5) :
pas de « boîte noire », l'utilisateur doit pouvoir comprendre pourquoi une alerte s'affiche.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

import pandas as pd

from app.services.training_load import ramp_rate


class Severity(str, Enum):
    INFO = "info"
    WARNING = "warning"
    DANGER = "danger"


@dataclass(frozen=True)
class Alert:
    code: str
    severity: Severity
    message: str


# Seuils (règles métier R-03 à R-06)
RAMP_RATE_WARNING = 5.0  # points de CTL gagnés en 7 jours
RAMP_RATE_DANGER = 8.0
TSB_FATIGUE_WARNING = -20.0
TSB_FATIGUE_DANGER = -30.0


def compute_alerts(fitness: pd.DataFrame) -> list[Alert]:
    """Renvoie les alertes du jour le plus récent de la série."""
    if fitness.empty:
        return []

    alerts: list[Alert] = []

    ramp = ramp_rate(fitness)
    if ramp >= RAMP_RATE_DANGER:
        alerts.append(
            Alert(
                "RAMP_RATE_HIGH",
                Severity.DANGER,
                f"Ta forme a progressé de {ramp} points en 7 jours : risque de blessure élevé.",
            )
        )
    elif ramp >= RAMP_RATE_WARNING:
        alerts.append(
            Alert(
                "RAMP_RATE_HIGH",
                Severity.WARNING,
                f"Progression rapide (+{ramp} points en 7 jours). Garde un œil sur ta récupération.",
            )
        )

    # TODO: À implémenter par le développeur (KIN-009)
    # Ajouter les alertes de fatigue à partir de la dernière valeur de TSB :
    #   - TSB <= TSB_FATIGUE_DANGER  -> Alert("FATIGUE", DANGER, ...)
    #   - TSB <= TSB_FATIGUE_WARNING -> Alert("FATIGUE", WARNING, ...)
    # et l'alerte « inactivité » : aucune séance depuis 10 jours -> Alert("INACTIVITY", INFO, ...).
    # Dépend de KIN-003 (colonne tsb).

    return alerts
