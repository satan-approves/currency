# Spine Pair Review — currency

Reviewed: `DESIGN.md` + `EXPERIENCE.md` (this folder) against PRD `prd-currency-2026-08-10/prd.md` (UJ-1…UJ-4, FR-1…FR-13, glossary), the bmad-ux example spines, and `design-md-spec.md`. Mechanical checks were run programmatically (token-ref resolution, hex completeness, UJ verbatim diff, WCAG contrast math).

## Overall verdict

A near-clean contract: mechanics are genuinely strong — 129 token references (55 unique) in DESIGN.md and 4 in EXPERIENCE.md all resolve, all 27 color tokens carry hex, all four UJs are inherited verbatim, all 13 FRs are behaviorally covered, and the reconcile pass (F1–F12) was demonstrably applied. Two high-severity gaps block a clean source-extract: DESIGN.md contains **zero contrast content** while EXPERIENCE.md and the PRD NFR contractually delegate WCAG AA to it (and several committed combinations measurably fail), and the **Quote lifecycle on unstar** is undefined (unstarring the current Quote's row is permitted but leaves the Converter pair with no specified Quote). Fix those two and the medium provenance/state items, and this pair is a solid downstream contract.

## 1. Flow coverage — strong

Checked: every PRD UJ has a Key Flow; protagonist, numbered steps, climax beat, failure path; every FR lands somewhere behavioral. UJ-1…UJ-4 each have a Key Flow with the PRD journey quoted verbatim as its epigraph, numbered steps, an explicit **Climax** beat, and (UJ-1, UJ-2, UJ-4) a failure path. FR map: FR-1/2 (UJ-1, Converter pair), FR-3 (Swap button pattern), FR-4 (UJ-2), FR-5 (Favourites list row + State Patterns), FR-6 (UJ-4, Add Currency pattern), FR-7 (Star button + state row), FR-8 (First launch state), FR-9/10/11 (Data Freshness & Offline, UJ-3), FR-12 (Base row + missing-previous-date states), FR-13 (Reorder pattern). No FR is orphaned.

### Findings
- **low** UJ-3 is the only flow without a failure line (EXPERIENCE.md:164-172). Its own degraded-path status is a fair excuse, but the true failure ("first-ever launch, no network" → seed rates) already exists in the Data Freshness table (EXPERIENCE.md:91). *Fix:* one cross-referencing failure line under UJ-3.
- **low** FR-3 (Swap) and FR-13 (Reorder) are exercised only in Component Patterns, never in a flow — acceptable since no UJ covers them; noted for story-writers who mine flows first. *Fix:* none required.

## 2. Token completeness — adequate

Checked: parsed YAML frontmatter into flattened key paths; extracted every `{path.to.token}` reference from both files; verified resolution; verified every color token is 6-digit hex; searched both files for contrast targets; computed WCAG ratios for the load-bearing combinations from committed values.

Mechanics are clean: **0 unresolved references** in either file; **27/27 colors have hex** (no CRITICAL). Contrast is the hole: the word "contrast" appears zero times in DESIGN.md, yet EXPERIENCE.md:130 declares "Visual contrast lives in `DESIGN.md` (WCAG AA per PRD NFRs)" — the pointer dangles, and the PRD NFR (§5, WCAG AA text contrast) has no owner.

### Findings
- **high** No contrast targets anywhere in DESIGN.md, and measured values fail AA at committed opacities: tagline ink `rgba(23,16,3,.85)` on brass-plate = **4.09:1** (10px text, needs 4.5); "TAP TO CONVERT" at `.52` on leather = **4.39:1**; row rate line at `.55` = **4.46:1** (borderline); unstarred star `.28` = **2.19:1** (non-text state indicator, needs 3:1); search placeholder `.4` = **3.07:1**. Passing combos for reference: phosphor-on-well 11.95:1, cream-code-on-row 11.15:1, ink-on-brass 4.86:1, deltas 8.46/6.61:1 (DESIGN.md Colors section, lines 250-262; EXPERIENCE.md:130). *Fix:* add a contrast paragraph (or per-token annotations) to DESIGN.md.Colors stating AA targets for each text tier on each surface; raise the failing low-alpha tiers (≈ .52→.60, .55→.58 on rows, tagline .85→1.0) or explicitly downgrade small labels to AA-large with size justification; state the star's non-text 3:1 exception or fix it.
- **low** Dead color tokens `brass-link` / `brass-link-hover` (DESIGN.md:21-22) — no anchors exist in v1 (reconcile N/A noted this). *Fix:* delete or comment as reserved.
- **low** `typography.sheet-amount` (DESIGN.md:86-91) is defined but the Keypad body spec restates "amount 26px" literally (DESIGN.md:370); `spacing.'1'–'7'`, `list-gap`, `keypad-gap` are likewise defined but only ever used as literals in prose. *Fix:* reference the tokens in body text or drop the unused scale entries.

## 3. Component coverage — adequate

Checked: enumerated every component named anywhere in either file; verified each has a DESIGN.md.Components visual spec AND an EXPERIENCE.md Component Patterns behavioral spec (or a justified N/A for non-interactive elements). Matrix: header plate (V✓ / non-interactive), rate-date block (V✓ / see finding), converter panel + amount wells (V✓ / "Converter pair" B✓), swap button (V✓/B✓), coin icon (V✓ / non-interactive), favourites row (V✓/B✓), star button (V✓/B✓), add-currency sheet/screen (V✓/B✓ — the sheet-vs-screen naming is explicitly reconciled at EXPERIENCE.md:27), search field (V✓/B✓), + button (V✓ / B✓ inside Add Currency pattern), keypad (V✓/B✓), dashed add control (V✓/B✓), section header (V✓ / static), scrollbar (V✓ / system behavior). Behavioral rules are real rules (recompute-within-one-frame, in-place swap, batch-add stay-on-screen), not one-word descriptions.

### Findings
- **medium** Reorder has behavior (EXPERIENCE.md:67: pickup, drag, neighbors animate, drop) but **no visual spec for the picked-up row** — no lifted elevation, scale, shadow, or opacity treatment in DESIGN.md; the dragged state is the one moment the "raised vs recessed" physics system must answer and doesn't. *Fix:* add a dragged-row state to `favourite-row` in DESIGN.md.Components (e.g., converter-panel-class ambient shadow + slight scale).
- **medium** The rate-date block is listed among controls whose "touch/focus target expands to 48dp" (EXPERIENCE.md:133), implying it is interactive — but no tap behavior is defined for it anywhere in either spine. A dev cannot tell if it's a button. *Fix:* either remove it from the touch-target list (it's a readout) or define its tap action; if it's only a TalkBack focus stop, say "focus target only, not tappable".
- **low** EXPERIENCE's "Converter pair" (glossary term) decomposes into DESIGN's "Converter panel" + "Amount wells" with no explicit mapping sentence. *Fix:* one parenthetical in either file ("Converter pair = converter-panel + two amount-wells + swap-button").
- **low** Name drift: "Favourites row" (DESIGN body) / `favourite-row` (frontmatter) / "Favourites list row" (EXPERIENCE); "Dashed add-currency control" (DESIGN body) / `dashed-add-control` (frontmatter) / "Dashed + ADD CURRENCY control" (EXPERIENCE). All discernible, none identical. *Fix:* pick one canonical name per component and repeat it exactly.

