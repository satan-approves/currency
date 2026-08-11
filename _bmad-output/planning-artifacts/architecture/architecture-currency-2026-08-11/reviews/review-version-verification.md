# Review — Version & Reality Verification

**Lens:** Every committed decision web-researched or reality-checked, not asserted from training data.
**Reviewed:** ARCHITECTURE-SPINE.md (+ .memlog.md verification claims), 2026-08-11.
**Method:** Independent WebSearch/WebFetch spot-checks of every stack pin and both live provider APIs — memlog not trusted blindly.

## Verdict

**PASS with notes.** Every named technology exists, is alive, and fits the design. The riskiest claims (AGP 9 on JDK 17, Frankfurter v2 date-parameter access to a previous business day, currency-api's dual-host date-versioned URLs, the Play API-36 deadline) all check out against live sources. Two version pins are stale-but-valid (OkHttp, kotlinx.serialization), and one live-API nuance (Frankfurter v2 responses carry per-entry dates, not one snapshot date) deserves a conscious line in the spine or the implementing story.

## Per-claim status

### Stack table

| Claim | Status | Finding | Source |
| --- | --- | --- | --- |
| Kotlin 2.3.20 | **Verified — current** | Released 2026-03-16; still the latest stable as of Aug 2026 (2.4.x not yet stable). | [JetBrains blog](https://blog.jetbrains.com/kotlin/2026/03/kotlin-2-3-20-released/), [kotlinlang releases](https://kotlinlang.org/docs/releases.html) |
| AGP 9.2.0 / JDK 17 | **Verified — current** | AGP 9.2.0 (April 2026) is real. Official release notes: **min and default JDK 17** — the "AGP 9 requires JDK 21" worry is disproved. Requires Gradle 9.4.1; max supported API 37, so compileSdk/targetSdk 36 is fine. Note: AGP 9 enables built-in Kotlin by default (runtime KGP dep ≥ 2.2.10; 2.3.20 satisfies it) — do not apply `org.jetbrains.kotlin.android` separately. | [AGP 9.2.0 release notes](https://developer.android.com/build/releases/agp-9-2-0-release-notes), [AGP 9.0 release notes](https://developer.android.com/build/releases/agp-9-0-0-release-notes) |
| Compose BOM 2026.06.01 | **Verified — current** | Newest BOM in the official mapping (top of list; maps to compose-ui 1.11.4, material3 1.4.0). | [BOM mapping](https://developer.android.com/develop/ui/compose/bom/bom-mapping) |
| DataStore 1.2.1 | **Verified — current** | Released 2026-03-11; latest stable (only 1.3.0-alpha newer). | [AndroidX releases](https://developer.android.com/jetpack/androidx/releases/datastore), [mvnrepository 1.2.1](https://mvnrepository.com/artifact/androidx.datastore/datastore-preferences/1.2.1) |
| OkHttp 5.1 | **Stale (valid but behind)** | 5.1.0 shipped 2025-07-07; latest is **5.4.0** (2026). Pin 5.4.x at project setup, or record 5.1 as a deliberate choice. | [OkHttp changelog](https://github.com/square/okhttp/blob/master/CHANGELOG.md), [5.1.0 prep commit](https://github.com/square/okhttp/commit/d2dd1806973f7355b07a45fb1ef6a1bcfc094fdb) |
| kotlinx.serialization 1.9.0 | **Stale (valid but behind)** | 1.9.0 exists but targets Kotlin 2.2; latest stable is **1.11.0** (1.10.0 between). With Kotlin 2.3.20, pin 1.10+/1.11 at project setup. The memlog's "web-verified 1.9.0" checked existence, not currency. | [kotlinx.serialization releases](https://github.com/Kotlin/kotlinx.serialization/releases) |
| minSdk 26 / targetSdk 36 | **Verified** | Play policy confirmed: new apps and updates must target **API 36 from 2026-08-31** (extension possible to 2026-11-01). The spine's parenthetical is accurate — and this app's first upload will land after the deadline, so 36 is mandatory, not optional. `VIRTUAL_KEY` and `java.time` both clear minSdk 26 (below). | [Play Console Help](https://support.google.com/googleplay/android-developer/answer/11926878?hl=en) |

### Rate providers (live reality checks)

| Claim | Status | Finding | Source |
| --- | --- | --- | --- |
| Frankfurter v2 live, keyless, at `api.frankfurter.dev/v2/rates` | **Verified live** | Fetched 2026-08-11: valid JSON, base EUR, no key. Docs confirm v2 endpoints (`/rates`, `/currencies`, `/providers`), JSON/CSV/NDJSON. | Live fetch of [api.frankfurter.dev/v2/rates](https://api.frankfurter.dev/v2/rates); [frankfurter.dev docs](https://frankfurter.dev/) |
| `date` parameter / previous-business-day access | **Verified live** | `?date=2026-08-07` (a Friday) returned **168 entries, all carrying that same date** — the two-snapshot design's "fetch latest + previous business day in one refresh" is supported by explicit date-pinned queries. Docs confirm `date`, plus `from`/`to` time series. | Live fetch of `…/v2/rates?date=2026-08-07`; [frankfurter.dev](https://frankfurter.dev/) |
| **Nuance: per-entry dates** | **Reality-check finding** | The default (no-date) response mixes dates (2026-08-11 and 2026-08-10 in one payload), and a Sunday query (`?date=2026-08-09`) returned some entries dated 2026-08-09 — v2 aggregates 84 central banks, several of which publish on weekends and outside the ECB's 16:30 CET window. Implications: (1) the implementation should fetch both snapshots via explicit `date=` params and treat the **query date** as the snapshot date (AD-3's header-date rule), never the mixed per-entry dates; (2) AD-4's 16:30-CET heuristic governs when to fetch, which stays sound, but it models only the ECB subset of v2's sources; (3) currencies that didn't republish between the two snapshot dates will show zero change in FR-12 — acceptable, but make it a conscious line in the implementing story. | Live fetches, 2026-08-11 |
| "201 currencies" | **Verified as docs claim; live coverage differs** | The docs do say 201 currencies / 84 central banks (memlog accurate on the docs). But live `/v2/rates` full-coverage responses carry **168 quotes + EUR ≈ 169**, and `/v2/currencies` lists 316 records. The marketing number is not the operative coverage. Harmless: AD-5 pins the list by script-generated intersection of live catalogues, not by any headline count — the spine is correctly insulated. | [frankfurter.dev](https://frankfurter.dev/); live fetches of `/v2/rates`, `/v2/currencies` |
| currency-api: jsDelivr primary + Cloudflare Pages fallback documented | **Verified** | README documents both: `https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@{date}/{apiVersion}/{endpoint}` and fallback `https://{date}.currency-api.pages.dev/{apiVersion}/{endpoint}`. Project active ("Daily Updated", live publish workflow), no deprecation notice. | [github.com/fawazahmed0/exchange-api](https://github.com/fawazahmed0/exchange-api) |
| currency-api date-versioned historical URLs | **Verified** | Both hosts take a date segment (`@2024-03-06` / `2024-03-06.currency-api.pages.dev`) — the previous-day snapshot from the fallback path is achievable. | Same README |
| Catalogue overlap plausible for build-time intersection | **Verified plausible** | currency-api claims 200+ currencies incl. crypto/metals, superset of common fiat; intersection with Frankfurter's ~169 live fiat set is realistic. Reminder for the pin script: currency-api uses **lowercase** codes — AD-5's normalize-at-fetch-boundary rule and the uppercase-ISO convention already cover this. | Same README |

### Platform API claims

| Claim | Status | Finding | Source |
| --- | --- | --- | --- |
| `HapticFeedbackConstants.VIRTUAL_KEY` on API 26+ | **Verified** | Added in API level 5, not deprecated — comfortably available on minSdk 26. | [Archived official reference](https://stuff.mit.edu/afs/sipb/project/android/docs/reference/android/view/HapticFeedbackConstants.html) (mirror of developer.android.com) |
| `reportFullyDrawn()` real and measurable | **Verified, one caveat** | Real (Activity/ComponentActivity). TTFD appears in logcat as `ActivityManager: Fully drawn {package}/.MainActivity: +XXXms`. **Caveat:** `adb shell am start -W` reports TTID only — TTFD must be read from the logcat line. The spine's AD-10 wording ("p90 time-to-fully-drawn") is correct; the memlog's earlier `am start -W` measurement line is superseded and should not survive into the release checklist as the TTFD tool. | [Launch-time vitals doc](https://developer.android.com/topic/performance/vitals/launch-time) |

### Memlog verification-quality notes

- The memlog's `(version)` entries dated 2026-08-11 are genuine for existence and mostly for currency (Kotlin, AGP, BOM, DataStore, targetSdk policy all re-confirmed here). Two pins (OkHttp 5.1, serialization 1.9.0) passed an existence check but not a latest-version check.
- Memlog line "Compose 1.7+ current standard" is a stale research fragment (Compose UI is at 1.11.4 under BOM 2026.06.01); it doesn't bind anything in the spine — ignore, don't propagate.
- Memlog's cold-start line still names `adb shell am start -W` as the pinned measurement; the reconciled spine (reportFullyDrawn/TTFD) is the operative rule — see caveat above.

## Recommended actions (all minor)

1. Bump OkHttp to 5.4.x and kotlinx.serialization to 1.11.x (or record 5.1/1.9.0 as deliberate pins) — one-line stack-table edits, no design impact.
2. Add one sentence to AD-3 (or the fetch story): snapshots are fetched with explicit `date=` params and the snapshot's date is the query date; per-entry response dates are ignored.
3. In the AD-10 checklist, note TTFD is read from the logcat `Fully drawn` line (not `am start -W`).
