"""Regression checks using the committed TradingView FCE1 minute observations."""

import pandas as pd
import pytest

from scripts import rejeu_fce1 as replay


@pytest.fixture(scope="module")
def minutes():
    data = replay.cache.load("FCE1!", "1m")
    data.index = data.index.tz_convert(replay.TZ)
    return data


@pytest.fixture
def christmas(minutes):
    return minutes.loc["2026-12-24"].copy()


def test_opening_gap_closes_at_verified_half_day_end(minutes, christmas):
    day = "2026-12-24"
    zones, multi, _ = replay.zones_for(day)
    trade, _ = replay.trade_ecart(day, christmas, minutes, zones, multi, False)
    assert trade["entree"] == "08:15"
    assert trade["prix_entree"] == 8402
    assert trade["stop"] == 8373
    assert trade["cible"] == 8408
    assert trade["prix_sortie"] == 8401
    assert trade["sortie"] == "14:00"
    assert trade["raison"] == "fin 14h"
    assert trade["brut"] == -1


def test_missing_final_minute_is_not_a_closed_trade(minutes, christmas):
    day = "2026-12-24"
    zones, multi, _ = replay.zones_for(day)
    trade, _ = replay.trade_ecart(
        day, christmas.iloc[:-1], minutes, zones, multi, False
    )
    assert trade["raison"] == "ouvert"
    assert trade["sortie"] == "13:58"


@pytest.mark.parametrize(
    ("day", "end", "count", "last"),
    [
        ("2026-12-24", "14:00", 360, "13:59"),
        ("2026-12-31", "14:00", 360, "13:59"),
        ("2026-12-23", "22:00", 840, "21:59"),
        ("2026-12-28", "22:00", 840, "21:59"),
        ("2026-10-19", "22:00", 840, "21:59"),
    ],
)
def test_official_calendar(day, end, count, last):
    expected = replay.session_minutes(day)
    assert len(expected) == count
    assert expected[0].strftime("%H:%M") == "08:00"
    assert expected[-1].strftime("%H:%M") == last
    assert replay.session_end(day).strftime("%H:%M") == end


def test_only_actual_missing_minutes_are_reported(christmas):
    missing = replay.session_minutes("2026-12-24").difference(christmas.index)
    assert missing.strftime("%H:%M").tolist() == ["08:24", "08:38", "08:39"]


def test_normal_session_close_is_unchanged(minutes):
    normal = minutes.loc["2026-12-23"]
    assert replay.session_exit(normal) == ("fin 22h", "22:00")
    assert replay.session_exit(normal.loc[:"2026-12-23 13:59"]) == ("ouvert", "13:59")
    assert replay.session_exit(normal.iloc[:-1])[0] == "ouvert"


def test_final_minute_is_not_yet_closed_before_end(christmas):
    now = pd.Timestamp("2026-12-24 13:59:30", tz=replay.TZ)
    assert replay.session_exit(christmas, now=now) == ("ouvert", "13:59")
    assert replay.session_exit(christmas, now=now + pd.Timedelta(seconds=30)) == (
        "fin 14h",
        "14:00",
    )


@pytest.mark.parametrize("complete", [True, False])
def test_shared_replay_terminal_position(christmas, complete):
    # This frozen version has a real terminal position on 24 December.
    zones, multi, pivots = replay.zones_for("2026-12-24")
    data = christmas if complete else christmas.iloc[:-1]
    trades, events = replay.simulate(
        data,
        zones,
        multi,
        pivots,
        False,
        [],
        False,
        minute=True,
        r1=True,
        r4=True,
        cand="plusieursmois",
    )
    trade = trades[-1]
    assert trade["prix_entree"] == 8400.5
    assert trade["prix_sortie"] == data.Close.iloc[-1]
    assert trade["raison"] == ("fin 14h" if complete else "ouvert")
    assert trade["sortie"] == ("14:00" if complete else "13:58")
    assert events[-1]["kind"] == ("sortie" if complete else "valorisation")


def test_incomplete_session_cannot_be_persisted(
    minutes, christmas, monkeypatch, tmp_path
):
    import sys

    monkeypatch.setattr(sys, "argv", ["rejeu_fce1.py", "2026-12-24", "--suivi"])
    data = minutes.drop(christmas.index[-1])
    monkeypatch.setattr(replay.cache, "load", lambda *args: data.copy())
    journal = tmp_path / "suivi.csv"
    monkeypatch.setattr(replay, "SUIVI", journal)
    with pytest.raises(
        SystemExit, match="seance non terminee ou derniere minute absente"
    ):
        replay.main()
    assert not journal.exists()


@pytest.mark.parametrize(
    ("last_minute", "reason", "price"),
    [("09:34", "ouvert", 8321.0), ("09:35", "cible", 8316.0)],
)
def test_limit_replay_keeps_open_position_and_real_target(
    minutes, last_minute, reason, price
):
    day = "2026-12-23"
    data = minutes.loc[day].loc[:f"{day} {last_minute}"]
    zones, multi, _ = replay.zones_for(day)
    trades = replay.simulate_limite(
        data, zones, multi, replay.stop_zones_for(day, with_dir=True), [], False
    )
    assert len(trades) == 1
    trade = trades[0]
    assert (trade["entree"], trade["prix_entree"]) == ("09:33", 8324)
    assert (trade["stop"], trade["cible"]) == (8329, 8316)
    assert (trade["raison"], trade["prix_sortie"]) == (reason, price)
