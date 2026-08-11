# Design ↔ PRD Reconciliation — prd-currency-2026-08-10

Input: 3 design screenshots (1 = main screen, 2 = Add Currency, 3 = main-screen bottom) vs `prd.md`.
Excluded per instructions (known intentional divergences): bottom nav RATES/ALERTS/WALLET, LIVE badge → rate-date block (FR-11), wallet/alerts scope.

Severity: **CONTRADICTION** = PRD says something the design disagrees with. **GAP** = visible element/affordance/state with no PRD coverage. **INFO** = minor, arguably covered by the §5 "design is the spec" blanket clause, listed for completeness.

---

## F-1 · CONTRADICTION — Header tagline "LIVE MID-MARKET RATES"
- **Design (screen 1):** header shows title "EXCHANGE" with subtitle "LIVE MID-MARKET RATES", plus the LIVE badge.
- **PRD:** FR-11 states "No 'LIVE' indicator anywhere", but Open Question 1 lists only two design updates: remove bottom nav and replace the LIVE *badge*. The tagline is a separate element that also says "LIVE" — the PRD neither requires changing it nor specifies its replacement text (e.g. "DAILY MID-MARKET RATES"). The header title "EXCHANGE" is likewise never mentioned in any FR.
- **Impact:** As written, executing only the two listed design updates still ships a "LIVE" claim, violating FR-11 and Non-Goal "No intraday/'live' rates … the UI never pretends otherwise."

## F-2 · GAP — Unit rate displayed inside the converter pair
- **Design (screen 1):** the "THEY GET" card shows the pair unit rate top-right: `1 EUR = 0.85 GBP` (with the quote code "GBP" bottom-right of the amount).
- **PRD:** unit rates are specified only for Favourites rows (FR-5) and Add Currency rows (FR-6). No FR covers the unit-rate line in the converter pair, its placement, or its update-on-swap/rebase behavior.

## F-3 · GAP — Currency symbols prefixing amounts
- **Design (screen 1):** amount fields render the currency *symbol* before the value: `€ 250` (You Send), `£ 213.51` (They Get). Favourites/Add rows use coin-icon + code instead.
- **PRD:** FR-1/FR-2 and the formatting assumption cover locale number formatting and decimals only; nowhere does the PRD state that converter amounts carry the currency symbol (nor what to show for the ~200-currency long tail with no common symbol — related to Open Question 2 but distinct: that question is about coin *icons*, not text symbols).

## F-4 · GAP — Active/selected row state in Favourites
- **Design (screen 1):** the GBP row is outlined with a gold border — the current Quote currency is visually highlighted in the Favourites list.
- **PRD:** FR-5 enumerates row contents (code, name, icon, Rate, Change chip, converted amount) but defines no selected/active state for the Quote (or Base) row, and FR-3/FR-4 don't say the highlight moves on swap/rebase.

## F-5 · CONTRADICTION — Change chip on the Base row
- **Design (screen 1):** the EUR row (EUR is the current Base) shows `+0.42%` alongside `1 EUR = 1.00 EUR`.
- **PRD:** FR-12 defines the chip as change of the row's Rate (expressed against the Base, per Glossary) vs the previous Rate date. The Base's rate against itself is always 1.00, so under FR-12 the Base row's chip is always 0.00% — the design's +0.42% is impossible under the PRD's definition. Either the design intends a different reference (e.g. change vs USD/global index) or the PRD must state the Base row hides its chip / shows 0.00%.

## F-6 · GAP — "TAP TO CONVERT" hint text
- **Design (screen 1):** the FAVOURITES section header carries a right-aligned hint "TAP TO CONVERT" (dashed rule between them).
- **PRD:** not mentioned. It is the discoverability affordance for FR-4 (tap-to-rebase), so it is behavior-adjacent, not pure decoration; PRD also doesn't say whether it is permanent or disappears after first use.

## F-7 · GAP — Back control on Add Currency screen
- **Design (screen 2):** header has a circular back (`<`) control left of the "ADD CURRENCY" title.
- **PRD:** FR-6 specifies search and `+` starring but no way to leave the screen (back affordance / system-back behavior / whether tapping `+` stays or returns). With "two screens total, no other navigation" (§4.2), return navigation is load-bearing and unspecified.

## F-8 · GAP — Add Currency list ordering and treatment of already-starred currencies
- **Design (screen 2):** visible order is USD, CAD, CNY, SEK, NOK, DKK, PLN, MXN, BRL, ZAR… — not alphabetical (looks popularity-ordered), and none of the current favourites (EUR, GBP, JPY, CHF, INR, AUD) appear at the top of the list, implying starred currencies are excluded (or demoted).
- **PRD:** FR-6 says "list of all supported currencies" — silent on default ordering and on whether/how already-starred currencies appear (hidden? shown with a checked state?). FR-7's "remains available on the Add Currency screen" implies unstarred ones reappear, but the starred-state presentation is undefined.

## F-9 · CONTRADICTION (low) — Keypad visible at launch
- **Design (screens 1, 3):** the main screen is shown with the full Favourites list and bottom area visible; no keypad is present in any screen.
- **PRD:** FR-1 requires launch "with the amount field focused and keypad visible". Likely the mock simply omits the keypad, but the design never shows the keypad-up state or how the list/`+ ADD CURRENCY` control behaves when the keypad occupies the lower half. UX phase needs the keypad-up layout.

## F-10 · INFO — % change color styling
- **Design (screen 1):** change values are sign-prefixed and color-differentiated (positive values green-tinted, negative red/orange-tinted).
- **PRD:** FR-12 specifies the sign only. Color is arguably covered by §5 "design is the spec", but color-plus-sign is also an accessibility point (PRD §5 covers contrast only, not color-independence) — worth one line in UX/a11y specs.

## F-11 · INFO — "Change chip" naming vs rendering
- **Design (screen 1):** the change value renders as plain inline text on the row's second line (`+0.42% 1 EUR = 1.00 EUR`), not a chip/badge component.
- **PRD:** Glossary/FR-12 call it a "Change chip". Terminology-only mismatch; may mislead UX/dev into building a pill component.

## F-12 · INFO — Search field placeholder
- **Design (screen 2):** placeholder "TYPE CODE OR NAME…" matches FR-6's code-or-name search semantics. Consistent; noted only because exact microcopy lives nowhere in the PRD (fine under §5 blanket clause).

---

## Reconciled / verified consistent
- Dashed `+ ADD CURRENCY` control after last row (screen 3) — covered in §4.2.
- Swap control between You Send / They Get — FR-3.
- Row anatomy (icon, code, name, rate, change, amount, star) — FR-5; `+` buttons and per-row rate on Add Currency — FR-6.
- JPY shown with 0 decimals (`42,598`), others with 2 — matches §4.1 assumption.
- Star on every Favourites row — FR-7.
- Status bar (9:41 / LTE / battery) — OS chrome, not app scope.
