---
id: SPEC-currency
companions:
  - glossary.md
  - ../../planning-artifacts/architecture/architecture-currency-2026-08-11/ARCHITECTURE-SPINE.md
  - ../../planning-artifacts/ux-designs/ux-currency-2026-08-10/DESIGN.md
  - ../../planning-artifacts/ux-designs/ux-currency-2026-08-10/EXPERIENCE.md
sources:
  - ../../planning-artifacts/prds/prd-currency-2026-08-10/prd.md
  - ../../planning-artifacts/briefs/brief-currency-2026-08-10/brief.md
  - ../../planning-artifacts/briefs/brief-currency-2026-08-10/addendum.md
---

> **Canonical contract.** This SPEC and the files in `companions:` are the complete, preservation-validated contract for what to build, test, and validate. Source documents listed in frontmatter are for traceability — consult them only if you need narrative rationale or prose color this contract intentionally omits.

# currency — fast, simple multi-currency converter

## Why

A pain to solve and a vision to realize. The XE-class converter apps pivoted into money-transfer platforms — slow to launch, promotion-flooded, steering every session toward a transaction — and their minimalist audience (travelers, expats, foreign-currency workers) is demonstrably homeless. **currency** is the pre-decline experience, faster: star the currencies you care about, type an amount in one, read it in all the others — cold-starting in under half a second, fully functional offline, selling nothing. Restraint is the product. Primary user is Max (it replaces XE on his home screen); v1 ships publicly on Google Play, Android-only. CAP ids below map 1:1 to the PRD's FR ids, which the companions reference.

## Capabilities

- **CAP-1** (FR-1)
  - **intent:** App launch lands on the main screen ready to type: amount field focused, in-app keypad up, prior session (Base, Quote, amount, Favourites) restored.
  - **success:** Cold start p90 < 500 ms from launcher tap to accepting keystrokes on a Pixel 7a; no splash, onboarding, dialog, or network wait blocks input — including offline and first-ever launch.

- **CAP-2** (FR-2)
  - **intent:** Typing, editing, or clearing the amount recomputes the Converter pair and every Favourites row.
  - **success:** Update within one frame of each keystroke; input accepts digits plus one locale-appropriate decimal separator, capped at 12 significant digits; empty input shows per-row rates only — never a 0.00 cascade.

- **CAP-3** (FR-3)
  - **intent:** One tap on the swap control exchanges Base and Quote; the typed amount is preserved and reinterpreted in the new Base.
  - **success:** Swap is a pure state change — never a network call; well contents cross-swap in place with no layout shift.

- **CAP-4** (FR-4)
  - **intent:** Tapping any Favourites row makes that currency the Base.
  - **success:** Amount preserved and reinterpreted; the previous Base remains a Favourite; rows never vanish or reorder on rebase; if the tapped row was the Quote, the previous Base becomes the Quote so the pair never reads X → X.

- **CAP-5** (FR-5)
  - **intent:** Every starred currency renders as a Favourites row: coin icon, code, name, Rate against the Base, Change indicator, and the converted amount of the current input.
  - **success:** The Quote's row carries the copper highlight, which follows Swap and rebase; rows render per DESIGN.md recipes; the section header carries the permanently visible "TAP TO CONVERT" hint.

- **CAP-6** (FR-6)
  - **intent:** The Add Currency sheet lets the user search the full supported list and star or unstar any currency without leaving it.
  - **success:** Case-insensitive live filter on code or name; each row shows its Rate against the current Base; tapping **+** stars in place (appends to the Favourites end) and the user stays for batch adding; already-starred rows show a filled star and unstar inline; the `‹` control or system back dismisses.

- **CAP-7** (FR-7)
  - **intent:** Tapping a Favourite's star unstars it; the currency remains available on the Add Currency sheet.
  - **success:** Unstarring the active Base — or any unstar that would drop the list below Base + one Favourite — is a silent no-op; unstarring the Quote passes Quote (and its highlight) to the first non-Base Favourite in list order.

- **CAP-8** (FR-8)
  - **intent:** First launch is immediately usable: Base inferred from device locale, majors pre-starred.
  - **success:** Base = locale currency matched against the pinned list, else USD; Favourites = [Base, EUR, USD, GBP] deduplicated in that order; first-ever launch with no network serves bundled seed rates stamped with their date; no onboarding, no permission prompts.

