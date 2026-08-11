---
title: 'Story 1 — Project scaffold + asset pipeline'
type: 'feature'
created: '2026-08-11'
status: 'done'
review_loop_iteration: 0
context: []
baseline_commit: 'NO_VCS'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** No code exists yet — only planning docs (`_bmad-output/specs/spec-currency/`). Every later story needs a buildable Kotlin/Compose skeleton and the two build-time data assets (pinned currency list, seed rates) the app boots from offline.

**Approach:** `git init`; scaffold a single-module Gradle/Kotlin/Compose Android project matching the spine's Stack table and `ui`/`data`/`model` layering; add `tools/pin_currencies.py`, a stdlib-only script that computes the Frankfurter∩currency-api currency intersection and writes `app/src/main/assets/currencies.json` + `seed-rates.json` from live provider data (AD-5, AD-12).

## Boundaries & Constraints

**Always:** Stack versions exactly per spine (Kotlin 2.3.20, AGP 9.2.0, Gradle 9.4.1, JDK 17, Compose BOM 2026.06.01; DataStore 1.2.1 / OkHttp 5.4.0 / kotlinx.serialization 1.11.0 pinned in the version catalog even though unused until stories 2-4); minSdk 26 / targetSdk 36; single `app` module; `seed-rates.json` rates are decimal-preserving JSON strings, never bare floats; `currencies.json` is an ordered `{code,name}[]`, majors-first then alphabetical, with the majors list documented as a code comment in the script.

**Ask First:** any dependency outside AD-9's allowed set (AndroidX/Jetpack, OkHttp, kotlinx.serialization) if implementation is tempted to add one.

**Never:** `git commit` or `git push` — this story initializes the repo only and leaves it uncommitted (separate hard rule, confirm with Max before either); any Material3/Material component (nothing on screen needs one yet); hand-written `data`/`model` placeholder files with no real content — stories 2-4 create those packages when they have something to put in them.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| Pin script normal run | Both providers reachable | `currencies.json` (majors-first, then alphabetical) + `seed-rates.json` (latest + previous-business-day snapshot, EUR=1 injected) written | N/A |
| Provider catalogue shrinks | currency-api drops a Frankfurter currency | Intersection excludes it; pinned list shrinks accordingly, not hardcoded | Script logs the drop, still writes valid output |
| Latest published date is a Monday | Walking back one business day | Previous snapshot resolves to Friday (skips Sat/Sun) | N/A |
| Malformed provider response | A rate is zero, negative, or non-numeric | Self-check assertion fails before any file is written | Script aborts, non-zero exit, no partial output |

</frozen-after-approval>

## Code Map

- `settings.gradle.kts`, root `build.gradle.kts`, `gradle/libs.versions.toml` — version catalog pins the six Stack entries above; root project name `currency`, `include(":app")`.
- Gradle wrapper — bootstrap via the machine's already-cached Gradle 8.13 (`~/.gradle/wrapper/dists/gradle-8.13-bin/*/gradle-8.13/bin/gradle wrapper --gradle-version 9.4.1 --distribution-type bin`) so `gradlew` / `gradle-wrapper.jar` target 9.4.1 without needing a fresh 9.4.1 download right now.
- `app/build.gradle.kts` — `com.android.application` + Kotlin (AGP 9 has built-in Kotlin, no separate KGP plugin); `applicationId "com.maxivanov.currency"` (default — confirm/override at checkpoint), minSdk 26, targetSdk 36, `buildFeatures.compose = true`; deps: core-ktx, lifecycle-runtime-ktx, activity-compose, Compose BOM + ui / ui-graphics / ui-tooling-preview / foundation. No material3 dependency.
- `app/src/main/AndroidManifest.xml`, `MainActivity.kt` (root package, sibling to `ui`/`data`/`model` per the Structural Seed) — single launcher Activity, `setContent { AppRoot() }`.
- `app/src/main/kotlin/com/maxivanov/currency/ui/AppRoot.kt` — one trivial Composable proving Compose renders.
- `app/src/main/assets/` — the pin script's two output files.
- `tools/pin_currencies.py` — stdlib only (`urllib.request`, `json`, `decimal`, `pathlib`). Fetches Frankfurter `/v1/currencies` + currency-api's `currencies.json` (jsDelivr CDN), intersects (uppercased), orders majors-first (`MAJORS = [USD,EUR,GBP,JPY,CHF,CAD,AUD,NZD,CNY,HKD,SGD]`, documented in-file) then alphabetical by code. For seed rates: Frankfurter `/v1/latest` gives the true latest published date; previous business day = latest − 1, walked back over Sat/Sun; fetch both via Frankfurter's path-style historical endpoint `/v1/{date}` — **confirmed live: its `?date=` query param is a silent no-op**, note for story 4's rates pipeline too. Parses each response with `json.loads(text, parse_float=decimal.Decimal)` so rate text never round-trips through `float`; injects `"EUR": "1"` into both snapshots; restricts each snapshot's rates to the pinned list.
- `.gitignore` — standard Android/Gradle/IDE ignores + `__pycache__`.

## Tasks & Acceptance

