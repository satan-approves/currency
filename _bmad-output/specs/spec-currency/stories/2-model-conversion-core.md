---
title: 'Story 2 — Model + conversion core'
type: 'feature'
created: '2026-08-12'
status: 'done'
review_loop_iteration: 0
context: []
baseline_commit: '2f917ed2d9f1eb2caeb149f7ee81633555b3b2e8'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Only Compose scaffolding exists (story 1). Every later story (state holder, rates pipeline, UI) needs the shared pure-Kotlin types and the one conversion formula they all read from — without it each surface would compute its own numbers and round differently.

**Approach:** Add `model/CurrencyInfo.kt` and `model/RateSnapshot.kt` (typed to match the assets story 1 already generates), a single pure conversion module implementing AD-2's `amount × rate[to] / rate[from]` formula plus the change-indicator calc, and one shared BigDecimal-path formatter (AD-7) that both the conversion tests and later UI stories call.

## Boundaries & Constraints

**Always:** `model/` stays pure Kotlin — no Android imports (spine's dependency diagram); all math is `BigDecimal`, never `Double`; snapshot rates are keyed by uppercase ISO-4217 code and stored against EUR=1 (AD-2); converted amounts round to the currency's ISO-4217 fraction digits via `java.util.Currency`, HALF_UP; displayed rates round to 4 significant digits via `MathContext`; formatter output is locale-free (plain decimal point) — locale display is a later ui-edge concern (AD-7).

**Ask First:** none anticipated.

**Never:** `AppState`/ViewModel (story 3's scope); any `@Serializable`/DataStore/JSON (de)serialization on these types (deferred to story 3/4 when persistence and the pipeline actually consume them — avoids a schema neither story needs yet); locale-aware amount parsing/display (ui edge, story 6+); the 12-significant-digit input cap (story 6's input handler); "+"/"−" sign rendering on change indicators (ui rendering, story 7).

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| Happy-path convert | amount=10, from=EUR, to=USD, rate USD=1.154 (EUR=1) | `11.54` (2 dp, HALF_UP) | N/A |
| Zero-decimal currency | amount=1, from=EUR, to=JPY, rate JPY=183.72 | `184` (0 dp) | N/A |
| Change indicator, no previous snapshot | `previous = null` | `null` (hidden, never computed across a gap) | N/A |
| Change indicator, code missing from previous | code absent from `previous.rates` | `null` | N/A |
| Rate formatting, 4 significant digits | rate=1.15547 | `1.155` | N/A |
| Convert with an unknown from/to code | code absent from `snapshot.rates` | — | throws (AD-11 keeps this unreachable via UI; fail fast, not silent) |

</frozen-after-approval>

## Code Map

- `app/src/main/kotlin/com/maxivanov/currency/ui/AppRoot.kt` -- existing sibling package; confirms `model` sits alongside `ui` with no reverse import.
- `app/src/main/assets/seed-rates.json` -- `{latest:{date,rates:{CODE:"decimal-string"}}, previous:{...}}` — `RateSnapshot` must match one `latest`/`previous` entry.
- `app/src/main/assets/currencies.json` -- ordered `{code,name}[]` — `CurrencyInfo` must match one entry.
- `gradle/libs.versions.toml`, `app/build.gradle.kts` -- version catalog / module deps; no JUnit entry yet.

## Tasks & Acceptance

**Execution:**
- [x] `app/src/main/kotlin/com/maxivanov/currency/model/CurrencyInfo.kt` -- new `data class CurrencyInfo(val code: String, val name: String)` -- matches `currencies.json` (AD-12 shared schema).
- [x] `app/src/main/kotlin/com/maxivanov/currency/model/RateSnapshot.kt` -- new `data class RateSnapshot(val date: LocalDate, val rates: Map<String, BigDecimal>)` -- matches one `seed-rates.json` entry (AD-3, AD-12).
- [x] `app/src/main/kotlin/com/maxivanov/currency/model/Conversion.kt` -- new pure functions: cross-rate, converted amount (ISO fraction-digit rounding), change percent (null on missing previous/code) -- the single conversion core (AD-2).
- [x] `app/src/main/kotlin/com/maxivanov/currency/model/MoneyFormat.kt` -- new shared formatter: format amount (ISO fraction digits) and format rate (4 significant digits) -- one formatter for all three surfaces (AD-7).
- [x] `gradle/libs.versions.toml`, `app/build.gradle.kts` -- add JUnit4 `testImplementation` only -- test-only, no runtime/APK impact, so outside AD-9's production-dependency budget.
- [x] `app/src/test/kotlin/com/maxivanov/currency/model/ConversionTest.kt` -- new; covers the matrix's conversion/change-percent rows.
- [x] `app/src/test/kotlin/com/maxivanov/currency/model/MoneyFormatTest.kt` -- new; covers the matrix's formatting row plus a 2-decimal amount case.

**Acceptance Criteria:**
- Given the seed snapshot's EUR/USD rates, when converting 10 EUR to USD, then the result is the `BigDecimal` `11.54`.
- Given a snapshot with no previous, when computing its change percent, then the result is `null`, not an exception or a zero.
- Given rate `1.15547`, when formatting it, then the output string carries exactly 4 significant digits.

## Spec Change Log

## Design Notes

`java.time.LocalDate` and `java.util.Currency` are plain JDK, natively available from minSdk 26 (Android 8.0) with no desugaring — both stay import-clean for `model`. One `MathContext`-based approach covers both roundings: `RoundingMode.HALF_UP` scaled to ISO fraction digits for amounts, `MathContext(4, HALF_UP)` for rates.

## Verification

**Commands:**
- `./gradlew testDebugUnitTest` -- expected: exits 0, `ConversionTest` + `MoneyFormatTest` pass. This sandbox has no Android SDK (story 1 precedent) — expect Gradle's SDK-not-found error here instead; the real run happens in Android Studio.

**Manual checks (if no CLI):**
- Open the project in Android Studio; run `ConversionTest` and `MoneyFormatTest`; confirm both pass.

## Suggested Review Order

**Conversion core (AD-2)**

- Entry point — the cross-rate formula every other function builds on; throws on a code missing from the snapshot (AD-11 makes this unreachable via the UI).
  [`Conversion.kt:16`](../../../../app/src/main/kotlin/com/maxivanov/currency/model/Conversion.kt#L16)

- Converted-amount rounding now delegates to the one shared helper instead of duplicating it — review fix for a review-found duplication.
  [`Conversion.kt:28`](../../../../app/src/main/kotlin/com/maxivanov/currency/model/Conversion.kt#L28)

- Change-percent's null-hiding guards, including the post-review zero-previous-rate guard that stops a crash on a degenerate rate.
  [`Conversion.kt:37`](../../../../app/src/main/kotlin/com/maxivanov/currency/model/Conversion.kt#L37)

**Shared formatter (AD-7)**

- The extracted rounding helper — the fix for the duplicated fraction-digit logic; `coerceAtLeast(0)` guards pseudo-currencies with no minor unit.
  [`MoneyFormat.kt:31`](../../../../app/src/main/kotlin/com/maxivanov/currency/model/MoneyFormat.kt#L31)

- `formatAmount`/`formatRate` — the two locale-free display strings every later UI surface will call.
  [`MoneyFormat.kt:17`](../../../../app/src/main/kotlin/com/maxivanov/currency/model/MoneyFormat.kt#L17)

**Model types**

- `RateSnapshot` — one dated rate map, quoted against EUR=1, matching `seed-rates.json`'s shape.
  [`RateSnapshot.kt:11`](../../../../app/src/main/kotlin/com/maxivanov/currency/model/RateSnapshot.kt#L11)

- `CurrencyInfo` — matches one `currencies.json` entry.
  [`CurrencyInfo.kt:7`](../../../../app/src/main/kotlin/com/maxivanov/currency/model/CurrencyInfo.kt#L7)

**Tests**

- Signed change-percent and the zero-rate/missing-code guards — the review-added cases that actually pin the formula down.
  [`ConversionTest.kt:71`](../../../../app/src/test/kotlin/com/maxivanov/currency/model/ConversionTest.kt#L71)

- Genuine cross-rate (USD→JPY) — the first test that isn't a divide-by-1 shortcut.
  [`ConversionTest.kt:31`](../../../../app/src/test/kotlin/com/maxivanov/currency/model/ConversionTest.kt#L31)

- HALF_UP tie-boundary cases for both formatters — distinguish HALF_UP from HALF_EVEN, which the original tests couldn't.
  [`MoneyFormatTest.kt:29`](../../../../app/src/test/kotlin/com/maxivanov/currency/model/MoneyFormatTest.kt#L29)

**Build config**

- JUnit4 added `testImplementation`-only — no runtime/APK impact, outside AD-9's production-dependency budget.
  [`build.gradle.kts:39`](../../../../app/build.gradle.kts#L39)