## 4. State coverage — adequate

Checked: walked both IA surfaces against the applicable-state list. Main screen: first launch ✓ (EXPERIENCE.md:73), cold/warm open ✓ (no loading states by design — cache renders instantly, EXPERIENCE.md:82), empty amount ✓ (:74), Base row ✓ (:75), missing previous Rate date ✓ (:76), offline ✓ (:90), both-providers-fail ✓ (:89), keypad up/down ✓ (:29), pressed states ✓ (DESIGN Press = travel). Add Currency screen: no matches ✓ (:77), cleared query ✓ (:66), starred-in-place ✓ (:65), focus trap + return focus ✓ (:138). Error and offline posture is exceptionally well committed (the "no spinners ever" table). The gaps are list-shape edge states:

### Findings
- **high** Unstarring the current **Quote's** row is allowed (only the Base is protected, FR-7 / EXPERIENCE.md:62) but the Quote lifecycle is undefined: what becomes the Quote currency, where the copper highlight goes, and what THEY GET shows. Same root gap: the minimum-list state (user unstars everything but the Base) and Swap behavior when no other Favourite exists are unspecified. Story-dev hits this on the first unstar implementation. *Fix:* one State Patterns row + one Star button clause, e.g. "unstar the Quote → the most recent previous Quote (or the first remaining Favourite) becomes Quote; a Base-only list shows the converter with an empty THEY GET / swap disabled" — any committed rule beats silence.
- **low** Display overflow beyond input: the 12-significant-digit cap is committed (EXPERIENCE.md:63) but not what a max-width amount does at 31px in the YOU SEND well, nor what a huge converted value does to the row's right column (`min-width:0` middle column implies the value column wins — unstated). *Fix:* one line: autoshrink or ellipsize rule for well amount and row value.
- **low** Focus-visible treatment for hardware-keyboard/d-pad users is unspecified; the surface bans Material chrome, and TalkBack's own focus rect covers only screen-reader users. *Fix:* one line in Accessibility Floor (system focus highlight acceptable, or a copper focus ring reusing `selected-copper`).

