"""Données de démo : un athlète et ~6 mois d'activités FACTICES au format Strava.

    python -m app.seed

Idempotent : on peut le relancer sans créer de doublons (l'utilisateur de démo est recréé à neuf).
Aucune donnée réelle de Strava n'est utilisée ici : tout est généré de façon déterministe.
"""

from __future__ import annotations

import random
from datetime import UTC, datetime, time, timedelta

from sqlalchemy import delete

from app.core.db import SessionLocal
from app.models import Activity, Sex, User
from app.services.training_load import ActivityInput, AthleteProfile, activity_load

DEMO_EMAIL = "demo@kinetik.dev"
DAYS_OF_HISTORY = 180

# (sport_type, nom, durée min/max en minutes, FC moyenne min/max, vitesse m/s, dénivelé m/h)
SESSIONS = [
    ("Run", "Footing", 35, 55, 135, 148, 2.9, 40),
    ("Run", "Fractionné 10 x 400 m", 45, 60, 150, 165, 3.3, 20),
    ("Run", "Sortie longue", 80, 120, 140, 152, 2.8, 120),
    ("Ride", "Vélotaf", 25, 40, 115, 130, 6.5, 60),
    ("Ride", "Sortie vélo du dimanche", 120, 210, 128, 145, 7.8, 450),
    ("Swim", "Natation", 40, 55, 0, 0, 0.6, 0),  # pas de cardio : sert au ticket KIN-008
    ("Walk", "Marche", 30, 90, 0, 0, 1.4, 50),
]


def generate_activities(user_id: int, profile: AthleteProfile, today: datetime) -> list[Activity]:
    rng = random.Random(42)  # graine fixe -> mêmes données pour toute l'équipe
    activities: list[Activity] = []
    for days_ago in range(DAYS_OF_HISTORY, 0, -1):
        day = (today - timedelta(days=days_ago)).date()
        weekday = day.weekday()
        # Une semaine sur 4 plus légère, et une grosse coupure il y a ~2 mois (blessure fictive)
        if 55 <= days_ago <= 66 or ((days_ago // 7) % 4 == 0 and rng.random() < 0.5):
            continue
        plan = {0: [0, 3], 1: [1], 2: [3, 6], 3: [0], 4: [3], 5: [2], 6: [4, 5]}[weekday]
        for idx in plan:
            if rng.random() < 0.25:
                continue  # séance sautée
            sport, name, dmin, dmax, hmin, hmax, speed, elev = SESSIONS[idx]
            minutes = rng.randint(dmin, dmax)
            hr = round(rng.uniform(hmin, hmax), 1) if hmax else None
            start = datetime.combine(day, time(rng.choice([7, 12, 18]), rng.choice([0, 15, 30])), tzinfo=UTC)
            act = Activity(
                user_id=user_id,
                strava_id=None,
                name=name,
                sport_type=sport,
                start_date=start,
                moving_time_s=minutes * 60,
                distance_m=round(minutes * 60 * speed * rng.uniform(0.92, 1.08), 1),
                total_elevation_gain_m=round(elev * minutes / 60 * rng.uniform(0.5, 1.5)),
                average_heartrate=hr,
            )
            act.load = round(activity_load(ActivityInput(start, sport, act.moving_time_s, hr), profile), 1)
            activities.append(act)
    return activities


def run() -> None:
    with SessionLocal() as db:
        db.execute(delete(User).where(User.email == DEMO_EMAIL))
        user = User(
            id=1,
            email=DEMO_EMAIL,
            # TODO: À implémenter par le développeur (KIN-010) — remplacer par un vrai hash bcrypt
            password_hash="not-a-real-hash",
            first_name="Camille",
            hr_rest=52,
            hr_max=188,
            sex=Sex.F,
        )
        db.add(user)
        db.flush()
        profile = AthleteProfile(user.hr_rest, user.hr_max, user.sex.value)
        db.add_all(generate_activities(user.id, profile, datetime.now(UTC)))
        db.commit()
        count = len(user.activities)
    print(f"Seed OK : utilisateur {DEMO_EMAIL} avec {count} activités factices.")


if __name__ == "__main__":
    run()
