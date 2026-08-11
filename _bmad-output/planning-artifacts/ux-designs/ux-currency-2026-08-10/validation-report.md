# UX Design Validation Report — currency

- **DESIGN.md:** `_bmad-output/planning-artifacts/ux-designs/ux-currency-2026-08-10/DESIGN.md`
- **EXPERIENCE.md:** `_bmad-output/planning-artifacts/ux-designs/ux-currency-2026-08-10/EXPERIENCE.md`
- **Run at:** 2026-08-11

## Overall verdict

A near-clean contract: mechanics are genuinely strong — 129 token references (55 unique) in DESIGN.md and 4 in EXPERIENCE.md all resolve, all 27 color tokens carry hex, all four UJs are inherited verbatim, all 13 FRs are behaviorally covered, and the reconcile pass (F1–F12) was demonstrably applied. Two high-severity gaps block a clean source-extract: DESIGN.md contains **zero contrast content** while EXPERIENCE.md and the PRD NFR contractually delegate WCAG AA to it (and several committed combinations measurably fail), and the **Quote lifecycle on unstar** is undefined (unstarring the current Quote's row is permitted but leaves the Converter pair with no specified Quote). Fix those two and the medium provenance/state items, and this pair is a solid downstream contract.

A fix pass has **already been applied** to both spines after these reviews ran. All Critical and High findings are resolved: the failing contrast values were fixed and re-computed passing, an sp/dp type-scaling contract was added, TalkBack conversion announcements were specced, and the Quote-lifecycle rule was defined. The findings below document what the reviews found — read each as resolved unless marked skipped. Two items were deliberately skipped: sentence-case currency names (design decision) and the Component Patterns "Use" column (optional).

## Category verdicts

1. Flow coverage — **strong**
2. Token completeness — **adequate**
3. Component coverage — **adequate**
4. State coverage — **adequate**
5. Visual reference coverage — **thin**
6. Bloat & overspecification — **adequate**
7. Inheritance discipline — **strong**
8. Shape fit — **strong**

Accessibility reviewer verdict (adversarial Android accessibility specialist): the Accessibility Floor section in EXPERIENCE.md is unusually good for a spine pair — debounced live region, reorder custom actions, focus trap, focus order, per-row utterance content are all specced. But the pair still ships two Critical gaps (no font-scaling story at all; the conversion *result* is never announced to TalkBack), five computed AA contrast failures, and a handful of unresolved target/focus mechanics. Nearly every fix is a one-line spec amendment or a single alpha-value change; the brass/phosphor palette has enormous contrast headroom (11.95:1 on the hero pair) and the failures are all in the opacity tiers.

## Findings by severity

### Critical (2)

- **[Accessibility] — 2.1 The entire type spec is in fixed px with no font-scaling contract** (DESIGN.md frontmatter `typography.*`; EXPERIENCE.md Accessibility Floor)
  Neither spine says a word about Android system font scaling. A px-implemented spec ships non-scaling text — 9.5px rate-dates a low-vision user cannot enlarge, in the one app category where misreading a digit costs money. WCAG 1.4.4 (resize text, AA) is binding and unaddressed.
  *Fix:* All type roles map px→sp 1:1 and respect system font scale to 200% (non-linear on Android 14+); wells, rows, and the keypad readout grow vertically; amounts never ellipsize — wrap or shrink-to-fit with a 12sp floor. DESIGN.md notes px values are sp at scale 1.0.

- **[Accessibility] — 3.1 The conversion result is never announced** (EXPERIENCE.md Accessibility Floor)
  The live region echoes the user's *input*, not the *answer*. A blind user types 250, hears "two hundred fifty", then — silence. The core function of the product is inaccessible end-to-end.
  *Fix:* Make the debounced utterance the full conversion: "250 euros. 212 pounds 50." (YOU SEND + THEY GET in one announcement, one live region, still debounced). Rows stay non-live.

### High (10)

- **[Token completeness] — No contrast targets anywhere in DESIGN.md; measured values fail AA at committed opacities** (DESIGN.md Colors :250-262; EXPERIENCE.md:130)
  "Contrast" appears zero times in DESIGN.md while EXPERIENCE.md:130 delegates WCAG AA to it. Failures: tagline .85 on brass 4.09:1; "TAP TO CONVERT" .52 = 4.39:1; row rate line .55 = 4.46:1; unstarred star .28 = 2.19:1 (non-text, needs 3:1); search placeholder .4 = 3.07:1.
  *Fix:* Add a contrast paragraph/per-token annotations to DESIGN.md.Colors stating AA targets per tier per surface; raise the failing low-alpha tiers or explicitly downgrade with size justification; state or fix the star's non-text exception.

- **[State coverage] — Quote lifecycle on unstar is undefined** (FR-7 / EXPERIENCE.md:62)
  Unstarring the current Quote's row is allowed but what becomes the Quote, where the copper highlight goes, and what THEY GET shows are unspecified; ditto the Base-only minimum list and Swap with no other Favourite.
  *Fix:* One State Patterns row + one Star button clause committing a successor rule; any committed rule beats silence.

- **[Accessibility] — 1.1 Search placeholder fails AA at 3.07:1** (DESIGN.md `components.search-field.placeholder`)
  "TYPE CODE OR NAME…" is the search field's only visible label — functional text, not decoration.
  *Fix:* Raise placeholder alpha to .58 (4.93:1), matching the in-well rate-line tier.

- **[Accessibility] — 1.2 The .55 cream tier fails AA at 4.46:1** (DESIGN.md §Colors; Favourites row rate line/sub-code; sheet rows)
  Load-bearing financial data at 9.5–10.5px on the smallest, densest numerals in the app.
  *Fix:* Collapse the .55 tier into .6 (5.01:1) or .62 (5.22:1). One alpha change; hierarchy survives.

- **[Accessibility] — 1.3 Unstarred star at 2.19:1 fails non-text contrast** (DESIGN.md `components.star-button.unstarred`)
  The star glyph is the sole visual carrier of starred state (WCAG 1.4.11, 3:1); at 2.19:1 "is this already a favourite?" is unanswerable visually.
  *Fix:* Raise unstarred alpha to .5 (3.91:1); optionally outline vs filled glyph for shape redundancy.

- **[Accessibility] — 1.4 "TAP TO CONVERT" hint fails at 4.39:1** (DESIGN.md §Components → Section header)
  The PRD's chosen discoverability mechanism for tap-to-rebase — functional instruction text.
  *Fix:* Raise to the section-label tier .62 (5.63:1).

- **[Accessibility] — 2.2 Breamcatcher carries rate lines at 10–10.5px with no minimum size or fallback** (DESIGN.md §Typography; `typography.numeric-meta`)
  A condensed display face at 10px closes counters: 3/8, 6/8, 0/9 confusion on the data the app exists to deliver.
  *Fix:* 12sp floor for Breamcatcher numerals; tabular figures if available; mandatory specimen gate before build with fallback to a legible numeric face below 14sp if it fails.

- **[Accessibility] — 3.3 The Base-star silent no-op is a black hole for TalkBack users** (EXPERIENCE.md §Component Patterns, §Haptics)
  A blind user double-taps a control announced as "starred, button" and nothing happens — indistinguishable from a broken app. Silence-as-design cannot extend to assistive tech.
  *Fix:* Expose the Base row's star as disabled (stateDescription "Base currency — cannot unstar"); visual silence preserved.

- **[Accessibility] — 4.1 Keypad keys compute to ~45px tall — under the 48dp floor, absent from the expansion list** (DESIGN.md `components.keypad-key`; EXPERIENCE.md Accessibility Floor)
  The most-hammered control surface in the app vs PRD §5's hard "≥ 48 dp"; a real miss for tremor and motor-impaired users.
  *Fix:* Bump key padding to 14px 0 (→ 49px) or add keys to the expanded-target list (touch 48dp+ via the 9px gap).

- **[Accessibility] — 6.1 The keypad must be built as per-key accessibility nodes; the spine implies but never requires it** (EXPERIENCE.md Accessibility Floor; DESIGN.md keypad recipe)
  A single custom-drawn view exposes one opaque node — TalkBack, Switch Access, and Voice Access all get nothing, silently voiding every keypad a11y promise.
  *Fix:* Structural requirement: each key is an individual focusable node with role Button and a text label; the keypad is never a single canvas node.

### Medium (15)

- **[Component coverage] — Reorder has behavior but no visual spec for the picked-up row** (EXPERIENCE.md:67; DESIGN.md Components)
  The dragged state is the one moment the "raised vs recessed" physics system must answer and doesn't.
  *Fix:* Add a dragged-row state to `favourite-row` (converter-panel-class ambient shadow + slight scale).

- **[Component coverage] — Rate-date block listed as a 48dp touch target but no tap behavior defined** (EXPERIENCE.md:133)
  A dev cannot tell if it's a button.
  *Fix:* Remove from the touch-target list or define its tap action; if TalkBack-only, say "focus target only, not tappable".

- **[Visual reference coverage] — DESIGN.md leans on an unnamed "source" it never links** (DESIGN.md:268, :271, :298, ~10 mentions)
  A consumer holding only the spines cannot resolve provenance or verify a recipe.
  *Fix:* One line under Brand & Style linking `imports/Currency Exchange.dc.html` and `.working/design-source-extract.md`; spines win on conflict.

- **[Accessibility] — 1.5 Header tagline fails at 4.09:1** (DESIGN.md §Components → Header plate)
  "DAILY MID-MARKET RATES" at 10px, rgba(23,16,3,.85) on brass.
  *Fix:* Full-opacity `ink-on-brass` #171003 (4.86:1); carry the tier via the existing size difference instead of alpha.

- **[Accessibility] — 1.6 Passing ratios with no safety margin; ink-on-brass capped at 4.86** (DESIGN.md `colors.ink-on-brass`; in-well .58; dashed-add .55)
  Every one sits within 0.5 of threshold; any brass lightening or alpha nudge pushes them under.
  *Fix:* One-line contract in §Colors: tiers must compute ≥ 4.5:1 composited; brass may not lighten past #93803f under ink.

- **[Accessibility] — 2.3 Park Lane NF: art-deco all-caps at 9.5–12px with .14–.2em tracking** (DESIGN.md `typography.rate-date`, labels, `button`)
  All-caps + wide tracking + tiny size compounds into slow, error-prone reading; currency names are the worst case.
  *Fix:* Floor Park Lane roles at 10sp; verify I/1, O/0, E/F in the specimen review; consider sentence-case currency names. **(Skipped: sentence-case currency names — design decision; size floor and specimen checks stand.)**

- **[Accessibility] — 3.2 Favourites rows and wells must be explicitly declared non-live** (EXPERIENCE.md §Component Patterns; §Data Freshness)
  An implementer who marks rows or THEY GET as live regions produces a 10-utterance storm per digit.
  *Fix:* One sentence: only the single debounced conversion announcement is a live region; row/well updates are silent.

- **[Accessibility] — 3.4 Focus destinations after destructive/morphing actions are unspecced** (EXPERIENCE.md §Component Patterns; §Accessibility Floor)
  Unstar removes the focused subtree; DONE lowers the keypad under focus; +→star replaces the focused node.
  *Fix:* Pin: unstar → next row (previous if last); DONE → YOU SEND well; + → stays on the swapped-in star, announces "Added. Starred."

- **[Accessibility] — 3.5 Long-press ⌫ clear has no TalkBack path** (EXPERIENCE.md §Component Patterns, Keypad)
  TalkBack intercepts long-press; no route to "clear" except tapping ⌫ twelve times.
  *Fix:* Custom accessibility action "Clear amount" on ⌫ (and/or the YOU SEND well).

- **[Accessibility] — 3.6 Rebase has no completion announcement** (EXPERIENCE.md §Component Patterns; §Accessibility Floor)
  The copper highlight cross-fade is the only rebase confirmation — purely visual.
  *Fix:* Announce on completion: "Base currency: Japanese yen. Quote: euro." (mirrors the swap utterance).

- **[Accessibility] — 3.7 Reorder custom actions lack position feedback** (EXPERIENCE.md §Accessibility Floor)
  Without "Moved to position 2 of 6" the user cannot know where the row landed or when they hit a boundary.
  *Fix:* Spec "Moved up. Position 2 of 6." and "Already at top."

- **[Accessibility] — 4.2 The 36px ‹ back coin is missing from the expansion list** (DESIGN.md Add-currency sheet; EXPERIENCE.md Accessibility Floor)
  36px < 48dp and it is the sheet's only on-screen exit; system back mitigates, the PRD floor is unconditional.
  *Fix:* Add the back coin (and the Add-screen's in-slot 28px star) to the expanded-target enumeration.

- **[Accessibility] — 4.3 Expanded 48dp star target vs row-tap rebase: overlapping gestures, resolution unspecced** (EXPERIENCE.md §Component Patterns + Accessibility Floor; DESIGN.md `favourite-row`)
  Users aiming at the row's right edge silently unstar instead of rebase — a destructive mis-tap.
  *Fix:* Spec the split: trailing 48dp column belongs to the star; rebase claims the remainder; the expanded target may not extend past the row-value column.

- **[Accessibility] — 6.2 The 12-digit cap is silent to everyone, including TalkBack** (EXPERIENCE.md §Component Patterns, Keypad)
  A blind user hears the same value repeat and cannot tell broken app from missed key from limit.
  *Fix:* Announce "Maximum length" once when a keystroke is dropped at the cap (TalkBack only).

- **[Accessibility] — 6.3 No dictation/voice input path for amounts** (EXPERIENCE.md §Foundation; §Component Patterns)
  Replacing the IME removes voice typing and braille-keyboard entry; mitigable via per-key Voice Access labels — the realistic v1 floor.
  *Fix:* Accept for v1, record it: note Voice-Access compatibility and log "system IME option for amount entry" as deferred.

### Low (23)

- **[Flow coverage] — UJ-3 is the only flow without a failure line** (EXPERIENCE.md:164-172)
  The true failure (first-ever launch, no network → seed rates) already exists in the Data Freshness table (:91).
  *Fix:* One cross-referencing failure line under UJ-3.

- **[Flow coverage] — FR-3 (Swap) and FR-13 (Reorder) exercised only in Component Patterns** (EXPERIENCE.md)
  Acceptable since no UJ covers them; noted for story-writers who mine flows first.
  *Fix:* None required.

- **[Token completeness] — Dead color tokens brass-link / brass-link-hover** (DESIGN.md:21-22)
  No anchors exist in v1.
  *Fix:* Delete or comment as reserved.

- **[Token completeness] — sheet-amount and spacing scale defined but only used as literals** (DESIGN.md:86-91, :370)
  *Fix:* Reference the tokens in body text or drop the unused scale entries.

- **[Component coverage] — "Converter pair" → "Converter panel" + "Amount wells" mapping missing**
  *Fix:* One parenthetical: "Converter pair = converter-panel + two amount-wells + swap-button".

- **[Component coverage] — Name drift** (favourite-row / "Favourites row" / "Favourites list row"; dashed-add-control variants)
  *Fix:* One canonical name per component, repeated exactly.

- **[State coverage] — Display overflow beyond the input cap unspecified** (EXPERIENCE.md:63)
  *Fix:* One line: autoshrink or ellipsize rule for well amount and row value.

- **[State coverage] — Focus-visible treatment for hardware-keyboard/d-pad users unspecified**
  *Fix:* One line in Accessibility Floor (system focus highlight, or a copper ring reusing `selected-copper`).

- **[Visual reference coverage] — Composition reference lumps three PNGs without naming what each illustrates** (EXPERIENCE.md:32)
  main-screen-bottom.png mostly shows removed chrome (bottom nav, LIVE badge) with no caveat.
  *Fix:* Per-file annotation.

- **[Visual reference coverage] — Orphaned assets** (imports/uploads/*.png, dropped DubbaDubba fonts, .working/font-specimen.html)
  *Fix:* Link the specimen from the font-licensing note; delete or annotate the rest.

- **[Bloat] — Repeated decisions invite drift** (no-keypad-scrim ×3, press-travel ×4)
  *Fix:* One canonical statement per decision, referenced elsewhere.

- **[Bloat] — CSS recipes lack a platform-translation note beyond the scrollbar** (DESIGN.md:373)
  *Fix:* One sentence in Brand & Style: recipes are reference-CSS mapped by architecture to toolkit primitives.

- **[Inheritance] — FR-5 never cited in EXPERIENCE.md**
  *Fix:* Add "(FR-5)" to the Favourites list row pattern.

- **[Inheritance] — EXPERIENCE.md:34 privacy-placement block stale against updated PRD §5**
  *Fix:* Replace the open block with the resolved statement ("no in-app statement surface in v1").

- **[Inheritance] — "DESIGN.md.components" lowercase** (EXPERIENCE.md:55)
  *Fix:* Capitalize.

- **[Shape fit] — EXPERIENCE.md frontmatter lacks the sources: key**
  *Fix:* Add `sources: [_bmad-output/planning-artifacts/prds/prd-currency-2026-08-10/prd.md]`.

- **[Shape fit] — Component Patterns table drops the "Use" column present in both examples**
  Placement is recoverable from IA. **(Skipped — optional; left as-is knowingly.)**
  *Fix:* Optional — add the column or leave as-is knowingly.

- **[Accessibility] — 1.7 Keypad key faces are 1.10:1 against the sheet** (DESIGN.md `colors.key-mid` vs `colors.sheet`)
  Acceptable (glyphs 9.86:1 identify keys), but under glare/grayscale the grid dissolves.
  *Fix:* None required; the key drop shadow is load-bearing for separation and must not be removed under reduce-motion or performance flags.

- **[Accessibility] — 2.4 Single-cut fonts force hierarchy onto opacity — root cause of the contrast failures** (DESIGN.md §Typography)
  *Fix:* Prefer size/tracking differentiation over lower alpha; document .6 as the effective floor for cream on greens.

- **[Accessibility] — 3.8 Scrim interactivity undefined** (EXPERIENCE.md §IA; DESIGN.md add-currency-sheet scrim)
  *Fix:* One line: scrim not interactive, invisible to accessibility services; dismissal is ‹ or system back only.

- **[Accessibility] — 4.4 px/dp units conflated across the pair**
  *Fix:* One line in DESIGN.md: all px values are dp on Android (sp for type at scale 1.0).

- **[Accessibility] — 5.2 Copper-highlight cross-fade and search settle not explicitly under reduce-motion** (EXPERIENCE.md §Component Patterns vs §Motion)
  *Fix:* Amend to "…sheets, list changes, highlight cross-fades, and search reflow snap instantly."

- **[Accessibility] — 6.4 Amount-well semantics: don't expose a fake text field** (EXPERIENCE.md §IA; §Accessibility Floor)
  Wells announced as editable text fields promise an IME that never comes.
  *Fix:* Spec role and utterance: "You send: 250 euros. Button. Double-tap to edit amount." / "You receive" — both raise the keypad.

## Reviewer files

- `_bmad-output/planning-artifacts/ux-designs/ux-currency-2026-08-10/review-rubric.md` (primary rubric, 8 categories)
- `_bmad-output/planning-artifacts/ux-designs/ux-currency-2026-08-10/review-accessibility.md` (accessibility reviewer)