## 5. Visual reference coverage — thin

Checked: inventoried `imports/` (3 screenshots, source HTML, 4 uploads PNGs, 4 fonts) and `.working/` (design-source-extract.md, font-specimen.html) against inline links in both spines. EXPERIENCE.md:32 links the three screenshots and states "Spine wins on conflict" — exactly once, correct place ✓. DESIGN.md links the two adopted font files inline at Typography ✓.

### Findings
- **medium** DESIGN.md leans on an unnamed "source" throughout ("inherited from the source verbatim" :271, "Signature recipes (lift verbatim)" :298, "the source's Share Tech Mono" :268, ~10 mentions) but never links `imports/Currency Exchange.dc.html` or `.working/design-source-extract.md`. A consumer holding only the spines cannot resolve the provenance or verify a recipe. *Fix:* one line under Brand & Style: "Source design: `imports/Currency Exchange.dc.html`, distilled in `.working/design-source-extract.md`; the spines win on conflict — recipes here are already reconciled."
- **low** The composition reference lumps all three PNGs without naming what each illustrates; `main-screen-bottom.png` mostly shows chrome the spines removed (bottom nav, LIVE badge) with no caveat — a literal-minded consumer could reintroduce it. *Fix:* per-file annotation, e.g. "main-screen-bottom.png — list bottom + (removed) nav bar; see Layout & Spacing for what was dropped."
- **low** Orphans: `imports/uploads/*.png` (4 files, reference-only per extract), `imports/fonts/DubbaDubbaNf-9B62.ttf` + `Dubbadubbaa-lP9q.ttf` (dropped candidates per memlog), `.working/font-specimen.html` (evidence behind the provisional font pairing, unlinked from DESIGN.md's Typography note). *Fix:* link the specimen from the font-licensing note; delete or annotate the dropped fonts and uploads.

## 6. Bloat & overspecification — adequate

DESIGN.md is 388 lines vs the 93–157-line examples, but the excess is the product: a from-scratch skeuomorphic system where procedural CSS recipes *are* the identity ("lift verbatim" is the intended consumption mode), and the reconcile pass explicitly restored recipes that flattening had lost (F6, F7, F9). This is committed detail, not gold-plating. EXPERIENCE.md (186 lines) is dense but every row carries a decision.

### Findings
- **low** The no-keypad-scrim decision is stated three times (DESIGN frontmatter comment :202, DESIGN Keypad component :370, EXPERIENCE IA :30) and press-travel appears in four places — consistent today, but N copies invite drift. *Fix:* keep one canonical statement per decision, reference it elsewhere.
- **low** All recipes speak CSS for a native Android target; only the scrollbar carries a platform-translation note (":373 On Android this maps to…"). *Fix:* one sentence in Brand & Style: "recipes are reference-CSS; architecture maps them to the chosen UI toolkit's brush/shadow primitives."

## 7. Inheritance discipline — strong

Checked: programmatic diff of UJ texts (all four **verbatim** from the PRD); FR citations; glossary term usage; cross-file component naming; EXPERIENCE token-ref resolution (4/4 resolve). Glossary terms — Base currency, Quote currency, Converter pair, Favourite(s list), Rate, Rate date, Change indicator, Rate provider, Add Currency screen — are used verbatim and capitalized as defined throughout EXPERIENCE.md; DESIGN.md consistently uses the derived visual vocabulary ("Quote-highlighted", "Base row"). The PRD's four design-update open questions (nav removal, LIVE→rate-date, tagline, Base-row delta) are all discharged in the spines, and EXPERIENCE.md:34 correctly surfaces the one remaining PRD conflict (privacy statement placement) rather than silently resolving it. (Note: PRD §5 now says Play-listing-only per Max's override — the EXPERIENCE "Open (PRD conflict)" block at :34 is already stale against the updated PRD and can be closed.)

