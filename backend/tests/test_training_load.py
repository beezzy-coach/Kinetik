"""Tests du calcul de charge. Purs (pas de base, pas d'API) : ils tournent en une seconde."""

from datetime import date, datetime

import pytest

from app.services.alerts import Severity, compute_alerts
from app.services.training_load import (
    ActivityInput,
    AthleteProfile,
    activity_load,
    banister_trimp,
    daily_loads,
    fitness_series,
)

PROFILE = AthleteProfile(hr_rest=50, hr_max=190, sex="M")


def run(day: int, minutes: int = 60, hr: float | None = 150) -> ActivityInput:
    return ActivityInput(
        start_date=datetime(2026, 11, day, 7, 30),
        sport_type="Run",
        moving_time_s=minutes * 60,
        average_heartrate=hr,
    )


def test_trimp_known_value():
    assert banister_trimp(3600, 150, PROFILE) == pytest.approx(108.1, abs=0.1)


def test_trimp_is_higher_for_women_at_same_effort():
    female = AthleteProfile(hr_rest=50, hr_max=190, sex="F")
    assert banister_trimp(3600, 150, female) > banister_trimp(3600, 150, PROFILE)


def test_trimp_rejects_inconsistent_profile():
    with pytest.raises(ValueError):
        banister_trimp(3600, 150, AthleteProfile(hr_rest=190, hr_max=50))


def test_daily_loads_fills_rest_days_with_zero():
    loads = daily_loads([run(1), run(1, minutes=30), run(4)], PROFILE)
    assert len(loads) == 4  # du 1er au 4 novembre
    assert loads.loc["2026-11-02"] == 0
    assert loads.loc["2026-11-01"] > loads.loc["2026-11-04"]  # deux séances le 1er


def test_daily_loads_respects_explicit_range():
    loads = daily_loads([run(10)], PROFILE, start=date(2026, 11, 1), end=date(2026, 11, 30))
    assert len(loads) == 30


def test_fitness_ctl_grows_slower_than_atl():
    loads = daily_loads([run(d) for d in range(1, 15)], PROFILE)
    fitness = fitness_series(loads)
    last = fitness.iloc[-1]
    assert last["atl"] > last["ctl"] > 0


def test_ramp_rate_alert_on_sudden_load():
    # 3 semaines tranquilles puis une semaine très chargée
    easy = [run(d, minutes=30, hr=130) for d in range(1, 22, 2)]
    hard = [run(d, minutes=120, hr=165) for d in range(22, 29)]
    fitness = fitness_series(daily_loads(easy + hard, PROFILE))
    alerts = compute_alerts(fitness)
    assert any(a.code == "RAMP_RATE_HIGH" and a.severity == Severity.DANGER for a in alerts)


@pytest.mark.skip(reason="KIN-008 : charge estimée sans cardio, à implémenter")
def test_activity_without_heartrate_has_estimated_load():
    assert activity_load(run(1, hr=None), PROFILE) > 0


@pytest.mark.skip(reason="KIN-003 : colonne tsb, à implémenter")
def test_tsb_is_yesterday_ctl_minus_yesterday_atl():
    fitness = fitness_series(daily_loads([run(d) for d in range(1, 8)], PROFILE))
    assert fitness["tsb"].iloc[0] == 0
    expected = round(fitness["ctl"].iloc[-2] - fitness["atl"].iloc[-2], 1)
    assert fitness["tsb"].iloc[-1] == pytest.approx(expected, abs=0.2)
