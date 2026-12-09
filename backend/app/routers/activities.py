from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.core.db import get_db
from app.models import Activity, User
from app.schemas import ActivityOut

router = APIRouter()


@router.get("", response_model=list[ActivityOut])
def list_activities(
    limit: int = Query(50, ge=1, le=200),
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Activités de l'utilisateur connecté, les plus récentes d'abord.

    ⚠️ Règle Strava R-01 : on ne renvoie JAMAIS les activités d'un autre utilisateur.
    """
    # TODO: À implémenter par le développeur (KIN-005)
    # Ajouter des filtres optionnels ?sport_type=Run&from=2026-10-01&to=2026-10-31
    # et une pagination par curseur (?before=<id>), avec tests.
    stmt = (
        select(Activity)
        .where(Activity.user_id == user.id)
        .order_by(Activity.start_date.desc())
        .limit(limit)
    )
    return db.scalars(stmt).all()


@router.get("/{activity_id}", response_model=ActivityOut)
def get_activity(activity_id: int):
    # TODO: À implémenter par le développeur (KIN-004)
    # Renvoyer l'activité si elle appartient à l'utilisateur courant, sinon 404
    # (et non 403 : on ne révèle pas l'existence des activités des autres).
    raise HTTPException(status_code=501, detail="Pas encore implémenté (KIN-004)")