**Execution:**
- [x] `git init` at repo root — no commit.
- [x] `.gitignore`, `settings.gradle.kts`, root `build.gradle.kts`, `gradle/libs.versions.toml` — new, per Code Map.
- [x] Gradle wrapper files — generate via the cached-Gradle bootstrap above, targeting 9.4.1.
- [x] `app/build.gradle.kts`, `AndroidManifest.xml` — new module config. (Required one plugin the spec didn't name: `org.jetbrains.kotlin.plugin.compose`, version-pinned to Kotlin 2.3.20 — Kotlin 2.0+'s separate Compose-compiler plugin, needed even with AGP 9's built-in Kotlin. Added to the catalog and documented in-file.)
- [x] `MainActivity.kt`, `ui/AppRoot.kt` — new, minimal Compose entry point (uses `foundation.BasicText`, not Material).
- [x] `tools/pin_currencies.py` — new; implements the algorithm from Code Map with an assert-based self-check (pinned list non-empty and includes EUR/USD; order = majors-then-alphabetical with no dupes; both snapshot dates are valid consecutive business days; every pinned code has a positive-decimal rate in both snapshots; `latest.rates["EUR"] == "1"`) run before any file is written.
- [x] Run the script for real against live Frankfurter + currency-api endpoints; its output files land in `app/src/main/assets/` (a file write, not a `git commit`).
- [x] `tools/test_pin_currencies.py` — new, added during Matrix Test Audit; offline (no network) assert-based tests for the two I/O-matrix rows the live run alone doesn't exercise (catalogue shrink, malformed/zero/negative rate rejection), plus the business-day walk-back and the happy path. `python3 tools/test_pin_currencies.py` exits 0, 8/8 pass.

**Acceptance Criteria:**
- Given a clean checkout, when `python3 tools/pin_currencies.py` runs, then it exits 0 and both asset files exist with valid JSON matching the Code Map shapes.
- Given the generated `currencies.json`, when read, then EUR/USD/GBP appear before any alphabetical-only entry and no code repeats.
- Given no Android SDK is installed in this dev sandbox, when `./gradlew` is invoked, then Gradle's own SDK-not-found error is the only failure (the config itself is syntactically valid) — full sync/build verification happens in Android Studio, already installed on this machine.

## Spec Change Log

## Design Notes

`seed-rates.json` ships already normalized (EUR injected, decimal-string rates, restricted to the pinned list) so app bootstrap (story 3, AD-6) can deserialize it straight into the snapshot-pair model with zero extra processing — it's the literal first-launch cache, not a raw provider dump needing a second normalization pass.

## Verification

**Commands:**
- `python3 tools/pin_currencies.py` -- expected: exit 0, `app/src/main/assets/currencies.json` and `seed-rates.json` written and all self-check assertions pass.
- `python3 tools/test_pin_currencies.py` -- expected: exit 0, all offline tests pass (catalogue-shrink exclusion, malformed/zero/negative/non-finite rate rejection, missing-rate-key handling, business-day walk-back, happy path). Live-run coverage alone doesn't exercise these branches; this is the actual regression guard for them.
- `git status` -- expected: repo initialized, working tree has untracked/new files, nothing committed.

**Manual checks (if no CLI):**
- Open the project root in Android Studio; confirm Gradle sync completes and it provisions its own Android SDK + Gradle 9.4.1 — this sandbox has no Android SDK, so no CLI build check is possible here.

## Suggested Review Order

**Currency pinning & seed-rate generation (the real logic in this story)**

- Entry point — orchestrates catalogue fetch, intersection, and the two-snapshot seed build; note it reuses `latest_probe` instead of re-fetching the same day.
  [`pin_currencies.py:121`](../../../../tools/pin_currencies.py#L121)

- Intersection + majors-first ordering; logs (not silently drops) any Frankfurter currency missing from the fallback catalogue.
  [`pin_currencies.py:61`](../../../../tools/pin_currencies.py#L61)

- The validation gate — every self-check that must hold before any file is written, including the NaN/Infinity guard added post-review.
  [`pin_currencies.py:87`](../../../../tools/pin_currencies.py#L87)

- A missing pinned-currency key becomes `None`, not a raw `KeyError` — routes into the gate above instead of crashing before it runs.
  [`pin_currencies.py:76`](../../../../tools/pin_currencies.py#L76)

- Business-day walk-back (Mon–Fri only, no holiday table) — the only pure function, self-tested inline at import time.
  [`pin_currencies.py:49`](../../../../tools/pin_currencies.py#L49)

- Fails loud if run under `-O`/`PYTHONOPTIMIZE`, which would otherwise silently strip every `assert` above.
  [`pin_currencies.py:37`](../../../../tools/pin_currencies.py#L37)

**Compose entry point**

- Single-Activity launch, `setContent { AppRoot() }` — nothing else happens yet by design.
  [`MainActivity.kt:8`](../../../../app/src/main/kotlin/com/maxivanov/currency/MainActivity.kt#L8)

- Trivial root composable proving Compose renders; deliberately Material-free (`BasicText`, not `Text`).
  [`AppRoot.kt:14`](../../../../app/src/main/kotlin/com/maxivanov/currency/ui/AppRoot.kt#L14)

**Build configuration**

- Module config — namespace/applicationId default, minSdk/targetSdk, and the Compose-compiler plugin AGP 9's built-in Kotlin still requires separately (verified against AGP 9 release notes).
  [`app/build.gradle.kts:1`](../../../../app/build.gradle.kts#L1)

- Version catalog — the six spine-pinned Stack entries, three of them unused until stories 2-4.
  [`libs.versions.toml:1`](../../../../gradle/libs.versions.toml#L1)

**Tests**

- Offline (no-network) coverage for the two matrix rows the live run alone never exercises, plus the new missing-key/NaN/Infinity cases.
  [`test_pin_currencies.py:1`](../../../../tools/test_pin_currencies.py#L1)
