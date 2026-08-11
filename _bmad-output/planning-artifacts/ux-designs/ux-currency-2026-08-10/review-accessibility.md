# Accessibility Review — currency UX spine pair

**Scope:** `DESIGN.md` + `EXPERIENCE.md` (this directory) against PRD §5 accessibility NFRs (48dp targets, TalkBack labels on all controls, WCAG AA text contrast, sign-not-color change indicators).
**Reviewer stance:** adversarial Android accessibility specialist; severity = user impact for disabled users on a shipped public Play app.
**Date:** 2026-08-11

All ratios below are computed WCAG relative-luminance contrast ratios. Alpha tiers were composited onto their actual backgrounds first, then measured. AA thresholds: 4.5:1 for text below 18pt regular (every text role in this app), 3:1 for non-text UI state indicators (WCAG 1.4.11).

**Verdict:** the Accessibility Floor section in EXPERIENCE.md is unusually good for a spine pair — debounced live region, reorder custom actions, focus trap, focus order, per-row utterance content are all specced. But the pair still ships two Critical gaps (no font-scaling story at all; the conversion *result* is never announced to TalkBack), five computed AA contrast failures, and a handful of unresolved target/focus mechanics.

**Counts:** 2 Critical · 8 High · 10 Medium · 6 Low.

---

## 1. Contrast math

Computed pairs (composited hex shown for alpha tiers):

| Pair | Ratio | AA (4.5 text / 3 non-text) |
|---|---|---|
| phosphor `#cfe3a6` on well `#18211a` | **11.95** | Pass |
| phosphor-alt `#d6e8b2` on well | **12.62** | Pass |
| phosphor label `.62` on well (→ `#889a73`) | **5.44** | Pass |
| phosphor rate-line `.58` on well (→ `#81926e`) | **4.93** | Pass (thin margin) |
| phosphor placeholder `.4` on well (→ `#606f54`) | **3.07** | **FAIL** |
| cream-primary `#ecdfc2` on leather `#1b2620` | **11.82** | Pass |
| cream-primary on row `#222a25` | **11.15** | Pass |
| cream-primary on key-mid `#2b332c` | **9.86** | Pass |
| cream-value `#f0e5cb` on row | **11.76** | Pass |
| cream `.6` (currency-name) on row (→ `#9b9783`) | **5.01** | Pass |
| cream `.55` (rate line, sub-code) on row (→ `#918e7b`) | **4.46** | **FAIL** |
| cream `.28` (unstarred star) on star recess (→ `#5a5d50`) | **2.19** | **FAIL** (non-text, needs 3:1) |
| section-label `rgba(238,228,200,.62)` on leather (→ `#9e9c88`) | **5.63** | Pass |
| "TAP TO CONVERT" `.52` on leather (→ `#898977`) | **4.39** | **FAIL** |
| dashed-add fg `.55` on leather (→ `#8f8e7c`) | **4.71** | Pass (thin margin) |
| rate-date `rgba(238,230,204,.72)` on recess (→ `#b3b09c`) | **7.11** | Pass |
| ink `#171003` on brass `#93803f` | **4.86** | Pass |
| tagline `rgba(23,16,3,.85)` on brass (→ `#2a210c`) | **4.09** | **FAIL** |
| delta-positive `#a8cf9c` on row | **8.46** | Pass |
| delta-negative `#dba08c` on row | **6.61** | Pass |
| brass-active `#d09a55` (starred) on star recess | **5.94** | Pass |
| brass-active on row | **5.92** | Pass |
| selected-copper ring `.85` on leather (→ `#ac723a`) | **3.88** | Pass (non-text) |
| key face key-mid vs sheet `#242c26` | **1.10** | See finding 1.7 |

### Findings

**1.1 — HIGH — Search placeholder fails AA at 3.07:1.**
Location: `DESIGN.md` frontmatter `components.search-field.placeholder` = `rgba(205,228,170,.4)` on `{colors.well}`; also §Colors "placeholder `.4`".
"TYPE CODE OR NAME…" is the search field's only visible label (no separate label element is specced), so it is functional text, not decoration. 3.07 < 4.5.
**Fix:** raise placeholder alpha to `.58` (computes 4.93:1) — matches the existing in-well rate-line tier, so no new token needed.