### Findings
- **low** FR-5 is the only FR never cited in EXPERIENCE.md (its content is fully covered by the Favourites list row pattern and State Patterns). *Fix:* add "(FR-5)" to the Favourites list row pattern for traceability.
- **low** EXPERIENCE.md:34 still frames the privacy placement as an open PRD conflict, but the PRD (§5, updated 2026-08-11) already records the resolution ("no in-app statement surface in v1"). *Fix:* replace the open block with the resolved statement.
- **low** "Visual specs live in `DESIGN.md.components`" (EXPERIENCE.md:55) — lowercase; the examples and rubric use `DESIGN.md.Components`. *Fix:* capitalize.

## 8. Shape fit — strong

Checked: DESIGN.md body section order against the spec's canonical eight — all present, exact order (Brand & Style → Colors → Typography → Layout & Spacing → Elevation & Depth → Shapes → Components → Do's and Don'ts) ✓; frontmatter carries every spec key (name, description, colors, typography, rounded, spacing, components) ✓. EXPERIENCE.md required defaults all present (Foundation, IA, Voice and Tone, Component Patterns, State Patterns, Interaction Primitives, Accessibility Floor, Key Flows); Responsive & Platform correctly omitted (single-surface Android, matching the mobile example's omission); Inspiration & Anti-patterns omitted (allowed). Invented sections earn their place: **Data Freshness & Offline** carries the PRD's rates-pipeline pillar (FR-9…FR-11, UJ-3), and the Haptics/Motion/Gesture-map subsections encode Max's recorded directives (haptics-on-buttons-only, fluidity) as testable rules.

### Findings
- **low** EXPERIENCE.md frontmatter lacks the `sources:` key both example spines carry; the PRD path lives only in body prose (:10). *Fix:* add `sources: [_bmad-output/planning-artifacts/prds/prd-currency-2026-08-10/prd.md]`.
- **low** Component Patterns table drops the "Use" column present in both examples (Component | Use | Behavioral rules). Placement is recoverable from IA, but the column is where surface-scoping lives. *Fix:* optional — add the column or leave as-is knowingly.

## Mechanical notes

- **Token refs:** DESIGN.md 129 refs / 55 unique — 0 unresolved. EXPERIENCE.md 4 refs (`colors.delta-positive`, `colors.delta-negative`, `components.favourite-row.selected-ring`, `components.keypad-key.press-travel`) — 0 unresolved. `{rounded.2xl}` resolves (unquoted numeric-leading YAML key, parses as string — fine).
- **Hex completeness:** 27/27 color tokens are 6-digit hex. Alpha-variant usage is expressed in prose/comments (e.g., `stitch-brass` "at .18–.24"), which is consistent and consumable.
- **Dead tokens:** `colors.brass-link`, `colors.brass-link-hover`, `typography.sheet-amount`, `spacing.'1'–'7'`, `spacing.list-gap`, `spacing.keypad-gap` — defined, never referenced by either body.
- **Name inconsistencies:** `favourite-row` / "Favourites row" / "Favourites list row"; `dashed-add-control` / "Dashed add-currency control" / "Dashed + ADD CURRENCY control"; `DESIGN.md.components` lowercase (EXPERIENCE.md:55).
- **Cross-refs:** EXPERIENCE.md:130 delegates WCAG AA to DESIGN.md, which contains no contrast content (finding 2-high). DESIGN.md's "the source" is never resolved to a file path (finding 5-medium). EXPERIENCE.md:34 open-question block is stale against the updated PRD §5.
- **Frontmatter:** DESIGN.md carries extra keys (`title`, `status`, `created`, `updated`) beyond the spec's list — harmless. EXPERIENCE.md lacks `sources:` (examples carry it).
- **Reconcile follow-through verified:** all 12 findings from `reconcile-design-source.md` (F1 scrim ownership, F2 press scope, F3 starred search rows, F4 header padding overrides, F5 scrollbar, F6 rivets, F7 hero-panel elevation, F8 DONE variant, F9 sheet texture, F10 search rate line, F11 typographic drift batch) are present as fixes in the current DESIGN.md.
- **Severity tally:** critical 0 · high 2 · medium 3 · low 13.
