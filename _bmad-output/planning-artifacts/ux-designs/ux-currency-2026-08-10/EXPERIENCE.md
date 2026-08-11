---
title: currency — Experience
status: final
created: 2026-08-10
updated: 2026-08-11
sources:
  - _bmad-output/planning-artifacts/prds/prd-currency-2026-08-10/prd.md
---

# currency — Experience Spine

> Behavioral contract for **currency** v1. Paired with `DESIGN.md` (visual contract — cross-referenced by token, never restated). Requirements source: `_bmad-output/planning-artifacts/prds/prd-currency-2026-08-10/prd.md` (FR-1…FR-13, UJ-1…UJ-4). Glossary terms are used verbatim from the PRD.

## Foundation

Android phone, portrait, one-handed. Android-only v1, English-only, dark only — no light mode, no theme setting. The UI is a custom skeuomorphic system (brass-and-leather pocket instrument); `DESIGN.md` is the identity reference and the only source of visual truth. No Material Design components in the visible surface; the Android system status bar and system back gesture are the only platform chrome inherited (the Add Currency search's OS keyboard and the hardware-keyboard focus highlight are the two declared exceptions — see Component Patterns and Accessibility Floor).

Two surfaces total. No bottom nav, no drawer, no settings screen, no onboarding. The product is the main screen; everything else is one sheet away.

The number pad is **in-app** (a custom keypad component, not the OS keyboard) so FR-1's open-ready-to-type holds: there is never an IME wait on the main screen.

## Information Architecture

| Surface | Reached from | Purpose |
|---|---|---|
| Main screen | App open (cold or warm) | Header plate (rate-date block), Converter pair, Favourites list, keypad. The whole product. |
| Add Currency screen | Dashed **+ ADD CURRENCY** control after the last Favourite | Search the full currency list; star / unstar. |

- The Add Currency screen presents as a **slide-up sheet over the main screen** (full-height leather surface over a scrim), not a pushed screen. Its glossary name stays "Add Currency screen"; "sheet" is its presentation.
- Nothing ever stacks on top of the Add Currency screen. System back and the `‹` coin both dismiss it. System back on the main screen exits the app.
- The keypad lives on the main screen as a bottom sheet that is **up at every launch** (FR-1). DONE lowers it to reveal the full Favourites list; tapping either amount well raises it again — instantly, since it is in-app. Its up/down state does not persist: every launch opens keypad-up. `[ASSUMPTION: DONE-collapse behavior; resolves PRD open question 4 — with the keypad up, the Favourites list scrolls in the space between the Converter pair and the keypad, and + ADD CURRENCY is the last scrollable list item]`
- No scrim behind the keypad — the Favourites list must stay fully readable while typing (UJ-1/UJ-2 are "type and read the rows"). The scrim token belongs to the Add Currency screen only. `[ASSUMPTION — the design source scrims the keypad; dropped because it would dim the very rows the user is reading]`

→ Composition reference: `imports/main-screen.png` (header, Converter pair, list top), `imports/add-currency-screen.png` (search + results list), `imports/main-screen-bottom.png` (list bottom — its bottom nav and LIVE badge were **removed** in v1; do not reintroduce them from the image). Corrected mocks supersede these where they disagree: `mockups/main-screen-updated.html`, `mockups/add-currency-sheet-updated.html`. Spine wins on conflict.

> **Resolved (PRD §5, updated):** the no-tracking statement lives in the Play listing only — there is no in-app privacy/about surface in v1. No spine impact.

## Voice and Tone

Microcopy discipline: **honesty, not hype**. The app never claims more freshness than it has — the Rate date is the claim. No exclamation marks, no celebration, no coaching, no toasts. Numbers do the talking.

All instrument labels are ALL-CAPS (authored uppercase per `DESIGN.md` typography convention).

| Do | Don't |
|---|---|
| "DAILY MID-MARKET RATES" (header tagline) | "LIVE RATES", "REAL-TIME", any "live" wording anywhere |
| Rate-date block: "24 JUN" / "2026" — the date is the freshness statement | "Updated just now", relative timestamps, sync spinners |
| "TAP TO CONVERT" (section-header hint, permanently visible) | Dismissable coach marks, tooltips, tutorials |
| "YOU SEND" / "THEY GET" (well labels) | "From" / "To", "Amount" |
| "TYPE CODE OR NAME…" (search placeholder) | "Search currencies here!" |
| "+ ADD CURRENCY" | "Add more!", FAB with no label |
| "NO MATCHES FOUND" (search empty state, dashed-control styling) | "Oops! Nothing found 😕", suggestions |
| Silence on non-events (unstar-Base no-op, fallback provider engaged) | Toasts, snackbars, error banners for states the user can't act on |

## Component Patterns

Behavioral only. Visual specs live in `DESIGN.md` → Components.

| Component | Behavioral rules |
|---|---|
| Converter pair | (= DESIGN.md's `converter-panel` + two `amount-well`s + `swap-button`.) YOU SEND holds the Base currency and the typed amount; THEY GET holds the Quote currency. Every keystroke recomputes both wells and every Favourites row within one frame (FR-2). Amounts are symbol-prefixed (ISO code when no common symbol); device-locale formatting; per-currency decimals (0 for JPY-style). THEY GET's top line shows the pair unit rate ("1 EUR = 0.85 GBP"), updating on Swap and rebase. Values swap **in place** — the wells never resize or shift on update. A max-length amount auto-shrinks to fit its well — never ellipsized — down to a 12sp floor, then wraps; row converted values shrink the same way, taking width from the `min-width:0` middle column, whose name line may ellipsize `[ASSUMPTION: shrink-then-wrap]`. |
| Swap button | One tap exchanges Base and Quote (FR-3); amount preserved, reinterpreted in the new Base. Haptic on tap. Well contents cross-swap in place; no layout movement. The Favourites list floor (see Star button) guarantees a Quote always exists; with exactly the Base + one Favourite, Swap exchanges those two. |
| Favourites row (FR-5) | Tap anywhere on the row (except the star) rebases: that currency becomes the Base (FR-4). Haptic on tap. Amount preserved and reinterpreted. Previous Base remains a Favourite — rows never vanish or reorder on rebase; each row's Rate, Change indicator, and converted amount update in place. The Quote's row carries the copper highlight ({components.favourite-row.selected-ring}); the highlight follows Swap and rebase, cross-fading between rows rather than teleporting `[ASSUMPTION: cross-fade]`. If the tapped row was the Quote, the previous Base becomes the Quote so the pair never reads X → X `[ASSUMPTION]`. The Base currency's own row shows no Change indicator (FR-12). |
| Star button | On a Favourites row: unstars — the row animates closed and the list settles upward (FR-7). Haptic on tap. If the unstarred row was the Quote, the Quote — and its copper highlight — passes to the first remaining non-Base Favourite in list order, and THEY GET re-rates in place `[ASSUMPTION: first-in-list-order succession]`. The Favourites list floor is **two** (the Base + one Favourite): an unstar that would leave only the Base is a silent no-op, identical to the Base's own star `[ASSUMPTION: floor rule — keeps the Quote, THEY GET, and Swap always defined]`. Tapping the active Base currency's star is a silent no-op: no haptic, no toast, no visual response `[ASSUMPTION: no haptic on no-op — haptics confirm effects, not touches]`. |
| Keypad | 3×4 grid: digits, one locale-appropriate decimal separator key, `⌫`. Press = {components.keypad-key.press-travel} depression. **No haptics on any keypad key** — typing is silent (hard rule). Input caps at 12 significant digits; further digits are ignored with no error state. Long-press `⌫` clears the amount `[ASSUMPTION]`. The keypad readout well mirrors the YOU SEND amount live. DONE lowers the keypad (haptic on DONE). |
| Dashed + ADD CURRENCY control | Last item of the Favourites list. Tap (haptic) opens the Add Currency screen. |
| Add Currency screen | Slides up over a scrim (motion below). Search field focuses on entry; **search uses the OS keyboard** `[ASSUMPTION — flagged: the in-app keypad is numeric-only; text entry falls to the IME]`. List shows all supported currencies, popularity-ordered, each row with its Rate against the current Base. Already-starred currencies appear in place with a filled star and can be unstarred here (resolves the PRD FR-6 open presentation: one list, star state inline — no separate section). Tapping **+** stars the currency (haptic): it appends to the end of the Favourites list, the row's + swaps to a filled star in place, and the user **stays on the screen** for batch adding (FR-6). `‹` coin or system back returns to the main screen. |
| Search field | Case-insensitive live filter on code or name, per keystroke, results reflow with a settle animation — no flash-replace. No haptics while typing (hard rule). Clearing the query restores the full list. |
| Reorder | Long-press a Favourites row to pick it up (haptic on pickup); drag to any position; drop (haptic on drop). Other rows animate out of the way during the drag — no gap-snapping jumps. Order persists across sessions (FR-13). Drag is the only swipe-class gesture on rows. |

## State Patterns

| State | Surface | Treatment |
|---|---|---|
| First launch | Main screen | Base currency inferred from device locale (USD fallback); EUR, USD, GBP pre-starred, deduplicated against the Base (FR-8). Bundled seed rates serve immediately, rate-date block stamped with the seed snapshot's date (FR-10). No onboarding, no permission prompts, keypad up. |
| Empty amount | Main screen | Neutral: YOU SEND well empty (placeholder cursor only), THEY GET empty, Favourites rows show Rate and Change indicator but **no converted amount** — never a cascade of 0.00 (FR-2). |
| Base row | Favourites list | No Change indicator, rate line only (FR-12). |
| Previous Rate date missing from cache | Favourites list | Change indicators hidden entirely — hidden beats wrong (FR-12). Row layout does not shift when indicators are absent. |
| Search: no matches | Add Currency screen | "NO MATCHES FOUND" in the dashed-control recipe. No suggestions. |
| Unstar attempt on active Base | Favourites row | Silent no-op (FR-7). |
| Unstar the Quote's row | Favourites list | Row closes; the Quote and its copper highlight pass to the first remaining non-Base Favourite (list order); THEY GET re-rates in place (see Component Patterns → Star button). |
| Unstar that would leave only the Base | Favourites row | Silent no-op — the list floor is the Base + one Favourite (see Component Patterns → Star button). |

## Data Freshness & Offline

The network is a background concern, never a foreground gate. **There are no spinners, progress bars, or loading states anywhere in the app** — cache renders instantly, always.

| Situation | Behavior |
|---|---|
| App open, cache possibly stale | One background fetch of current + previous Rate dates from the Rate provider (FR-9). Staleness respects the publish cadence (~16:00 CET, business days): a weekend open holding Friday's Rates is *current* — no fetch, no indication. At most one successful fetch per day; fetch-on-open only, no background sync, no pull-to-refresh. |
| Fetch lands mid-session | Values update **in place**: Rates, Change indicators, converted amounts, and the rate-date block swap content with no row reflow, no highlight flash, no announcement. The changed date on the rate-date block is the only tell. |
| Primary provider fails | Fallback provider retried automatically. Identical UX — the user can never tell which provider served (FR-9). |
| Both providers fail | Nothing: cached Rates keep serving, the rate-date block keeps showing their (older) date. No banner, no toast — the date is the staleness indicator `[ASSUMPTION: total-failure treatment unspecified in PRD; silence + honest date fits the no-error-surface posture]`. |
| Offline (airplane mode) | Fully functional on cached Rates, rate-date block stamped with their date (FR-10, UJ-3). Never a blocking spinner, error screen, or empty state. |
| First-ever launch, no network | Bundled seed rates, stamped with their date (FR-10). |

## Interaction Primitives

### Haptics

**The rule: haptics confirm discrete control actions; typing is always silent.**

| Fires (one light tick) | Never fires |
|---|---|
| Swap button tap | Keypad digit / decimal / `⌫` presses |
| Favourites row tap (rebase) | Search text entry (OS keyboard haptics suppressed where the platform allows `[ASSUMPTION]`) |
| Star tap (star and unstar — only when it has an effect) | Unstar no-ops (Base row; list-floor guard) |
| **+** tap on the Add Currency screen | Scrolling, sheet settle, rate updates |
| + ADD CURRENCY control, DONE, `‹` back | |
| Reorder pickup and drop (pickup slightly stronger) | |

Primitive mapping: taps = Android `CLOCK_TICK`-class light tick; reorder pickup = `LONG_PRESS`-class `[ASSUMPTION: exact HapticFeedbackConstants pinned in architecture]`.

### Motion

Signature easing everywhere: `cubic-bezier(.3,.9,.35,1)` (fast-out, gentle settle).

- Keypad sheet raise/lower: `transform .3s cubic-bezier(.3,.9,.35,1)`.
- Add Currency screen entrance/exit: slide-up `.3s cubic-bezier(.3,.9,.35,1)` over a scrim fading `.25s ease`. The search field makes its own `.32s` entrance within the sheet `[ASSUMPTION: reconciles the design source's search slide-in with the sheet decision]`.
- Press travel: pressable elements depress {components.keypad-key.press-travel} while held (keys, DONE, swap, +, star).
- **Fluidity is a contract, not a preference:** 60fps floor on all animation and scroll; no layout jumps ever — rate updates swap values in place, list mutations (unstar, add, reorder, indicator hide) animate their neighbors to their new positions; nothing pops, teleports, or reflows without motion.
- Reduce-motion (system animator scale off / remove animations): sheets, list changes, highlight cross-fades, and search-results reflow snap instantly; press travel and haptics unaffected.

### Gesture map

- **Tap** — every action (rebase, swap, star, +, keys, controls).
- **Long-press + drag** — Favourites reorder only.
- **System back** — dismisses the Add Currency screen; exits the app from the main screen.
- **Scroll** — Favourites list, Add Currency results.
- **Banned:** pull-to-refresh, swipe-to-delete or any row swipe actions, double-tap gestures, toasts/snackbars, spinners, splash screens, celebratory animation.

## Accessibility Floor

Behavioral. Visual contrast lives in `DESIGN.md` → Colors → Contrast (computed AA ratios per pair; WCAG AA per PRD NFRs).

- TalkBack: every control labeled with role and state. The Favourites row announces code, name, rate, signed change, converted amount, and the rebase action; the star announces "starred" / "not starred"; the Swap button announces the resulting pair `[ASSUMPTION: exact utterances pinned in architecture]`.
- **Conversion announcement:** a single polite live region announces the full conversion — YOU SEND amount then THEY GET result ("250 euros. 212 pounds 50.") — after a typing pause of ~800 ms `[ASSUMPTION: debounce value]`. **No other element is live:** Favourites rows, the wells, and background rate updates stay silent to TalkBack.
- Amount wells are buttons, not text fields: YOU SEND announces "You send: 250 euros. Button. Double-tap to edit amount." (THEY GET mirrors it); activation raises the keypad. Never exposed as editable text — there is no IME to summon.
- Rebase completes with an announcement: "Base currency: Japanese yen. Quote: euro." (mirrors the swap utterance).
- The Base row's star — and, at the list floor, the last remaining Favourite's star — is exposed to accessibility services as disabled ("Base currency — cannot unstar" / "Last Favourite — cannot unstar"), so the visually silent no-op is self-explaining instead of a dead tap.
- Keypad structure: each key is an **individual focusable node** with role Button and a text label ("five", "decimal point", "delete") — explorable by touch, scannable by Switch Access, nameable by Voice Access; the keypad is never a single canvas node. Keys announce their digit on focus and input on activation. A keystroke dropped at the 12-digit cap announces "Maximum length" once (TalkBack only — the visual and haptic silence stays). `⌫` carries a custom accessibility action "Clear amount" (long-press clear has no TalkBack path). Voice Access via key labels ("tap five") is the accepted v1 floor for voice/braille amount entry; a system-IME option for amounts is logged as a deferred accessibility item.
- Touch targets ≥ 48dp everywhere. Visually smaller controls expand invisibly: star 28px, + 30px, `‹` back coin 36px, the Add-screen in-slot star 28px, and keypad keys (~45px tall — the 9px grid gap completes the 48dp). On a Favourites row the split is fixed: the trailing 48dp column belongs to the star, rebase claims the remainder, and the star's expanded target never extends leftward past the row-value column (a mis-tap unstar is recoverable in two taps via Add Currency). The rate-date block is a **non-interactive readout** — not a touch target, not a control; TalkBack reads it as text in traversal order.
- Font scale: every type role respects Android system font scale to 200% (non-linear on Android 14+); DESIGN.md's px values are sp for type, dp for chrome. Wells, rows, and the keypad readout grow vertically; amounts are never truncated (shrink-then-wrap rule — see Component Patterns → Converter pair).
- Change indicators are readable by their explicit `+`/`−` sign — never by color alone (PRD NFR; {colors.delta-positive}/{colors.delta-negative} are redundant encoding).
- Focus traversal follows reading order: header → Converter pair → Favourites list → + ADD CURRENCY → keypad. Focus after morphing actions is pinned: unstar → the next row (previous if it was last); DONE → the YOU SEND well; Add-screen **+** → focus stays on the swapped-in star and announces "Added. Starred." Hardware-keyboard / d-pad focus-visible uses the platform focus highlight — the one exception to the no-Material-chrome rule `[ASSUMPTION]`.
- Reorder has a non-drag path: TalkBack custom actions "move up" / "move down" on each Favourites row `[ASSUMPTION]`, each announcing its result ("Moved up. Position 2 of 6."; at the edges, "Already at top." / "Already at bottom.").
- The Add Currency screen traps focus while open; dismissal returns focus to the + ADD CURRENCY control. Its scrim is not interactive and invisible to accessibility services — dismissal is the `‹` coin or system back only.

## Key Flows

### UJ-1 — Café conversion

> **UJ-1.** Max, in a café abroad, opens the app — keypad already up — types 250, reads the GBP amount off the Converter pair, pockets the phone. Five seconds, zero taps before typing.

1. Max taps the launcher icon.
2. Main screen renders in < 500 ms: prior Base (EUR), Quote (GBP), Favourites, and amount restored; keypad up; no splash, no dialog, no network wait (FR-1).
3. He types 2 · 5 · 0 — keys depress 1.5px, silently (no haptics). Each keystroke updates the Converter pair and every Favourites row within one frame (FR-2).
4. **Climax:** the THEY GET well glows with the GBP amount — the answer, phosphor-lit, before the barista finishes the pour. He pockets the phone.

Failure: offline in the café → identical experience on cached Rates; the rate-date block quietly shows their date.

### UJ-2 — Price-tag rebase

> **UJ-2.** A traveler eyeing a ¥5,000 price tag taps the JPY Favourite row; JPY becomes the Base, they type 5000, and every Favourite shows its equivalent.

1. The traveler spots JPY in the Favourites list (keypad up; list scrolls above it).
2. They tap the JPY row — one light haptic tick. JPY becomes the Base currency: the YOU SEND well swaps to ¥, every row re-rates against JPY in place, no row moves or vanishes (FR-4).
3. They type 5 · 0 · 0 · 0 — silent keys, zero-decimal JPY formatting.
4. **Climax:** the entire Favourites list is now a price tag translator — every Favourite shows what ¥5,000 costs in that currency, live, in one glance.

Failure: they tapped the wrong row → tap the right one; rebase is idempotent and free, no confirmation ever.

### UJ-3 — Airplane-mode answer

> **UJ-3.** An expat on a flight, offline, opens the app and gets yesterday's cached rates clearly stamped with their date — an answer, not a spinner.

1. The expat opens the app mid-flight, airplane mode on.
2. Main screen renders instantly from cache — keypad up, conversions live (FR-10). No spinner, no error, no empty state.
3. The rate-date block in the header reads yesterday's date ("24 JUN" / year) — the app's only and sufficient freshness statement (FR-11).
4. They type an amount; every row converts on cached Rates.
5. **Climax:** a stamped, honest answer at 11,000 meters — the app never even mentions being offline, because it doesn't need the network to do its job.

Failure: first-ever launch with no network → bundled seed rates serve immediately, stamped with their date (see Data Freshness & Offline).

### UJ-4 — First launch in Poland

> **UJ-4.** A new user in Poland installs the app; first launch already shows PLN with a few majors pre-starred. They search "forint" on the Add Currency screen, tap **+**, and HUF joins their Favourites.

1. First open: PLN is the Base currency (device locale), EUR / USD / GBP pre-starred (FR-8), bundled seed rates stamped with their date (FR-10). Keypad up, ready to type — no onboarding.
2. They scroll the Favourites list and tap the dashed **+ ADD CURRENCY** control (haptic).
3. The Add Currency screen slides up (.3s) over the fading scrim; the search field enters (.32s) and focuses; the OS keyboard rises.
4. They type "forint" — silently filtering per keystroke — and the HUF row surfaces with its Rate against PLN.
5. They tap **+** (haptic): the + swaps to a filled star in place; they stay on the screen, free to add more (FR-6).
6. They dismiss with system back.
7. **Climax:** HUF sits at the end of the Favourites list, coin icon struck, already converting — starred once, kept forever, never picked again.

Failure: search typo → "NO MATCHES FOUND" in the dashed-control style; clearing the field restores the full list.
