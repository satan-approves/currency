---
title: currency — PRD
status: final
created: 2026-08-10
updated: 2026-08-11
---

# PRD: currency

## 0. Document Purpose

Requirements contract for **currency** v1, consumed by the UX, architecture, and epics/stories phases. Builds on the finalized product brief and its addendum (`_bmad-output/planning-artifacts/briefs/brief-currency-2026-08-10/` — rate-API research, competitor evidence, stack feasibility facts) and three design screens (main converter, Add Currency, main-screen bottom). It does not repeat the brief; it turns it into numbered, testable requirements. Assumptions are tagged inline and indexed in §9.

## 1. Vision

A converter, not a platform. The user stars the currencies they care about, types an amount in one, and instantly sees it in all the others — on an app that cold-starts in under half a second, works in airplane mode, and never tries to sell anything. v1 ships on Google Play, Android-only. The full case for why (XE's decline, the homeless minimalist-converter audience) lives in the brief; this document defines what gets built.

## 2. Target User

### 2.1 Jobs To Be Done

- Answer "how much is X in Y" in under five seconds, anywhere, including offline.
- Keep a personal set of currencies visible at once — no re-picking pairs every session.
- Trust the number: know what rate it is and how fresh it is.
- (Builder's job) Replace XE on Max's own home screen.

### 2.2 Key User Journeys

- **UJ-1.** Max, in a café abroad, opens the app — keypad already up — types 250, reads the GBP amount off the Converter pair, pockets the phone. Five seconds, zero taps before typing.
- **UJ-2.** A traveler eyeing a ¥5,000 price tag taps the JPY Favourite row; JPY becomes the Base, they type 5000, and every Favourite shows its equivalent.
- **UJ-3.** An expat on a flight, offline, opens the app and gets yesterday's cached rates clearly stamped with their date — an answer, not a spinner.
- **UJ-4.** A new user in Poland installs the app; first launch already shows PLN with a few majors pre-starred. They search "forint" on the Add Currency screen, tap **+**, and HUF joins their Favourites.

## 3. Glossary

- **Base currency** — the currency the amount is typed in ("You send"). Exactly one at a time.
- **Quote currency** — the second half of the Converter pair ("They get").
- **Converter pair** — the top-of-screen Base → Quote display with one-tap swap.
- **Favourite** — a currency the user has starred; appears as a row in the Favourites list.
- **Favourites list** — all Favourites, each row showing the currency, its Rate, its Change indicator, and the converted amount of the current input.
- **Rate** — daily mid-market exchange rate from the Rate provider, expressed against the Base currency.
- **Rate date** — the date the current Rates were published, as returned by the Rate provider; always visible in the header.
- **Change indicator** — per-row percentage change of a Favourite's Rate vs the previous Rate date, rendered as inline signed text.
- **Rate provider** — the primary free, keyless rate source; a fallback provider is used automatically when the primary fails (providers per brief addendum: Frankfurter primary, currency-api fallback).
- **Add Currency screen** — the second (and only other) screen: searchable full currency list with **+** to star.

## 4. Features

### 4.1 Instant Converter

**Description:** The whole point of the app. It launches directly into a ready state: amount field focused, keypad up, last session's Base currency, Quote currency, amount, and Favourites restored. Realizes UJ-1, UJ-2. Every keystroke recomputes the Converter pair and every Favourites row live. The Quote card also shows the pair unit rate (e.g., "1 EUR = 0.85 GBP"), and converter amounts are prefixed with the currency's symbol — both update on Swap and rebase `[ASSUMPTION: currencies without a common symbol show their ISO code instead]`. Amounts format per device locale conventions `[ASSUMPTION: device-locale number formatting; standard per-currency decimal places — 2 for most, 0 for JPY-style currencies]`.

#### FR-1: Open ready to type
App launch lands on the main screen with the amount field focused and keypad visible; prior Base, Quote, amount, and Favourites restored. Realizes UJ-1.
**Consequences (testable):**
- Cold start from launcher icon to accepting keystrokes < 500 ms on a mid-range device (see §5 NFRs).
- No splash screen, onboarding, dialog, or network wait blocks input — including offline and first-ever launch.

#### FR-2: Live recompute
Typing, editing, or clearing the amount updates the Converter pair and all Favourites rows on every keystroke.
**Consequences (testable):**
- No visible lag while typing (update within one frame of input).
- Input accepts digits and at most one locale-appropriate decimal separator `[ASSUMPTION: length capped at 12 significant digits]`.
- Clearing the amount shows a neutral empty state (no zeros cascade) `[ASSUMPTION: empty input shows per-row rates only, not 0.00 amounts]`.

#### FR-3: Swap
One tap on the swap control exchanges Base and Quote currencies; the typed amount is preserved and reinterpreted in the new Base.

#### FR-4: Tap-to-rebase
Tapping any Favourites row makes that currency the Base. Realizes UJ-2.
**Consequences (testable):**
- The previous Base remains a Favourite (rows never vanish on rebase).
- Amount is preserved and reinterpreted in the new Base `[ASSUMPTION]`.

### 4.2 Favourites & Add Currency

**Description:** The user curates their own list: which currencies, and in what order. New Favourites append at the end; the user can reorder them manually (FR-13); the star on each row unstars it; the dashed **+ ADD CURRENCY** control after the last row opens the Add Currency screen. Realizes UJ-4. There is no other navigation in v1 — two screens total, no bottom nav bar (returns only if/when Alerts ships).

#### FR-5: Favourites list
Each Favourite renders as a row with currency code, name, coin icon, Rate against the current Base, Change indicator, and the converted amount of the current input. `[ASSUMPTION: currencies without a bespoke coin glyph get a generic coin icon]` The current Quote's row is visually highlighted (gold outline per design), and the highlight follows Swap (FR-3) and rebase (FR-4). The section header carries the "TAP TO CONVERT" hint for rebase discoverability `[ASSUMPTION: permanently visible, not a dismissable coach mark]`.

#### FR-6: Add Currency screen
Searchable list of all supported currencies (case-insensitive match on code or name); each row shows its Rate against the current Base; tapping **+** stars it, it appears in the Favourites list, and the user stays on the Add Currency screen for batch adding `[ASSUMPTION]`. Already-starred currencies appear with their starred state and can be unstarred here too (per brief: star/unstar from the full list) `[ASSUMPTION: the design shows only unstarred rows — starred-row presentation resolved in UX phase]`. The back control (and system back) returns to the main screen. Realizes UJ-4.
**Out of Scope:** multi-select, categories, crypto-only filters, custom list ordering `[ASSUMPTION: default ordering is popularity-based as designed; exact order is a UX-phase detail]`.

#### FR-7: Unstar
Tapping a Favourite's star removes it from the Favourites list (it remains available on the Add Currency screen). The Base currency cannot be unstarred while active — tapping its star is a no-op `[ASSUMPTION: silent no-op, no toast or dialog]`.

#### FR-8: First-launch defaults
On first launch the Base currency is inferred from device locale, with a small set of majors pre-starred (EUR, USD, GBP — deduplicated against the inferred Base) `[ASSUMPTION: exact locale→currency mapping and fallback (USD) decided in architecture]`.

#### FR-13: Manual reorder
The user can rearrange the Favourites list into any order; the order persists across sessions. `[ASSUMPTION: long-press-and-drag as the reorder gesture]`

### 4.3 Rates Pipeline

**Description:** Rates are fetched from the Rate provider, cached locally, and served from cache at all times — the network is a background concern, never a foreground gate. Realizes UJ-3. The header shows the Rate date in place of any "live" claim; rates are honest-daily, and the UI says so.

#### FR-9: Daily fetch with fallback
The app refreshes Rates (current and previous Rate dates) from the Rate provider on open when the cache may be outdated; on primary failure it automatically retries against the fallback provider. The provider publishes once per business day (~16:00 CET, no weekends) — the staleness check respects that cadence, so a weekend open holding Friday's Rates is *current*, not an error. `[ASSUMPTION: fetch-on-open only — no background sync, no pull-to-refresh in v1; exact staleness heuristic decided in architecture]`
**Consequences (testable):**
- Primary unreachable → fallback used → same UX, no user-visible error.
- Cache already holds the latest published Rate date → no network request made.
- Repeated opens within the same day trigger at most one successful fetch.

#### FR-10: Offline from cache
With no connectivity, the app functions fully on the last cached Rates. Realizes UJ-3.
**Consequences (testable):**
- Airplane-mode launch shows conversions and the cached Rate date — never a blocking spinner, error screen, or empty state (after first successful fetch has ever occurred).
- First-ever launch with no network: app opens usable with bundled seed rates stamped with their date `[ASSUMPTION: ship a seed rate snapshot in the APK]`.

#### FR-11: Rate date display
The header always shows the Rate date of the Rates in use as a two-line block where the "LIVE" badge sat: top line day + abbreviated month (e.g., "24 JUN"), bottom line the year, its font sized so it visually matches the width of the top line. No "live" wording anywhere in the app — including the header tagline, which becomes "DAILY MID-MARKET RATES" `[ASSUMPTION: replacement wording]`; the "EXCHANGE" title stays.

#### FR-12: Change indicators
Each Favourites row shows the percentage change of its Rate vs the previous Rate date, signed (+/−), rendered as inline text per the design (not a pill component). Derived from the two most recent cached snapshots; if the previous day is unavailable, the indicator is hidden rather than wrong. The current Base's own row shows no Change indicator — its Rate against itself is constant, so the design's chip on the Base row comes off `[NOTE FOR PM: design update — the mock shows +0.42% on the Base row, impossible under this definition]`.

## 5. Cross-Cutting NFRs

- **Cold start:** < 500 ms from launcher tap to ready-to-type keypad on a mid-range Android device `[ASSUMPTION: reference device = a roughly three-year-old mid-range phone (Pixel a-series class); pinned exactly in architecture]`. First-class constraint on the stack decision (architecture phase; feasibility facts in brief addendum).
- **Footprint:** "light" — install size a fraction of platform apps' `[ASSUMPTION: ≤ 15 MB installed]`.
- **Privacy:** no accounts, no analytics, no tracking, no third-party SDKs that phone home; the only network traffic is to the two Rate providers. Stated in the Play listing; no in-app statement surface in v1 (decided in UX phase — v1 keeps its two surfaces clean).
- **Client-only:** no backend service and no API keys anywhere in the system — a structural constraint on provider choice and architecture, not an implementation detail.
- **Accessibility basics:** touch targets ≥ 48 dp, TalkBack labels on all controls, text contrast meeting WCAG AA against the dark theme; Change indicators readable by sign, never by color alone.
- **Aesthetic:** the near-final design is the spec — dark, tactile, brass-and-leather instrument feel; three reference screens on file. UX phase formalizes; this PRD does not restate visuals.

## 6. Non-Goals (Explicit)

- No wallet, money transfers, accounts, news, or promotions — ever (brief: "the moment these appear, the thesis is dead").
- No intraday/"live" rates — daily mid-market is the honest ceiling of free data, and the UI never pretends otherwise.
- No engagement mechanics: no notifications in v1, no streaks, no reasons to stay in the app past the answer.
- No iOS release in v1 (App Store deferred until the app earns the fee).
- No bottom navigation in v1.

## 7. MVP Scope

### 7.1 In Scope
FR-1 … FR-13 as specified; two screens; Google Play release.

### 7.2 Out of Scope for MVP
Parked items re-enter only through the brief's restraint filter — deferral is not a promise.
- **Rate alerts** — first candidate for v1.1; reintroduces the nav question when it lands. `[NOTE FOR PM: Max explicitly wants this eventually]`
- **Home-screen widget** (pinned pair) — v1.1 candidate.
- **Custom margin toggle** (mid-market +X% to reflect real card cost) — confirmed good idea, parked.
- **App Store / iOS distribution** — revisit if the app proves itself.
- Historical charts, pull-to-refresh, localization beyond English `[ASSUMPTION: English-only v1 UI]`.

## 8. Success Metrics

Hobby-scale, and mostly unmeasurable by design (no analytics) — success is judged from the builder's seat and Play feedback:

- **SM-1:** currency fully replaces XE for Max — two weeks of daily use with zero fallback opens. Validates FR-1…FR-13 collectively.
- **SM-2:** Cold start p90 < 500 ms on the reference device (§5), measured locally. Validates FR-1.
- **SM-3:** Airplane-mode launch always yields a stamped answer. Validates FR-10, FR-11.
- **SM-4 (soft):** Play-listing reviews trend positive on the words that matter — fast, simple, honest; no numeric target, it's a sentiment check, not a KPI.
- **SM-C1 (counter-metric):** time-in-app. The target session is ~5 seconds; anything that grows session length is regression, not engagement. Guards SM-1 against feature creep.

## 9. Open Questions & Assumptions Index

**Open questions:**
1. Design export still pending (blocked on stack choice) — and the design needs four updates before export: remove the bottom nav row (RATES/ALERTS/WALLET); replace the LIVE badge with the two-line Rate-date block per FR-11; change the header tagline to remove "LIVE" wording; remove the Change indicator from the Base row (FR-12). → UX phase.
2. Coin-icon strategy for the ~200-currency long tail (bespoke glyphs exist only for majors). → UX phase.
3. Supported-currency list = primary provider's set; confirm overlap with the fallback provider so fallback never shrinks the list. → architecture phase.
4. The design never shows the keypad-up state — how the Favourites list and "+ ADD CURRENCY" behave with the keyboard occupying the lower half needs a layout answer. → UX phase.

**Assumptions (inline `[ASSUMPTION]` tags, surfaced):**
- §4.1 Device-locale number formatting; standard per-currency decimals (JPY-style = 0).
- §4.1 Converter amounts prefixed with currency symbol; ISO code when no common symbol exists.
- §4.1/FR-2 Empty input shows rates only, no 0.00 cascade; input capped at 12 significant digits.
- §4.1/FR-4 Amount preserved on rebase.
- §4.2/FR-5 Generic coin icon for currencies without bespoke glyphs; "TAP TO CONVERT" hint permanently visible.
- §4.2/FR-6 Tapping + stays on the Add Currency screen (batch adding); starred-row presentation resolved in UX; popularity-based default ordering.
- §4.2/FR-7 Active Base cannot be unstarred; tapping its star is a silent no-op.
- §4.2/FR-8 Locale→currency mapping details deferred to architecture; USD fallback.
- §4.2/FR-13 Long-press-and-drag as the reorder gesture.
- §4.3/FR-9 Fetch-on-open only; no background sync or pull-to-refresh; staleness heuristic decided in architecture.
- §4.3/FR-10 Seed rate snapshot bundled in the APK for first-launch-offline.
- §4.3/FR-11 Header tagline replacement wording ("DAILY MID-MARKET RATES").
- §5 Install size ≤ 15 MB; cold-start reference device = three-year-old mid-range (Pixel a-series class).
- §7.2 English-only v1 UI.