- **CAP-9** (FR-9)
  - **intent:** Rates refresh from the provider chain on app open when the cache is stale per the daily publication cadence.
  - **success:** Fetch order Frankfurter → currency-api (jsDelivr) → currency-api (Cloudflare Pages); failures silent, cache serves; no request when the cache holds the latest published Rate date; at most one successful fetch per day; a weekend open holding Friday's rates is current, not an error.

- **CAP-10** (FR-10)
  - **intent:** With no connectivity the app functions fully on the last cached rates.
  - **success:** Airplane-mode launch always yields conversions and the cached Rate date — never a blocking spinner, error screen, or empty state.

- **CAP-11** (FR-11)
  - **intent:** The header always shows the Rate date of the rates in use.
  - **success:** Two-line block (day + abbreviated month over year) showing the latest snapshot's date; no "live" wording anywhere in the app; header tagline reads "DAILY MID-MARKET RATES".

- **CAP-12** (FR-12)
  - **intent:** Each Favourites row shows the signed percentage change of its Rate vs the previous Rate date.
  - **success:** Derived only from the two cached same-provider snapshots; hidden — never computed across gaps — when the previous snapshot is absent; never shown on the Base row; readable by its +/− sign, not color alone.

- **CAP-13** (FR-13)
  - **intent:** The user can rearrange the Favourites list into any order.
  - **success:** Long-press-and-drag reorders; order persists across sessions; TalkBack "move up"/"move down" custom actions provide a non-drag path.

## Constraints

- Client-only: no backend service, no API keys anywhere — rules out keyed rate providers and any server component.
- Privacy: no accounts, analytics, tracking, or third-party SDKs that phone home; the only network traffic is the two rate providers. The no-tracking statement lives in the Play listing; there is no in-app statement surface.
- Release gates (ARCHITECTURE-SPINE.md AD-10, all blocking): cold start p90 < 500 ms on Pixel 7a measured via `reportFullyDrawn`; install size ≤ 15 MB on device; pin/seed script run; fonts cleared for embedding — Breamcatcher Application License purchased from MyFonts (its free license is the Typodermic Desktop EULA, which excludes app embedding); Park Lane NF is already cleared under the 1001Fonts FFC license (mobile-app embedding permitted; the app must not redistribute the typeface — license evidence archived in-repo).
- Stack is pinned by ARCHITECTURE-SPINE.md: native Kotlin + Jetpack Compose; third-party dependencies limited to AndroidX/Jetpack, OkHttp, kotlinx.serialization — adding anything else is a spine change, not a story-level call.
- Two surfaces total; no navigation library; no Material components on the visible surface — DESIGN.md is the only source of visual truth, EXPERIENCE.md the behavioral contract.
- Money path: BigDecimal only, no doubles; converted amounts round to ISO-4217 decimal digits, displayed rates to 4 significant digits.
- Rates are honest-daily: Frankfurter is the authoritative primary and is never reordered behind the fallback; the two-snapshot cache replaces atomically and never mixes providers.
- The Accessibility Floor (EXPERIENCE.md) binds all UI work: touch targets ≥ 48 dp, TalkBack labels on every control, WCAG AA contrast, Change indicators readable by sign, layouts survive 200% font scale.
- Android-only (minSdk 26 / targetSdk 36), English-only, dark-only v1; Google Play distribution.

## Non-goals

- No wallet, money transfers, accounts, news, or promotions — ever; the moment these appear, the thesis is dead.
- No intraday or "live" rates, and no "live" wording — daily mid-market is the honest ceiling of the data.
- No engagement mechanics: no notifications, streaks, or reasons to stay past the answer.
- No iOS release in v1; no bottom navigation in v1.
- Parked, not promised (re-enter only through the restraint filter): rate alerts, home-screen widget, custom margin toggle, historical charts, pull-to-refresh, localization beyond English.

## Success signal

currency fully replaces XE for Max — two weeks of daily use with zero fallback opens — while cold start p90 stays under 500 ms on the reference device and an airplane-mode launch always yields a date-stamped answer. Counter-metric: time-in-app; the target session is ~5 seconds, and anything that grows session length is regression, not engagement. Soft signal: Play reviews trend on "fast, simple, honest".