**1.2 — HIGH — The `.55` cream tier fails AA at 4.46:1.**
Location: `DESIGN.md` §Colors "secondary tiers at `rgba(236,223,194,.6/.55)`"; used by §Components → Favourites row (rate line `{typography.numeric-meta}` 10.5px, sub-code 9.5px) and Add-currency sheet rows (rate line vs Base).
These carry the actual exchange rate — load-bearing financial data at 9.5–10.5px — at a computed 4.46:1. A hair under threshold, but a fail is a fail, and it fails on the smallest, densest numerals in the app.
**Fix:** collapse the `.55` tier into the `.6` tier (5.01:1) or `.62` (5.22:1). One alpha value change; visual hierarchy survives.

**1.3 — HIGH — Unstarred star at 2.19:1 fails non-text contrast — star state becomes invisible to low-vision users.**
Location: `DESIGN.md` `components.star-button.unstarred` = `rgba(236,223,194,.28)` on the star recess gradient (`#161d18→#212a23→#28322a`).
The star glyph is the sole visual carrier of starred/not-starred state (WCAG 1.4.11 requires 3:1 for state indicators). At 2.19:1 a low-vision user cannot tell an unstarred star from an empty recess — on the Add Currency screen that means "is this already a favourite?" is unanswerable visually.
**Fix:** raise unstarred alpha to `.5` (3.91:1); optionally use an outline-star glyph vs filled-star so shape is redundant with color/opacity.

**1.4 — HIGH — "TAP TO CONVERT" hint fails at 4.39:1.**
Location: `DESIGN.md` §Components → Section header: hint 10px .12em at `.52` (`rgba(238,228,200,.52)`) on leather.
This hint is the PRD's chosen discoverability mechanism for tap-to-rebase (FR-5, "permanently visible") — it is functional instruction text, not decoration.
**Fix:** raise to the section-label tier `.62` (5.63:1).

**1.5 — MEDIUM — Header tagline fails at 4.09:1.**
Location: `DESIGN.md` §Components → Header plate: tagline at `rgba(23,16,3,.85)` on `{colors.brass-plate}`.
"DAILY MID-MARKET RATES" is the app's freshness honesty claim at 10px. Composited it reads 4.09:1.
**Fix:** set the tagline in full-opacity `{colors.ink-on-brass}` `#171003` (4.86:1) and carry the tier distinction via the existing size difference (17px vs 10px) instead of alpha.

**1.6 — MEDIUM — Passing ratios with no safety margin, and ink-on-brass is capped at 4.86.**
Location: `DESIGN.md` `colors.ink-on-brass` on `colors.brass-plate` (4.86:1); in-well rate line `.58` (4.93:1); dashed-add fg `.55` (4.71:1).
These pass today, but every one sits within 0.5 of the threshold. Any future brass lightening, alpha nudge, or the embossing `text-shadow: 0 1px 0 rgba(255,240,190,.22–.28)` halo (which effectively lightens perceived background behind thin strokes at 10–12px) can push them under. DONE, the sheet title, and the brand plate all ride the 4.86 pair.
**Fix:** add a one-line contract to DESIGN.md §Colors: "text tiers must compute ≥ 4.5:1 composited; brass may not lighten past `#93803f` while ink-on-brass is the foreground." Cheap insurance against drift.

**1.7 — LOW — Keypad key faces are 1.10:1 against the sheet.**
Location: `DESIGN.md` `colors.key-mid` `#2b332c` vs `colors.sheet` `#242c26`.
Key boundaries are carried almost entirely by bevel shadows. Acceptable under 1.4.11 because the 9.86:1 glyphs identify each key, but under strong glare or grayscale/high-contrast the grid dissolves into one dark slab.
**Fix:** none required; note for the build that the key drop shadow (`0 3px 4px rgba(0,0,0,.55)`) is load-bearing for key separation and must not be removed under reduce-motion or performance flags.

---

## 2. Display-face risk (Breamcatcher / Park Lane NF)

