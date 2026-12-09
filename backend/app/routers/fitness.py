from datetime import date, timedelta

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.core.db import get_db
from app.models import Activity, User
from app.schemas import AlertOut, FitnessOut, FitnessPoint
from app.services.alerts import compute_alerts
from app.services.training_load import ActivityInput, AthleteProfile, daily_loads, fitness_series, ramp_rate

router = APIRouter()

# On calcule sur une fenêtre plus large que ce qu'on affiche : la CTL (42 j) a besoin d'historique.
WARMUP_DAYS = 90


@router.get("", response_model=FitnessOut)
def get_fitness(
    days: int = Query(90, ge=7, le=365, description="Nombre de jours affichés"),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Courbe forme (CTL) / fatigue (ATL) / fraîcheur (TSB) et alertes du jour."""
    end = date.today()
    display_start = end - timedelta(days=days - 1)
    compute_start = display_start - timedelta(days=WARMUP_DAYS)

    rows = db.scalars(
        select(Activity).where(Activity.user_id == user.id, Activity.start_date >= compute_start)
    ).all()

    profile = AthleteProfile(hr_rest=user.hr_rest, hr_max=user.hr_max, sex=user.sex.value)
    inputs = [ActivityInput(a.start_date, a.sport_type, a.moving_time_s, a.average_heartrate) for a in rows]

    fitness = fitness_series(daily_loads(inputs, profile, start=compute_start, end=end))
    visible = fitness.loc[str(display_start):]

    return FitnessOut(
        points=[FitnessPoint(day=idx.date(), **row) for idx, row in visible.iterrows()],
        ramp_rate=ramp_rate(fitness),
        alerts=[AlertOut(code=a.code, severity=a.severity.value, message=a.message) for a in compute_alerts(fitness)],
    )


# TODO: À implémenter par le développeur (KIN-014)
# GET /api/fitness/weekly : charge, durée et distance par semaine ISO (pandas resample("W-MON")),
# pour le graphique en barres du tableau de bord.
