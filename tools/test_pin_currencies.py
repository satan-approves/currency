#!/usr/bin/env python3
"""Offline self-check for pin_currencies.py's pure logic — no network calls.

Covers the I/O & Edge-Case Matrix rows from
_bmad-output/specs/spec-currency/stories/1-project-scaffold-asset-pipeline.md
that the live run alone can't exercise (catalogue shrink, malformed rates).

Run: python3 tools/test_pin_currencies.py
"""

from datetime import date

from pin_currencies import (
    build_snapshot,
    pin_currency_list,
    previous_business_day,
    run_self_checks,
)


def test_normal_run_orders_majors_first_then_alphabetical():
    names = {"ZWL": "Zimbabwean Dollar", "EUR": "Euro", "USD": "US Dollar", "AAA": "Placeholder"}
    pinned = pin_currency_list(names, {"ZWL", "EUR", "USD", "AAA"})
    assert pinned == ["USD", "EUR", "AAA", "ZWL"]  # majors (USD, EUR) first, then alpha (AAA, ZWL)


def test_catalogue_shrink_excludes_dropped_currency():
    # currency-api is missing GBP: Frankfurter carries it, the fallback catalogue doesn't.
    names = {"USD": "US Dollar", "EUR": "Euro", "GBP": "British Pound"}
    pinned = pin_currency_list(names, {"USD", "EUR"})
    assert "GBP" not in pinned
    assert set(pinned) == {"USD", "EUR"}


def test_weekend_walk_back_and_monday_walk_back():
    assert previous_business_day(date(2026, 8, 10)) == date(2026, 8, 7)  # Monday -> Friday
    assert previous_business_day(date(2026, 8, 11)) == date(2026, 8, 10)  # Tuesday -> Monday
    assert previous_business_day(date(2026, 8, 9)) == date(2026, 8, 7)  # Sunday -> Friday


def _seed_rates(latest_rates, previous_rates=None):
    pinned = ["USD", "EUR"]  # MAJORS order: USD before EUR
    latest = build_snapshot({"rates": latest_rates}, date(2026, 8, 11), pinned)
    previous = build_snapshot({"rates": previous_rates or latest_rates}, date(2026, 8, 10), pinned)
    return pinned, latest, previous


def test_valid_snapshot_passes_self_checks():
    pinned, latest, previous = _seed_rates({"USD": "1.15"})
    run_self_checks(pinned, date(2026, 8, 11), date(2026, 8, 10), {"latest": latest, "previous": previous})


def test_zero_rate_rejected():
    pinned, latest, previous = _seed_rates({"USD": "0"})
    try:
        run_self_checks(pinned, date(2026, 8, 11), date(2026, 8, 10), {"latest": latest, "previous": previous})
        raise SystemExit("expected AssertionError for a zero rate")
    except AssertionError:
        pass


def test_negative_rate_rejected():
    pinned, latest, previous = _seed_rates({"USD": "-1.15"})
    try:
        run_self_checks(pinned, date(2026, 8, 11), date(2026, 8, 10), {"latest": latest, "previous": previous})
        raise SystemExit("expected AssertionError for a negative rate")
    except AssertionError:
        pass


def test_non_numeric_rate_rejected():
    pinned, latest, previous = _seed_rates({"USD": "N/A"})
    try:
        run_self_checks(pinned, date(2026, 8, 11), date(2026, 8, 10), {"latest": latest, "previous": previous})
        raise SystemExit("expected AssertionError for a non-numeric rate")
    except AssertionError:
        pass


def test_non_consecutive_business_days_rejected():
    pinned, latest, previous = _seed_rates({"USD": "1.15"})
    try:
        # previous is Friday the 7th, not the business day right before Tuesday the 11th (Monday the 10th).
        run_self_checks(pinned, date(2026, 8, 11), date(2026, 8, 7), {"latest": latest, "previous": previous})
        raise SystemExit("expected AssertionError for a non-consecutive previous date")
    except AssertionError:
        pass


def test_missing_rate_key_becomes_null_not_a_crash():
    # USD entirely absent from the raw response (e.g. a provider data gap for one date).
    pinned = ["USD", "EUR"]
    snapshot = build_snapshot({"rates": {}}, date(2026, 8, 11), pinned)
    assert snapshot["rates"]["USD"] is None  # not a KeyError
    try:
        run_self_checks(pinned, date(2026, 8, 11), date(2026, 8, 10), {"latest": snapshot, "previous": snapshot})
        raise SystemExit("expected AssertionError for a missing rate")
    except AssertionError:
        pass


def test_nan_and_infinity_rates_rejected():
    for bad in ("NaN", "Infinity", "-Infinity"):
        pinned, latest, previous = _seed_rates({"USD": bad})
        try:
            run_self_checks(pinned, date(2026, 8, 11), date(2026, 8, 10), {"latest": latest, "previous": previous})
            raise SystemExit(f"expected AssertionError for rate={bad!r}")
        except AssertionError:
            pass


if __name__ == "__main__":
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    for test in tests:
        test()
        print(f"ok  {test.__name__}")
    print(f"{len(tests)} passed")