**2.1 — CRITICAL — The entire type spec is in fixed px with no font-scaling contract.**
Location: `DESIGN.md` frontmatter `typography.*` (all `fontSize` in px, 9.5–31px); `EXPERIENCE.md` §Accessibility Floor (no mention of font scale).
Neither spine says a word about Android system font scaling. A public Play app whose text is implemented from a px spec will ship non-scaling text — 9.5px rate-dates and 10.5px rate lines that a low-vision user cannot enlarge, in the one app category (currency conversion) where misreading a digit costs money. Android 14+ supports 200% non-linear scaling; PRD §5 demands "text contrast meeting WCAG AA" but WCAG 1.4.4 (resize text, AA) is equally binding and currently unaddressed.
**Fix:** add to EXPERIENCE.md Accessibility Floor: "All type roles map px→sp 1:1 and respect system font scale to 200% (non-linear on Android 14+). Wells, rows, and the keypad readout grow vertically; amounts ellipsize never — they wrap or shrink-to-fit with a 12sp floor." DESIGN.md gets one line noting px values are sp at scale 1.0.

**2.2 — HIGH — Breamcatcher (condensed display face) carries rate lines at 10–10.5px with no minimum size or fallback.**
Location: `DESIGN.md` §Typography ("every numeral"); `typography.numeric-meta` 10.5px; THEY GET rate line 10px; row sub-values.
A condensed single-cut display face at 10px closes counters and apertures: 3/8, 6/8, 0/9 confusion is exactly the failure mode that hurts dyscalculia and low-vision users, and these strings ("1 EUR = 0.85 GBP") are the data the app exists to deliver. DESIGN.md already flags proportional-digit jitter but treats small-size legibility as unexamined. The 31px amount display is fine; the 10px tier is not.
**Fix:** spec (a) a 12sp floor for any Breamcatcher numeral, raising `numeric-meta` and the well rate line from 10/10.5 to 12; (b) tabular figures required if the font carries them; (c) a mandatory specimen gate before build: render `0123456789.,` at 12sp on `#222a25` and verify 0/8/9/6/3 are distinguishable at arm's length — if not, numerals below 14sp fall back to a legible numeric face (system sans-mono is acceptable inside wells since phosphor readouts already read "instrument").

**2.3 — MEDIUM — Park Lane NF: art-deco all-caps at 9.5–12px with .14–.2em tracking.**
Location: `DESIGN.md` `typography.rate-date` (9.5px, .14em), `section-label`/`well-label`/`tagline` (10px, .16–.2em), `button` (12px, .2em); §Typography "[ASSUMPTION] may need looser sizes or tighter tracking".
Deco faces have idiosyncratic letterforms (high waists, geometric eccentricity); all-caps + wide tracking + tiny size compounds into slow, error-prone reading for dyslexic and low-vision users. Currency *names* ("SWISS FRANC", 11px, all-caps) are the worst case — they are identification content, not ornament.
**Fix:** floor Park Lane roles at 10sp (kills the 9.5px rate-date/sub-code sizes); during the already-planned specimen review, explicitly verify I/1, O/0, E/F distinguishability; consider sentence-case for currency-name (the "authored uppercase" convention is a design choice DESIGN.md itself marks provisional).

**2.4 — LOW — Single-cut fonts force hierarchy onto opacity, which is the root cause of findings 1.1–1.5.**
Location: `DESIGN.md` §Typography ("hierarchy moves entirely to size, tracking, and opacity").
Every alpha tier is a contrast reduction. The failures above are the mechanical consequence.
**Fix:** when tuning tiers per findings 1.1–1.5, prefer size/tracking differentiation over pushing alpha lower; document `.55` as the floor alpha for cream on greens (it computes ≥4.5 only at `.6`, so effectively `.6` is the floor — see 1.2).

---

## 3. TalkBack coverage

What the spines already get right (credit where due): per-row utterance content pinned (code, name, rate, signed change, amount, rebase action); star state; swap announces resulting pair; keypad keys announce on focus and activation; **debounced** live region explicitly chosen to prevent per-keystroke announcement storms; reorder has a custom-action alternative; focus order and the Add Currency focus trap + focus return are specced. This is more than most shipped apps do.

