#!/usr/bin/env python3
"""Pin the supported currency list and seed exchange rates (AD-5, AD-12).

stdlib-only. Computes the Frankfurter ∩ currency-api currency intersection and
writes two build-time assets consumed by the app at first launch:

  app/src/main/assets/currencies.json  — ordered [{code, name}], majors-first
                                          then alphabetical (AD-12).
  app/src/main/assets/seed-rates.json  — {"latest": {...}, "previous": {...}}
                                          snapshot pair, EUR injected, rates as
                                          decimal-preserving JSON strings.

Run: python3 tools/pin_currencies.py
"""

import decimal
import json
import sys
import urllib.request
from datetime import date, timedelta
from pathlib import Path

FRANKFURTER_CURRENCIES_URL = "https://api.frankfurter.dev/v1/currencies"
FRANKFURTER_LATEST_URL = "https://api.frankfurter.dev/v1/latest"
FRANKFURTER_HISTORICAL_URL = "https://api.frankfurter.dev/v1/{date}"  # path-style; ?date= is a confirmed no-op
CURRENCY_API_CURRENCIES_URL = (
    "https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies.json"
)

# Ranking for "majors-first" ordering (AD-12); everything else is alphabetical by code.
MAJORS = ["USD", "EUR", "GBP", "JPY", "CHF", "CAD", "AUD", "NZD", "CNY", "HKD", "SGD"]

ASSETS_DIR = Path(__file__).resolve().parent.parent / "app" / "src" / "main" / "assets"

# ponytail: this script's entire validation strategy is `assert`. -O/PYTHONOPTIMIZE strips
# asserts silently, which would let bad data through with zero warning — fail loud instead.
if not __debug__:
    raise SystemExit("pin_currencies.py relies on assert for validation; rerun without -O/PYTHONOPTIMIZE.")


def fetch_json(url: str, decimal_rates: bool = False):
    req = urllib.request.Request(url, headers={"User-Agent": "pin_currencies.py"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        text = resp.read().decode("utf-8")
    # parse_float=Decimal: rate text never round-trips through a binary float.
    return json.loads(text, parse_float=decimal.Decimal if decimal_rates else float)


def previous_business_day(d: date) -> date:
    prev = d - timedelta(days=1)
    while prev.weekday() >= 5:  # Saturday=5, Sunday=6
        prev -= timedelta(days=1)
    return prev


# ponytail: cheap self-check of the pure branch (weekend walk-back), no network needed.
assert previous_business_day(date(2026, 8, 10)) == date(2026, 8, 7)  # Monday -> Friday
assert previous_business_day(date(2026, 8, 11)) == date(2026, 8, 10)  # Tuesday -> Monday


def pin_currency_list(frank_names: dict, capi_codes: set) -> list:
    frank_codes = set(frank_names)
    dropped = sorted(frank_codes - capi_codes)
    if dropped:
        print(
            f"[pin_currencies] currency-api catalogue is missing {len(dropped)} "
            f"Frankfurter currency/ies, excluded from pinned list: {', '.join(dropped)}",
            file=sys.stderr,
        )
    intersection = frank_codes & capi_codes
    majors_present = [c for c in MAJORS if c in intersection]
    rest = sorted(c for c in intersection if c not in MAJORS)
    return majors_present + rest


def build_snapshot(raw: dict, queried_date: date, pinned: list) -> dict:
    rates = {}
    for code in pinned:
        if code == "EUR":
            rates[code] = "1"
        else:
            value = raw["rates"].get(code)  # missing key -> None, caught by run_self_checks, not a raw KeyError
            rates[code] = str(value) if value is not None else None
    return {"date": queried_date.isoformat(), "rates": rates}


def run_self_checks(pinned: list, latest_date: date, previous_date: date, seed_rates: dict) -> None:
    assert pinned, "pinned currency list is empty"
    assert "EUR" in pinned and "USD" in pinned, "pinned list must include EUR and USD"
    assert len(pinned) == len(set(pinned)), "pinned list has duplicate codes"

    majors_present = [c for c in MAJORS if c in pinned]
    assert pinned[: len(majors_present)] == majors_present, "majors are not first / not in MAJORS order"
    tail = pinned[len(majors_present):]
    assert tail == sorted(tail), "non-major tail is not alphabetical"

    assert latest_date.weekday() < 5, f"latest date {latest_date} is not a business day"
    assert previous_date.weekday() < 5, f"previous date {previous_date} is not a business day"
    assert previous_date < latest_date, "previous snapshot date must precede latest"
    assert previous_business_day(latest_date) == previous_date, (
        "previous date is not the business day immediately preceding latest"
    )

    for label in ("latest", "previous"):
        rates = seed_rates[label]["rates"]
        for code in pinned:
            raw_value = rates.get(code)
            try:
                rate = decimal.Decimal(raw_value) if raw_value is not None else None
            except decimal.InvalidOperation:
                rate = None
            # is_finite() first: comparing a NaN Decimal with `>` raises InvalidOperation.
            valid = rate is not None and rate.is_finite() and rate > 0
            assert valid, (
                f"{label} snapshot has a missing/non-finite/non-positive/non-numeric rate for {code}: {raw_value!r}"
            )

    assert seed_rates["latest"]["rates"]["EUR"] == "1", 'latest.rates["EUR"] must be "1"'


def main() -> None:
    frank_names = fetch_json(FRANKFURTER_CURRENCIES_URL)  # {code: name}
    capi_names = fetch_json(CURRENCY_API_CURRENCIES_URL)  # {lowercase code: name}, includes crypto
    capi_codes = {code.upper() for code in capi_names}

    pinned = pin_currency_list(frank_names, capi_codes)
    currencies_json = [{"code": code, "name": frank_names[code]} for code in pinned]

    latest_probe = fetch_json(FRANKFURTER_LATEST_URL, decimal_rates=True)
    latest_date = date.fromisoformat(latest_probe["date"])  # true latest published date
    previous_date = previous_business_day(latest_date)

    # latest_probe already carries latest_date's rates — no need to re-fetch the same day.
    previous_raw = fetch_json(FRANKFURTER_HISTORICAL_URL.format(date=previous_date.isoformat()), decimal_rates=True)

    seed_rates = {
        "latest": build_snapshot(latest_probe, latest_date, pinned),
        "previous": build_snapshot(previous_raw, previous_date, pinned),
    }

    run_self_checks(pinned, latest_date, previous_date, seed_rates)

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS_DIR / "currencies.json").write_text(
        json.dumps(currencies_json, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    (ASSETS_DIR / "seed-rates.json").write_text(
        json.dumps(seed_rates, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )

    print(f"[pin_currencies] wrote {len(pinned)} currencies; latest={latest_date}, previous={previous_date}")


if __name__ == "__main__":
    main()
