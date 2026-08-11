# Reconciliation — design source vs spines (DESIGN.md / EXPERIENCE.md)

Date: 2026-08-10. Source of truth: `.working/design-source-extract.md` + `imports/*.png`.
Known intentional divergences (nav removal, LIVE→rate-date, tagline, Base-row delta, font swaps, keypad scrim drop, status bar) verified as documented and **excluded** below — except where one spine failed to follow through (F1).

**Token cross-reference audit: 0 broken refs.** All 4 `{…}` refs in EXPERIENCE.md (`colors.delta-positive`, `colors.delta-negative`, `components.favourite-row.selected-ring`, `components.keypad-key.press-travel` ×2) resolve against DESIGN.md frontmatter; all ~55 DESIGN.md body refs resolve against its own frontmatter. Dead-but-defined tokens (harmless): `colors.brass-link`, `colors.brass-link-hover`, `typography.sheet-amount`.

---

## Contradictions (spine vs spine)

### F1 — Keypad scrim: DESIGN.md still ships it, EXPERIENCE.md dropped it — HIGH (contradiction)
- **Source:** keypad sheet over scrim `rgba(4,8,5,.55)`, fade `opacity .25s ease` (extract §1.1, §7).
- **DESIGN.md** (Components → Keypad): "…`0 -18px 40px rgba(0,0,0,.65)` **over scrim `rgba(4,8,5,.55)`**".
- **EXPERIENCE.md** (IA): "**No scrim behind the keypad** … The scrim token belongs to the Add Currency screen only" (documented intentional divergence).
- **Gap inside the gap:** the scrim value `rgba(4,8,5,.55)` is defined *only* in the keypad line DESIGN.md must delete; the Add Currency scrim that EXPERIENCE.md requires ("slides up over a scrim fading .25s") has **no visual spec anywhere** in DESIGN.md (not in the `add-currency-sheet` component, not as a token).
- **Fix:** remove "over scrim …" from the keypad component; add `scrim: rgba(4,8,5,.55)` to `add-currency-sheet`.

### F2 — Press-travel scope disagreement — MEDIUM (contradiction + gap)
- **Source:** active/press state defined only for keypad keys and DONE (`translateY(1.5px)` + inset shadow); "No other hover states defined" (§5.8, §7).
- **DESIGN.md** (Elevation & Depth): "Pressable elements (**keys, DONE**) depress…".
- **EXPERIENCE.md** (Motion): "press travel … while held (**keys, DONE, swap, +, star**)".
- EXPERIENCE extends travel to three element classes (raised coin, brass mini-plate, *recessed* star) for which DESIGN.md defines no pressed treatment — the star is already a pressed recess, so "depress 1.5px + flatten shadow" is undefined for it. Either DESIGN.md specs pressed states for swap/+/star or EXPERIENCE trims the list back to keys/DONE.

### F3 — Add Currency row star state required by EXPERIENCE, unspecified in DESIGN — MEDIUM (gap, cross-spine)
- **EXPERIENCE.md** (Component Patterns → Add Currency screen): already-starred currencies "appear in place with a **filled star**"; on + tap "the row's **+ swaps to a filled star in place**".
- **DESIGN.md** (`add-currency-sheet` + Components body): search row spec ends at "…and a **+ button** right". No star variant for search rows (size, recess, colors — reuse of `star-button` is plausible but unstated), and no + → star morph visual.
- **Source:** shows only + buttons (add-currency-screen.png), so this is a new state the spines invented — DESIGN.md must own its look.

### F4 — `add-currency-sheet.header` frontmatter points at the wrong paddings — LOW (contradiction, internal)
- Frontmatter: `add-currency-sheet.header: '{components.header-plate}'` → inherits `padding: 15px 18px; margin: 6px 14px 0`.
- Body (and source §6): search header plate is pad `11px 14px` (and has no 6px top margin — a 44px spacer/system inset sits above).
- One of the two wins silently at build time. Body matches source; frontmatter ref should be annotated or given overrides.