**3.1 — CRITICAL — The conversion result is never announced.**
Location: `EXPERIENCE.md` §Accessibility Floor: "the YOU SEND amount is a live region announcing the value after a typing pause."
The live region echoes the user's *input*, not the *answer*. UJ-1's climax is reading THEY GET; a blind user types 250, hears "two hundred fifty", and then — silence. The core function of the product (FR-2's recompute) is inaccessible end-to-end. The Favourites rows also update per keystroke with no announced path to the result other than manually re-focusing a row after every edit.
**Fix:** make the debounced utterance the full conversion: "250 euros. 212 pounds 50." (YOU SEND + THEY GET in one announcement, one live region, still debounced — no storm). Rows stay non-live (see 3.2).

**3.2 — MEDIUM — Favourites rows and wells must be explicitly declared non-live.**
Location: `EXPERIENCE.md` §Component Patterns (Converter pair: "every keystroke recomputes… every Favourites list row"); §Data Freshness ("no announcement" is specced only for the mid-session fetch).
The spine forbids announcements for background fetches but is silent about per-keystroke row updates. An implementer who marks rows or THEY GET as `accessibilityLiveRegion` produces a 10-utterance storm per digit. The debounce assumption covers only YOU SEND.
**Fix:** one sentence in Accessibility Floor: "No element other than the single debounced conversion announcement (3.1) is a live region; row and well updates are silent to TalkBack."

**3.3 — HIGH — The Base-star silent no-op is a black hole for TalkBack users.**
Location: `EXPERIENCE.md` §Component Patterns (Star button: "silent no-op: no haptic, no toast, no visual response"); §State Patterns; §Haptics ("Never fires: unstar no-op").
A sighted user can infer the no-op; a blind user double-taps a control announced as "starred, button" and *nothing* happens — indistinguishable from a broken app or a missed tap, and they will retry indefinitely. Silence-as-design cannot extend to assistive tech.
**Fix:** expose the Base row's star as disabled (`isEnabled=false` or `stateDescription` "Base currency — cannot unstar"); TalkBack then announces "disabled" on focus and the activation attempt is self-explaining. Visual silence is preserved.

**3.4 — MEDIUM — Focus destinations after destructive/morphing actions are unspecced.**
Location: `EXPERIENCE.md` §Component Patterns (Star: "row animates closed"; Add Currency: "+ swaps to a filled star in place"); §Accessibility Floor covers only the sheet-dismiss return.
Unstar removes the focused subtree — TalkBack focus falls to an unpredictable node. Same for DONE (keypad lowers under focus) and the +→star in-place swap (focused node is replaced).
**Fix:** pin: unstar → focus moves to the next row (previous if last); DONE → focus moves to the YOU SEND well; + → focus stays on the swapped-in star and announces "Added. Starred."

**3.5 — MEDIUM — Long-press ⌫ clear has no TalkBack path.**
Location: `EXPERIENCE.md` §Component Patterns (Keypad: "Long-press `⌫` clears the amount [ASSUMPTION]").
TalkBack intercepts long-press semantics; a blind user has no route to "clear" except tapping ⌫ twelve times.
**Fix:** add a custom accessibility action "Clear amount" on the ⌫ key (and/or on the YOU SEND well).

**3.6 — MEDIUM — Rebase has no completion announcement.**
Location: `EXPERIENCE.md` §Component Patterns (Favourites row) and §Accessibility Floor (row announces "the rebase action" as an affordance, but no result utterance is specced).
The copper highlight cross-fade is the only rebase confirmation, and it is purely visual. After double-tapping "Japanese yen… double-tap to set as base", the user hears nothing.
**Fix:** announce on completion: "Base currency: Japanese yen. Quote: euro." (mirrors the swap-button utterance already specced).

**3.7 — MEDIUM — Reorder custom actions lack position feedback.**
Location: `EXPERIENCE.md` §Accessibility Floor ("move up" / "move down" custom actions).
The actions are specced; their announcements are not. Without "Moved to position 2 of 6", the user cannot know where the row landed or when they hit the top/bottom.
**Fix:** spec the utterance "Moved up. Position 2 of 6." and a boundary utterance "Already at top."

**3.8 — LOW — Scrim interactivity is undefined.**
Location: `EXPERIENCE.md` §Information Architecture ("System back and the `‹` coin both dismiss it") vs `DESIGN.md` add-currency-sheet scrim.
If the scrim is tappable-to-dismiss (conventional for sheets), it must not be a focusable unlabeled node; if it is not tappable, say so.
**Fix:** one line: "The scrim is not interactive and is invisible to accessibility services; dismissal is `‹`, system back only." (Matches the existing spec's spirit — fewest paths.)

---

## 4. Touch targets

The Accessibility Floor's expanded-target clause is the right technique, but its enumeration is incomplete and one geometry conflict is unresolved.

**4.1 — HIGH — Keypad keys compute to ~45px tall — under the 48dp floor, and absent from the expansion list.**
Location: `DESIGN.md` `components.keypad-key` (`padding: 12px 0`) + `typography.keypad-key` (21px, line-height 1) → 45px; `EXPERIENCE.md` §Accessibility Floor lists only "star 28px, + 30px, rate-date block" for expansion.
The keypad is the single most-hammered control surface in the app (UJ-1: "types 250"), and PRD §5 is a hard "≥ 48 dp". 45px with a 9px grid gap is a real miss for tremor and motor-impaired users, not a rounding error.
**Fix:** either bump key padding to `14px 0` (→ 49px) or add keys to the expanded-target list (visual 45px, touch 48dp+ via the 9px gap). One line in either file.

**4.2 — MEDIUM — The 36px `‹` back coin is missing from the expansion list.**
Location: `DESIGN.md` §Components → Add-currency sheet ("36px coin back button"); `EXPERIENCE.md` §Accessibility Floor expansion list.
36px < 48dp and it is the sheet's only on-screen exit. System back is an alternative path, which is why this is Medium not High — but the PRD floor is unconditional.
**Fix:** add the back coin (and the Add-screen's in-slot 28px star, per DESIGN.md's starred-state spec) to the expanded-target enumeration.

**4.3 — MEDIUM — Expanded 48dp star target vs row-tap rebase: overlapping gestures on the same pixels, resolution unspecced.**
Location: `EXPERIENCE.md` §Component Patterns ("Tap anywhere on the row (except the star) rebases") + Accessibility Floor (star expands to 48dp invisibly); `DESIGN.md` favourite-row (pad `12px 14px`, star 28px).
A 48dp invisible star target inside a ~70px-tall row consumes a 48×48 block of what visually reads as "row = rebase" surface. Users aiming at the row's right edge will silently unstar instead of rebase — a destructive mis-tap (row disappears).
**Fix:** spec the split: the trailing 48dp column of the row belongs to the star; rebase claims the remainder; the star's expanded target may not extend leftward past the row-value column. (Also note unstar is recoverable in two taps via Add Currency — worth a line so the severity of mis-taps is understood.)

**4.4 — LOW — px/dp units are conflated across the pair.**
Location: `DESIGN.md` throughout (CSS-derived px); `EXPERIENCE.md` §Accessibility Floor ("≥ 48dp").
On Android these are different units; the spec never states the mapping.
**Fix:** one line in DESIGN.md: "All px values are dp on Android (and sp for type at scale 1.0)." Complements finding 2.1.

---

## 5. Motion & haptics

**5.1 — PASS — Reduce-motion is genuinely specced.**
`EXPERIENCE.md` §Motion: "Reduce-motion (system animator scale off / remove animations): sheets and list changes snap instantly; press travel and haptics unaffected." This is better than most specs; keeping press travel (a 1.5px state cue, not an animation) and haptics is the correct call.

**5.2 — LOW — The copper-highlight cross-fade and search-results settle are not explicitly under the reduce-motion clause.**
Location: `EXPERIENCE.md` §Component Patterns (highlight "cross-fading between rows"; search "settle animation") vs §Motion ("sheets and list changes snap").
Arguably covered by "list changes", but the cross-fade is a state-indicator animation, not a list change; an implementer could leave it animating.
**Fix:** amend the reduce-motion line to "…sheets, list changes, highlight cross-fades, and search reflow snap instantly."

**5.3 — PASS with note — No haptic is ever the sole feedback channel.**
Audit of the §Haptics table: every firing haptic is paired with a visual state change (swap = wells cross-swap; rebase = highlight moves; star = row closes/star fills; DONE = keypad lowers; reorder = row lifts/settles). The one all-channels-silent case is the Base-star no-op, which is finding 3.3 (an announcement/state problem, not a haptics problem). Also note haptics are hardware-dependent and user-disableable — correctly never load-bearing here.

---

## 6. Custom keypad specifics

**6.1 — HIGH — The keypad must be built as per-key accessibility nodes; the spine implies but never requires it.**
Location: `EXPERIENCE.md` §Accessibility Floor ("keys announce their digit on focus and input on activation") — behavioral outcome specced, structural requirement absent; `DESIGN.md` renders keys as a visual recipe.
A skeuomorphic surface built as one custom-drawn view (the CSS-recipe framing invites this) exposes a single opaque node — TalkBack explore-by-touch finds nothing, Switch Access has nothing to scan, Voice Access has nothing to name. This silently voids every keypad a11y promise in the spec.
**Fix:** add a structural line to Accessibility Floor: "Each keypad key is an individual focusable node with role Button and a text label ('five', 'decimal point', 'delete') — explorable by touch, scannable by Switch Access, nameable by Voice Access. The keypad is never a single canvas node."

**6.2 — MEDIUM — The 12-digit cap is silent to everyone, including TalkBack.**
Location: `EXPERIENCE.md` §Component Patterns (Keypad: "further digits are ignored with no error state").
Sighted users see the readout stop changing; a blind user hears the debounced announcement repeat the same value and cannot tell whether the app is broken, the key missed, or a limit hit.
**Fix:** when a keystroke is dropped at the cap, announce "Maximum length" once (TalkBack only — the visual/haptic silence stays).

**6.3 — MEDIUM — No dictation/voice input path for amounts; Add-screen search correctly keeps the OS keyboard.**
Location: `EXPERIENCE.md` §Foundation (in-app numeric keypad, no IME on main screen); §Component Patterns (search uses OS keyboard — good: dictation, braille keyboards, and third-party IMEs all work there).
Replacing the IME removes voice typing, braille-keyboard entry, and any user-chosen accessible keyboard for the amount. Mitigable, not fixable: with 6.1's labels, Voice Access "tap five" works, which is the realistic floor for a v1.
**Fix:** accept for v1 but record it: add a line to Accessibility Floor noting the amount path is Voice-Access-compatible via key labels, and log "system IME option for amount entry" as a deferred accessibility item so it isn't forgotten if a user requests it via Play reviews.

**6.4 — LOW — Amount-well semantics: don't expose a fake text field.**
Location: `EXPERIENCE.md` §Information Architecture ("tapping either amount well raises it again") + §Accessibility Floor (wells unlabeled as controls beyond the generic clause).
If the wells are announced as editable text fields, TalkBack users expect an IME that never comes. They are buttons that raise the keypad and display a value.
**Fix:** spec the wells' role and utterance: YOU SEND = "You send: 250 euros. Button. Double-tap to edit amount." THEY GET = same shape, "You receive"; both raise the keypad on activation.

---

## Summary table

| # | Severity | Area | One-liner |
|---|---|---|---|
| 2.1 | Critical | Type | px-only spec, no font-scaling contract — text can't be enlarged |
| 3.1 | Critical | TalkBack | Conversion result (THEY GET) never announced — core function inaccessible |
| 1.1 | High | Contrast | Search placeholder 3.07:1 |
| 1.2 | High | Contrast | `.55` cream tier (rate lines, sub-codes) 4.46:1 |
| 1.3 | High | Contrast | Unstarred star 2.19:1 vs 3:1 non-text — star state invisible |
| 1.4 | High | Contrast | "TAP TO CONVERT" hint 4.39:1 |
| 2.2 | High | Type | Breamcatcher rate lines at 10px, no floor/fallback |
| 3.3 | High | TalkBack | Base-star silent no-op reads as broken app; expose disabled state |
| 4.1 | High | Targets | Keypad keys ~45px < 48dp floor |
| 6.1 | High | Keypad | Per-key accessibility nodes not structurally required |
| 1.5, 1.6, 2.3, 3.2, 3.4–3.7, 4.2, 4.3, 6.2, 6.3 | Medium | — | See findings |
| 1.7, 2.4, 3.8, 4.4, 5.2, 6.4 | Low | — | See findings |

Nearly every fix is a one-line spec amendment or a single alpha-value change; nothing here threatens the design language — the brass/phosphor palette has enormous contrast headroom (11.95:1 on the hero pair) and the failures are all in the opacity tiers, which are tunable without visual damage.