---

## Gaps — source recipes absent/altered in DESIGN.md

### F5 — Brass scrollbar styling entirely dropped — MEDIUM (gap)
- **Source (§1.2, §3):** thumb `linear-gradient(90deg,#b89a55,#6e5926)`, hover `(90deg,#cfb069,#7d6630)`, r2; `scrollbar-width:thin; scrollbar-color:#8a7136 transparent` on both scroll areas.
- **DESIGN.md:** no mention (no token, no component, no Do/Don't). EXPERIENCE.md is silent on scroll-indicator treatment too.
- v1 keeps two scrollable surfaces (Favourites list, search results). On Android this becomes the scrollbar/overscroll indicator spec — either carry the brass thumb recipe or record an explicit drop decision. Currently it silently defaults to Material chrome, which the Foundation section forbids.

### F6 — Rivet & center-screw recipes named but recipe-less — MEDIUM (gap)
- **Source (§5.4):** 8px corner rivets: `repeating-conic-gradient(rgba(255,240,200,.18) 0deg 20deg, rgba(12,8,1,.4) 20deg 40deg)` + `radial-gradient(circle at 36% 30%, #bfa562, #5c4a1c 60%, #332608)`, bg `#5e5028`, `box-shadow: 0 1px 1px rgba(0,0,0,.5), 0 0 0 1px rgba(20,14,2,.4), 0 1px 1px rgba(255,244,200,.2) inset`; 11px center screw `#c9ae6c → #5c4a1c 62% → #2c2106`, `0 1px 2px rgba(0,0,0,.45), 0 0 0 1px rgba(30,22,6,.5), 0 1px 1px rgba(255,244,200,.25) inset`; positioned 9px inset at plate corners.
- **DESIGN.md:** header-plate says "8px corner rivets + 11px center screw" and add-currency header says "8px rivet dot" — sizes only. The coin recipe (2.5°/5° reeding, different ramps) is not a substitute (rivets use 20°/40° facets and their own colors/shadows). Builder cannot reproduce the header without going back to the source HTML.

### F7 — Converter panel surface folded into the row recipe; its depth lost — MEDIUM (alteration)
- **Source (§5.5):** panel `#202824` with gradient `rgba(255,255,255,.05) → 0 at 18% → rgba(0,0,0,.22)` and `box-shadow: 0 1px 0 rgba(230,242,220,.08) inset, 0 -1px 0 rgba(0,0,0,.55) inset, 0 2px 3px rgba(0,0,0,.5), **0 10px 20px rgba(0,0,0,.35)**` — the hero card's big ambient drop.
- **DESIGN.md** (Elevation & Depth): "**Raised green card (rows / panel)**" gives only the row values (gradient `.07/.01 42%/.18`, shadow `…0 5px 9px -3px…`). The panel's distinct (deeper, softer) elevation is silently replaced by the flatter row treatment.

### F8 — Header brass hammered-dot layer dropped; DONE shadow variant unspecified — LOW (gap)
- **Source (§5.2):** brass recipe includes `repeating-radial-gradient(circle at 62% 38%, rgba(30,20,2,.05) 0 3px, transparent 3px 9px)` **(header only)**; DONE button = same recipe minus dots with drop reduced to `0 5px 12px rgba(0,0,0,.4)`.
- **DESIGN.md:** brass code block carries 4 of 5 layers — the header-only dot layer is omitted with no note; the + button's reduced shadow IS specified but DONE's is not (it inherits the header's `0 7px 16px` — heavier than source).

### F9 — Keypad sheet surface gradient + micro-brush missing — LOW (gap)
- **Source (§5.9):** sheet = `#242c26` + `linear-gradient(180deg, rgba(255,255,255,.05), rgba(0,0,0,.12))` + **vertical** micro-brush.
- **DESIGN.md** keypad: base color + box-shadow + handle only; the surface texture layers are absent (every other green surface got its gradient carried over).

### F10 — Search-row rate line unspecified visually — LOW (gap, pairs with F3)
- **Source screenshot** (add-currency-screen.png): every result row shows "1 EUR = 1.09 USD" under code/name.
- **EXPERIENCE.md** requires it ("each row with its Rate against the current Base"); **DESIGN.md** add-currency row spec lists coin, code 14px, name 11px, + button — no rate line role/color (presumably `{typography.numeric-meta}` at `rgba(236,223,194,.55)`, but unstated).

### F11 — Small typographic drift — LOW (alterations, batch)
- **THEY GET glow:** source `.3` alpha for phosphor-alt vs `.35` for YOU SEND; DESIGN.md uses `.35` for both — and pins blur `0 0 6px`, which the extract never gives (invented, unflagged).
- **Row sub-code:** source `300 9.5px Oswald, .14em` — DESIGN.md keeps "9.5px at .55" but drops the `.14em` tracking (and face) from both frontmatter and body.
- **Phosphor label `.58` tier** (in-well rate line) collapsed into `.62` — only `.62`/`.4` survive.
- **In-well rate line face ambiguity:** source sets well labels *and* the in-well rate line in the mono face; DESIGN.md's "numerals → Breamcatcher, words → Park Lane" rule reassigns `well-label` to Park Lane (self-consistent, fine) but never says which face "1 EUR = 0.85 GBP" in the THEY GET top line uses.
- **Swap-button rim** spec omits the green environmental-reflection layer (`radial-gradient(circle at 66% 74%, rgba(38,58,42,.38), transparent 60%)`) that the adjacent coin-icon recipe carries; source applies it to all rims.
- **Search-screen leather variant:** source drops the `0 2px 1px …` highlight from the box-shadow; DESIGN.md notes the reduced gradient layers but not the shadow variant.

### F12 — Behaviors altered/added in EXPERIENCE.md (self-flagged; verify, don't fix) — LOW
- **Add Currency entrance axis:** source slides in **from the right** (`translateX 105%↔0`, `.32s`); EXPERIENCE.md makes it a **slide-up** sheet at `.3s`, repurposing the `.32s` as a new "search field entrance" that has no source counterpart. Flagged inline as `[ASSUMPTION]` — deliberate, but note it is not on the approved-divergence list.
- **Number formatting:** source hard-codes `en-US`; EXPERIENCE.md says device-locale (sensible productization; deltas' explicit `+`/`−` preserved).
- Additions with no source basis, all `[ASSUMPTION]`-flagged: long-press `⌫` clear, 12-digit cap, cross-fading copper highlight, haptic map, reduce-motion. No action needed.

### N/A — consciously out of scope (recorded for completeness)
- Page radial (`#232d26→#0c110e→#070a08`), bezel recipes, frame radii 36/42/52, page noise: design-tool device frame, not app surface. `colors.page-bg` survives as a token but its radial is (correctly) unused.
- Link hover `#c9a45c → #e0bd76`: no anchors exist in v1; tokens `brass-link`/`brass-link-hover` are dead weight but harmless.
- LIVE→SYNC 900ms refresh swap: part of the removed LIVE concept.
- Bottom nav (incl. nav-tab surface `#2b342e`, nav-fade), LIVE badge/LED, 9:41 status bar, Base-row delta, keypad-scrim *decision* (F1 is about DESIGN.md's stale text, not the decision), font swaps: intentional per brief.

---

## Suggested fix order
1. F1 (delete stale scrim from keypad; give add-currency-sheet its scrim spec)
2. F5, F6, F7 (carry the three missing/flattened source recipes into DESIGN.md)
3. F2, F3, F4 (align spines on press scope, search-row star, header padding)
4. F8–F11 (small recipe/typography drift), F12 (confirm the entrance-axis assumption with the user)
