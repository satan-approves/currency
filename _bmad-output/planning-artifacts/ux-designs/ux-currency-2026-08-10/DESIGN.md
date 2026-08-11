---
title: currency — Design
status: final
created: 2026-08-10
updated: 2026-08-11
name: currency
description: Skeuomorphic brass-and-leather currency converter for Android. Dark theme only. Every texture is procedural CSS — no bitmap assets.
colors:
  # Greens — dark → light
  page-bg: '#0c110e'
  screen-leather: '#1b2620'
  well: '#18211a'
  panel: '#202824'
  row: '#222a25'
  sheet: '#242c26'
  key-hi: '#3c463f'
  key-mid: '#2b332c'
  key-lo: '#242b25'
  # Brass / gold
  brass-plate: '#93803f'
  brass-active: '#d09a55'
  coin-rim-hi: '#a78c48'
  coin-rim-mid: '#66521f'
  coin-rim-lo: '#332708'
  coin-face-hi: '#b99e5c'
  coin-face-mid: '#7a6229'
  coin-face-lo: '#443310'
  swap-face-hi: '#bfa562'
  swap-face-mid: '#7d642c'
  swap-face-lo: '#42330f'
  stitch-brass: '#d4be82'    # always used at alpha .18–.24
  selected-copper: '#c6803e' # ring at .85, glow at .25
  # Text
  phosphor: '#cfe3a6'
  phosphor-alt: '#d6e8b2'
  cream-primary: '#ecdfc2'
  cream-value: '#f0e5cb'
  ink-on-brass: '#171003'
  ink-on-coin: '#1c1403'
  # Deltas
  delta-positive: '#a8cf9c'
  delta-negative: '#dba08c'
typography:
  # Units: px = sp on Android for type roles, dp for chrome, at font scale 1.0 (see Typography note).
  # Two faces only, both single-cut local OTFs (provisional — "let's try that for now"):
  # Breamcatcher = ALL numerals (amounts, rates, deltas, keypad). Park Lane NF = everything else.
  # Source weights 300/500/600 (Oswald) collapse to the single cut; hierarchy carries
  # via size + tracking + opacity. [ASSUMPTION] on every collapsed weight below.
  brand-title:
    fontFamily: Park Lane NF
    fontSize: 17px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.2em
  tagline:
    fontFamily: Park Lane NF
    fontSize: 10px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.17em
  rate-date:
    fontFamily: Park Lane NF
    fontSize: 10px # was 9.5px — raised to the 10sp Park Lane floor (a11y review 2.3)
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.14em
  section-label:
    fontFamily: Park Lane NF
    fontSize: 10px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.2em
  well-label:
    fontFamily: Park Lane NF
    fontSize: 10px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.16em
  amount-display:
    fontFamily: Breamcatcher
    fontSize: 31px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.02em
  sheet-amount:
    fontFamily: Breamcatcher
    fontSize: 26px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.02em
  currency-code:
    fontFamily: Park Lane NF
    fontSize: 15px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.13em
  currency-name:
    fontFamily: Park Lane NF
    fontSize: 11px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.06em
  numeric-meta:
    fontFamily: Breamcatcher
    fontSize: 12px # was 10.5px — raised to the 12sp numeral floor (a11y review 2.2)
    fontWeight: '400'
    lineHeight: '1'
  row-value:
    fontFamily: Breamcatcher
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1'
  keypad-key:
    fontFamily: Breamcatcher
    fontSize: 21px
    fontWeight: '400'
    lineHeight: '1'
  button:
    fontFamily: Park Lane NF
    fontSize: 12px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.2em
  search-input:
    fontFamily: Park Lane NF
    fontSize: 15px
    fontWeight: '400'
    lineHeight: '1.3'
    letterSpacing: 0.08em
  add-control:
    fontFamily: Park Lane NF
    fontSize: 11px
    fontWeight: '400'
    lineHeight: '1'
    letterSpacing: 0.16em
rounded:
  xs: 2px
  sm: 4px
  md: 7px
  lg: 9px
  xl: 14px
  2xl: 20px
  full: 9999px
spacing:
  gutter: 14px
  list-gap: 10px
  keypad-gap: 9px
  safe-bottom: 26px # was 86px in source to clear bottom nav; nav removed in v1 [ASSUMPTION]
components:
  header-plate:
    background: '{colors.brass-plate}'
    foreground: '{colors.ink-on-brass}'
    radius: '{rounded.sm}'
    padding: 15px 18px
    margin: 6px 14px 0
  rate-date-block:
    radius: 3px
    padding: 8px 11px
    foreground: 'rgba(238,230,204,.72)'
    typography: '{typography.rate-date}'
  converter-panel:
    background: '{colors.panel}'
    radius: '{rounded.xl}'
    padding: '{spacing.gutter}'
    margin: '{spacing.gutter}'
  amount-well:
    background: '{colors.well}'
    foreground: '{colors.phosphor}'
    radius: '{rounded.md}'
    padding: 12px 14px
  swap-button:
    size: 54px
    inner-disc: 38px
    radius: '{rounded.full}'
    glyph-color: '{colors.ink-on-coin}'
  favourite-row:
    background: '{colors.row}'
    radius: '{rounded.lg}'
    padding: 12px 14px
    gap: 13px
    selected-ring: '0 0 0 1.5px rgba(198,128,62,.85), 0 0 10px rgba(198,128,62,.25)'
  coin:
    sizes: '46/36 row · 40/31 search · 54/38 swap · 36/26 back (outer/inner px)'
    rim: '{colors.coin-rim-hi} → {colors.coin-rim-mid} 56% → {colors.coin-rim-lo}'
    face: '{colors.coin-face-hi} → {colors.coin-face-mid} 60% → {colors.coin-face-lo}'
    symbol-color: '{colors.ink-on-coin}'
  star-button:
    size: 28px
    radius: 6px
    starred: '{colors.brass-active}'
    unstarred: 'rgba(236,223,194,.5)' # was .28 (2.19:1) — raised for 3:1 non-text state contrast
  add-currency-sheet:
    background: '{colors.screen-leather}'
    scrim: 'rgba(4,8,5,.55)'            # fades opacity .25s ease — the app's only scrim (the keypad has none)
    header: '{components.header-plate}' # brass recipe + edge strips only; padding/margin overridden below
    header-padding: 11px 14px           # NOT the plate's 15px 18px
    header-margin: 0 14px               # a 44px system-inset spacer sits above — no 6px top margin
    row-padding: 11px 14px
  search-field:
    background: '{colors.well}'
    foreground: '{colors.phosphor}'
    placeholder: 'rgba(205,228,170,.58)' # was .4 (3.07:1) — raised to the in-well rate-line tier for AA
    radius: '{rounded.md}'
    padding: 11px 14px
  add-button:
    size: 30px
    radius: '{rounded.sm}'
    background: '{colors.brass-plate}'
    glyph-color: '{colors.ink-on-brass}'
  keypad-sheet:
    background: '{colors.sheet}'
    radius: 20px 20px 0 0
    padding: 16px 14px 26px
  keypad-key:
    radius: 8px
    padding: 12px 0
    glyph-color: '{colors.cream-primary}'
    press-travel: 1.5px
  done-button:
    background: '{colors.brass-plate}'
    foreground: '{colors.ink-on-brass}'
    radius: '{rounded.sm}'
    padding: 14px 0
  dashed-add-control:
    radius: '{rounded.lg}'
    border: '1.5px dashed rgba(212,190,130,.2)'
    padding: 13px
    foreground: 'rgba(238,228,200,.55)'
  scrollbar:
    thumb: 'linear-gradient(90deg,#b89a55,#6e5926)'
    thumb-hover: 'linear-gradient(90deg,#cfb069,#7d6630)'
    radius: '{rounded.xs}'
    thin: 'scrollbar-width: thin; scrollbar-color: #8a7136 transparent'
---

## Brand & Style

currency is a pocket instrument, not an app screen: a dark-green leather case with machined brass fittings, phosphor-lit readouts, and coins for icons. Every surface pretends to be a material — leather grain, brushed brass, recessed glass — and every material is built procedurally in CSS gradients. No bitmap textures, no icon fonts, no SVG ornament.

The discipline is skeuomorphism without bloat. Each texture earns its place by communicating affordance: raised = tappable, recessed = readout, brass = action, coin = currency. Anything decorative that adds visual noise without adding affordance is out. Dark theme only — there is no light mode.

Source design: `imports/Currency Exchange.dc.html`, distilled in `.working/design-source-extract.md` — every "the source" mention in this file resolves there. **The spines win on conflict**; recipes here are already reconciled. Recipes are reference-CSS: architecture maps them to the chosen UI toolkit's brush/shadow primitives. (`imports/uploads/*.png` and the two Dubba Dubba NF fonts are dropped candidates, reference-only.)

Corrected visual references (fonts swapped, nav removed, rate-date block, contrast-fixed values): `mockups/main-screen-updated.html` (main screen, keypad up) and `mockups/add-currency-sheet-updated.html` (sheet risen over scrim, starred-row state). These supersede the `imports/` screenshots wherever they disagree.

## Colors

Three material families and one phosphor accent:

- **Greens** are the structure, dark to light by elevation: `{colors.page-bg}` page, `{colors.screen-leather}` leather ground, `{colors.well}` recessed readouts, `{colors.panel}` converter card, `{colors.row}` list cards, `{colors.sheet}` keypad sheet, `{colors.key-hi}→{colors.key-lo}` key faces. Green never carries meaning — only depth.
- **Brass** is action and identity: `{colors.brass-plate}` for plates and buttons, `{colors.brass-active}` for the starred star, coin ramps (`coin-rim-*`, `coin-face-*`, `swap-face-*`) for every circular element. `{colors.stitch-brass}` at .18–.24 alpha draws all dashed stitching and dividers.
- **Copper** (`{colors.selected-copper}`) appears exactly once: the ring + glow on the selected (Quote-highlighted) favourite row. It is the only saturated state color in the app.
- **Phosphor** (`{colors.phosphor}`, `{colors.phosphor-alt}` for THEY GET) is instrument-display text inside recessed wells only, with glow `rgba(185,225,135,.35)` (`.3` for phosphor-alt). Label tier `rgba(205,228,170,.62)` (`.58` for the in-well rate line), placeholder `.58`.
- **Cream** is text on green: `{colors.cream-primary}` codes and key glyphs, `{colors.cream-value}` row values, secondary tier at `rgba(236,223,194,.6)` (the alpha floor on greens — see Contrast) and labels `rgba(238,228,200,.62/.55)`.
- **Ink** (`{colors.ink-on-brass}`, `{colors.ink-on-coin}`) is the only text on brass — always embossed (see Typography).
- **Deltas**: `{colors.delta-positive}` / `{colors.delta-negative}` — muted moss and clay, never traffic-light red/green.

Avoid: pure white, pure black, any blue, saturated status colors, and phosphor text outside recessed wells.

### Contrast

Ratios are computed WCAG relative-luminance contrast; alpha tiers are composited onto their real backgrounds first. **Contract: composited text ≥ 4.5:1 (AA); non-text state indicators ≥ 3:1 (WCAG 1.4.11). `{colors.brass-plate}` may not lighten past `#93803f` while `{colors.ink-on-brass}` is the foreground; `.6` is the floor alpha for cream on greens and `.58` for phosphor tiers in wells — add hierarchy via size/tracking, never by pushing alpha lower.**

| Pair | Ratio | AA |
|---|---|---|
| `{colors.phosphor}` on `{colors.well}` | 11.95 | Pass |
| `{colors.phosphor-alt}` on well | 12.62 | Pass |
| phosphor label `.62` on well | 5.44 | Pass |
| in-well rate line `.58` on well | 4.93 | Pass |
| search placeholder `.58` on well | 4.93 | Pass |
| `{colors.cream-primary}` on row / leather / key-mid | 11.15 / 11.82 / 9.86 | Pass |
| `{colors.cream-value}` on row | 11.76 | Pass |
| cream `.6` (names, rate lines, sub-codes) on row | 5.01 | Pass |
| section label `.62` on leather | 5.63 | Pass |
| TAP TO CONVERT hint `.62` on leather | 5.63 | Pass |
| dashed-add foreground `.55` on leather | 4.71 | Pass |
| rate-date `.72` on its recess | 7.11 | Pass |
| `{colors.ink-on-brass}` on `{colors.brass-plate}` (title, tagline, DONE, +) | 4.86 | Pass |
| `{colors.delta-positive}` / `{colors.delta-negative}` on row | 8.46 / 6.61 | Pass |
| starred ★ `{colors.brass-active}` on star recess | 5.94 | Pass (non-text) |
| unstarred ☆ `.5` on star recess | 3.91 | Pass (non-text, ≥ 3:1) |
| `{colors.selected-copper}` ring `.85` on leather | 3.88 | Pass (non-text) |

Review fixes applied (old → new): search placeholder alpha `.4` → `.58` (3.07 → 4.93); cream secondary tier `.55` → `.6` on rows (4.46 → 5.01); unstarred star `.28` → `.5` (2.19 → 3.91); TAP TO CONVERT hint `.52` → `.62` (4.39 → 5.63); header tagline `rgba(23,16,3,.85)` → full-opacity `{colors.ink-on-brass}` (4.09 → 4.86 — the title/tagline tier now rides the 17px/10px size step, not alpha). No AA-large exceptions are claimed: every text role in the app is under 18pt.

Keypad key faces sit at 1.10:1 against `{colors.sheet}` by design — acceptable under 1.4.11 because the 9.86:1 glyphs identify each key — but the key drop shadow (`0 3px 4px rgba(0,0,0,.55)`) is **load-bearing for key separation** and must not be removed under reduce-motion or performance flags.

## Typography

Two faces, both bundled local OTFs (provisional pairing — revisit after first build):

- **Breamcatcher** (`imports/fonts/Breamcatcher-Rg.otf`) — every numeral: amounts, rates, deltas, row values, keypad digits. Replaces the source's Share Tech Mono. Single cut, weight 400. [ASSUMPTION] Breamcatcher is not monospaced; tabular figures are **required** if the font carries them, otherwise accept proportional digits and verify readout jitter while typing. **12sp floor on every numeral role** — `numeric-meta` and the in-well rate line sit at 12px for this reason; nothing numeric renders below 12sp. Specimen gate before build: render `0123456789.,` at 12sp on `{colors.row}` and confirm 0/8/9/6/3 are distinguishable at arm's length — if the gate fails, numerals below 14sp fall back to a legible numeric face (system sans-mono is acceptable inside wells). [ASSUMPTION: fallback face]
- **Park Lane NF** (`imports/fonts/ParkLaneNF.otf`) — everything else: brand plate, taglines, labels, currency codes and names, buttons, search. Replaces the source's Oswald. Single cut, weight 400. **10sp floor on every role** — `rate-date` and the row sub-code sit at 10px for this reason; the specimen review must also verify I/1, O/0, E/F distinguishability at the small sizes.

**Units:** every px value in this spec is `sp` on Android for type roles and `dp` for chrome (padding, radii, control sizes), measured at font scale 1.0. Type respects system font scale up to 200%; scaling behavior (growth, shrink floors, wrapping) is contracted in EXPERIENCE.md → Accessibility Floor.

The size / tracking / case structure is inherited from the source verbatim (see frontmatter roles). Adaptations for the new faces:

- Source weights 300/500/600 collapse to each face's single cut; hierarchy moves entirely to size, tracking, and opacity. [ASSUMPTION]
- Tracking values (.06em–.2em) are carried over from Oswald as starting points; Park Lane NF is a wide deco face and may need looser sizes or tighter tracking after specimen review. [ASSUMPTION]
- All labels, codes, and titles are uppercase (authored literally in the source; treat as `text-transform: uppercase`).
- Line-height is 1 everywhere except the search input (1.3) — dense and machined.
- Coin currency symbols (€, £, ¥, zł, R$…) set in Park Lane NF where the font carries them; **₣ and ₹ are verified absent from the chosen OTFs** — these (and any other uncovered symbol) render as drawn vector glyphs or a per-glyph system-sans fallback in `{colors.ink-on-coin}`. [ASSUMPTION: fallback face] Control glyphs (`⇅`, `⌫`, `★`/`☆`, `+`, `‹`) are always **drawn vector icons**, never assumed font glyphs.

Text is never flat. On green surfaces it is engraved: `text-shadow: 0 1px 1px rgba(0,0,0,.5–.8)`. On brass it is embossed ink: dark text + `text-shadow: 0 1px 0 rgba(255,240,190,.22–.28)`.

> **[RESOLVED 2026-08-11] Font licensing.** Park Lane NF is cleared for app embedding — 1001fonts distributes it under the FFC license, which permits embedding in mobile apps provided the app does not redistribute the typeface (license evidence to be archived in-repo). Breamcatcher's free Typodermic Desktop EULA excludes app embedding — the MyFonts Application License purchase is release gate 4 (AD-10): a ship gate, not a build blocker. The pairing itself stays provisional pending the specimen gate: `mockups/font-specimen.html`.

## Layout & Spacing

Single column, 14px side gutter everywhere (`{spacing.gutter}`). Observed scale: 2 / 4 / 6 / 8 / 10 / 12 / 14 with core steps 6–14; occasional 9, 11, 13, 16, 18, 22, 26 where the source demands them.

- Header plate: margin `6px 14px 0`, padding `15px 18px`.
- Converter panel: margin and padding `14px`; wells and rows pad `12px 14px` (search rows `11px 14px`).
- Gaps: list rows 10px (`{spacing.list-gap}`); well↔swap 12px; row internals 13px; keypad grid 9px (`{spacing.keypad-gap}`); label→value 8px; code→rate-line 6px.
- Converter is a flex row: well `flex:1` + 54px swap coin. Keypad is a 3-column grid. Rows are flex with a `flex:1; min-width:0` middle column.
- **No bottom nav in v1.** The source's RATES/ALERTS/WALLET tab bar, its fade gradient, and the 86px list clearance are dropped; favourites list bottom padding becomes `{spacing.safe-bottom}` plus the Android system inset. [ASSUMPTION]
- Status bar is the Android system bar — keep it translucent over the leather with cream-tinted icons; do not recreate the mock's 9:41/LTE bar. [ASSUMPTION]

## Elevation & Depth

Depth is physical, not tonal: everything is either **raised** (cards, keys, coins, plates — top bevel highlight + drop shadow) or **recessed** (wells, star, rate-date block — inset shadow + bottom glint). One light source, top-left, always: radial highlights sit at `circle at ~36% 30%`, top bevels are light (`rgba(230,242,220,.07–.14)` on greens, `rgba(255,240,190,.22–.28)` on brass), bottom bevels are dark (`rgba(0,0,0,.4–.7)`).

Signature recipes (lift verbatim):

**Leather ground** — base `{colors.screen-leather}`:

```css
background-image:
 radial-gradient(130% 85% at 50% -10%, rgba(214,235,210,.06) 0%, transparent 55%),
 radial-gradient(55% 24% at 26% 38%, rgba(0,0,0,.18), transparent 70%),
 radial-gradient(48% 20% at 78% 60%, rgba(0,0,0,.16), transparent 70%),
 radial-gradient(60% 26% at 40% 82%, rgba(0,0,0,.14), transparent 72%),
 repeating-radial-gradient(circle at 22% 28%, rgba(255,255,255,.02) 0 1px, transparent 1px 4px),
 repeating-radial-gradient(circle at 74% 66%, rgba(0,0,0,.1) 0 2px, transparent 2px 5px),
 repeating-linear-gradient(23deg, rgba(225,245,220,.035) 0 1px, rgba(0,0,0,.09) 1px 2px, transparent 2px 8px),
 repeating-linear-gradient(-34deg, rgba(0,0,0,.11) 0 1.5px, rgba(225,245,220,.028) 1.5px 2.5px, transparent 2.5px 12px),
 repeating-linear-gradient(64deg, rgba(0,0,0,.07) 0 2px, transparent 2px 19px);
box-shadow: 0 0 0 1px rgba(0,0,0,.9) inset, 0 2px 1px rgba(225,245,220,.05) inset, 0 24px 50px rgba(0,0,0,.55) inset;
```

Stitching around the screen edge: `inset: 7px; border: 1.5px dashed rgba(212,190,130,.18); border-radius: 36px`.

**Brass plate** — base `{colors.brass-plate}`:

```css
background-image:
 linear-gradient(180deg, rgba(255,236,180,.28) 0%, rgba(255,236,180,.05) 20%, rgba(40,30,6,.22) 54%, rgba(240,220,160,.08) 78%, rgba(22,15,2,.38) 100%),
 radial-gradient(95% 130% at 15% -5%, rgba(38,58,42,.32), transparent 55%),
 radial-gradient(80% 110% at 88% 105%, rgba(32,50,36,.3), transparent 58%),
 repeating-radial-gradient(circle at 62% 38%, rgba(30,20,2,.05) 0 3px, transparent 3px 9px), /* hammered dots — header plates only */
 repeating-linear-gradient(90deg, rgba(255,255,255,.035) 0 1px, transparent 1px 2px, rgba(0,0,0,.04) 2px 3px, transparent 3px 4px);
box-shadow: 0 1px 0 rgba(255,240,190,.28) inset, 0 -1px 0 rgba(20,14,2,.6) inset, 0 1px 2px rgba(0,0,0,.55), 0 7px 16px rgba(0,0,0,.45);
```

Brass variants: **DONE button** = same recipe minus the hammered-dot layer, drop shadow reduced to `0 5px 12px rgba(0,0,0,.4)`; **+ button** = minus dots, drop `0 1px 2px rgba(0,0,0,.5)` only.

**Raised green card** (rows): top-lit gradient `rgba(255,255,255,.07) → .01 42% → rgba(0,0,0,.18)` + 90° micro-brush; `box-shadow: 0 1px 0 rgba(230,242,220,.09) inset, 0 -1px 0 rgba(0,0,0,.45) inset, 0 1px 1px rgba(0,0,0,.6), 0 5px 9px -3px rgba(0,0,0,.5)`.

**Converter panel (hero card)** — base `{colors.panel}`; its own deeper elevation, not the row recipe: gradient `linear-gradient(180deg, rgba(255,255,255,.05), rgba(255,255,255,0) 18%, rgba(0,0,0,.22) 100%)` + 90° micro-brush; `box-shadow: 0 1px 0 rgba(230,242,220,.08) inset, 0 -1px 0 rgba(0,0,0,.55) inset, 0 2px 3px rgba(0,0,0,.5), 0 10px 20px rgba(0,0,0,.35)` — the softest, widest ambient drop in the app; the panel reads visibly higher than the rows.

**Recessed well**: `linear-gradient(178deg, rgba(210,240,170,.05), rgba(0,0,0,.18) 70%)` + 1px/3px scanlines; `box-shadow: 0 2px 4px rgba(0,0,0,.7) inset, 0 0 0 1px rgba(0,0,0,.6), 0 1px 0 rgba(230,242,220,.07)`; glass glare overlay `linear-gradient(115deg, rgba(255,255,255,.09), rgba(255,255,255,.025) 14%, transparent 32%)`.

**Press = travel.** Every pressable element (keys, DONE, swap, +, star) depresses `translateY(1.5px)` while held. Raised elements flatten: keys and DONE swap to `box-shadow: 0 2px 5px rgba(0,0,0,.6) inset`; swap and + drop their outer drop shadow to `0 1px 1px rgba(0,0,0,.5)`, keeping bevels. The star is already a recess, so it deepens instead of flattening: inset strengthens to `0 2px 3px rgba(0,0,0,.7) inset`. [ASSUMPTION: source defines press only for keys/DONE; swap/+/star values extrapolated from the key recipe.] Motion timing and behavior live in EXPERIENCE.md; the signature easing is `cubic-bezier(.3,.9,.35,1)`.

## Shapes

The radius encodes material: **brass is squarer than leather-green.**

- 2px — dashes, dividers (`{rounded.xs}`)
- 3px — rate-date block, sheet handle
- 4px — all brass plates and buttons (`{rounded.sm}`)
- 6px — star button; 7px — recessed wells (`{rounded.md}`); 8px — keypad keys
- 9px — list rows and dashed controls (`{rounded.lg}`)
- 14px — converter panel (`{rounded.xl}`); 20px top — keypad sheet (`{rounded.2xl}`)
- 50% — coins, swap, back, rivets (`{rounded.full}`). **Everything circular is a coin** — reeded rim + struck face; no plain flat circles.

## Components

Visual specs only — behavior lives in EXPERIENCE.md.

- **Header plate** — brass plate recipe, `{rounded.sm}`, margin `6px 14px 0`, pad `15px 18px`; 5px machined edge strips top + bottom (`linear-gradient(180deg, rgba(46,34,10,.5) 0 1px, rgba(255,242,198,.2) 1px 2px, transparent 2px 3px, rgba(46,34,10,.5) 3px 4px, rgba(255,242,198,.2) 4px 5px)`); 8px corner rivets, 9px inset from each corner — `repeating-conic-gradient(rgba(255,240,200,.18) 0deg 20deg, rgba(12,8,1,.4) 20deg 40deg)` over `radial-gradient(circle at 36% 30%, #bfa562, #5c4a1c 60%, #332608)`, bg `#5e5028`, `box-shadow: 0 1px 1px rgba(0,0,0,.5), 0 0 0 1px rgba(20,14,2,.4), 0 1px 1px rgba(255,244,200,.2) inset` — plus an 11px center screw `radial-gradient(circle at 36% 30%, #c9ae6c, #5c4a1c 62%, #2c2106)`, `box-shadow: 0 1px 2px rgba(0,0,0,.45), 0 0 0 1px rgba(30,22,6,.5), 0 1px 1px rgba(255,244,200,.25) inset`. Rivets use 20°/40° conic facets and their own ramps — not the coin's 2.5°/5° reeding. Left: brand title `{typography.brand-title}` in `{colors.ink-on-brass}` embossed, tagline `{typography.tagline}` in full-opacity `{colors.ink-on-brass}` below (see Contrast). Tagline copy: **"DAILY MID-MARKET RATES"** — must not say LIVE. [ASSUMPTION on exact wording] Right: rate-date block.
- **Rate-date block** — replaces the source's LIVE badge; same pressed recess: `linear-gradient(180deg,#131a15,#1d2620 85%,#242e26)`, r3, pad `8px 11px`, `box-shadow: 0 1px 2px rgba(0,0,0,.65) inset, 0 -1px 2px rgba(0,0,0,.4) inset, 0 1px 0 rgba(255,240,200,.25)`. Two stacked lines, right-aligned in the header: top = rate date day + month ("24 JUN") in `{typography.rate-date}`; bottom = year, same face, at the 10sp Park Lane floor with tracking tuned so its rendered width matches the top line [ASSUMPTION]. Both `rgba(238,230,204,.72)`, engraved. No LED dot — the pulsing LED and its greens are dropped with the LIVE concept.
- **Converter panel** — hero-card recipe (see Elevation & Depth — not the row recipe), `{colors.panel}`, `{rounded.xl}`, margin/pad `14px`; contains the two wells and the swap coin.
- **Amount wells (YOU SEND / THEY GET)** — recessed well recipe, `{rounded.md}`, pad `12px 14px`, glass glare on top. Top line: label `{typography.well-label}` at `rgba(205,228,170,.62)` left; unit code or rate line right — the THEY GET rate line ("1 EUR = 0.85 GBP") is numeric content, so Breamcatcher, 12px (numeral floor), .16em, at `rgba(205,228,170,.58)` [ASSUMPTION: face — the source set it in the mono face]. 8px below: symbol 17px at .75 opacity + amount `{typography.amount-display}` in `{colors.phosphor}` with glow `0 0 6px rgba(185,225,135,.35)` (THEY GET uses `{colors.phosphor-alt}`, glow alpha `.3`) [ASSUMPTION: the 6px blur radius — the source gives glow color only]; optional unit code 12px at .62 right.
- **Swap button** — 54px coin: reeded rim `repeating-conic-gradient(rgba(255,240,200,.16) 0deg 3deg, rgba(16,10,1,.34) 3deg 6deg)` over `radial-gradient(circle at 66% 74%, rgba(38,58,42,.38), transparent 60%)` (green environmental reflection — every coin rim carries it) over `radial-gradient(circle at 38% 30%, #94793d, #5c4a1c 55%, #332608)`, bg `#5e5028`; 38px raised inner disc `radial-gradient(circle at 36% 28%, {colors.swap-face-hi}, {colors.swap-face-mid} 58%, {colors.swap-face-lo})` with `box-shadow: 0 1px 2px rgba(0,0,0,.5), 0 1px 1px rgba(255,244,205,.25) inset, 0 -1px 2px rgba(0,0,0,.4) inset`; `⇅` glyph 15px in `{colors.ink-on-coin}` embossed.
- **Coin icon (signature recipe)** — two nested circles, light always top-left:
  - *Rim (reeded edge)*: `repeating-conic-gradient(rgba(255,240,200,.16) 0deg 2.5deg, rgba(16,10,1,.34) 2.5deg 5deg)` over `radial-gradient(circle at 66% 74%, rgba(38,58,42,.38), transparent 60%)` over `radial-gradient(circle at 38% 30%, {colors.coin-rim-hi}, {colors.coin-rim-mid} 56%, {colors.coin-rim-lo})`; bg `#6a5a2e`; `box-shadow: 0 2px 3px rgba(0,0,0,.55), 0 1px 1px rgba(255,244,205,.22) inset, 0 -1px 2px rgba(0,0,0,.4) inset`.
  - *Face (struck, recessed)*: `radial-gradient(circle at 36% 28%, {colors.coin-face-hi}, {colors.coin-face-mid} 60%, {colors.coin-face-lo})`; `box-shadow: 0 1px 2px rgba(0,0,0,.5) inset, 0 -1px 1px rgba(255,244,200,.15) inset, 0 1px 0 rgba(255,244,200,.13)`; symbol 17px (row) / 14px (search) in `{colors.ink-on-coin}` embossed.
  - Sizes outer/inner: row 46/36, search 40/31, swap-back rim variant 54/38 and 36/26 (3°/6° reeding, raised face).
- **Favourites row** — raised card `{colors.row}`, `{rounded.lg}`, pad `12px 14px`, gap 13px: 46px coin · code `{typography.currency-code}` in `{colors.cream-primary}` over name `{typography.currency-name}` at `rgba(236,223,194,.6)`, 6px below delta + rate line `{typography.numeric-meta}` (delta in `{colors.delta-positive}`/`{colors.delta-negative}`, rate at `rgba(236,223,194,.6)`) · right: value `{typography.row-value}` in `{colors.cream-value}` over sub-code 10px Park Lane NF, .14em tracking, at `rgba(236,223,194,.6)` · star button. **Base row shows no % change indicator** — rate line only. **Selected (Quote-highlight) state**: copper ring overlay `0 0 0 1.5px rgba(198,128,62,.85), 0 0 10px rgba(198,128,62,.25)` — the app's only saturated highlight. **Dragged (reorder) state**: the picked-up row lifts — `scale(1.02)` with a `.4deg` tilt, hero-panel-class ambient drop `0 2px 3px rgba(0,0,0,.5), 0 12px 24px rgba(0,0,0,.45)`, bevels and opacity unchanged; neighbors keep the resting recipe. [ASSUMPTION: scale/tilt/shadow values extrapolated from the converter panel's elevation]
- **Star button** — 28×28, r6, pressed recess `linear-gradient(180deg,#161d18,#212a23 85%,#28322a)`, `box-shadow: 0 1px 2px rgba(0,0,0,.6) inset, 0 1px 0 rgba(230,242,220,.1)`; starred = filled ★ 13px in `{colors.brass-active}`; unstarred = outline ☆ 13px at `rgba(236,223,194,.5)` — shape redundant with color so state never rides opacity alone [ASSUMPTION: outline glyph].
- **Add-currency sheet** — full-screen leather surface (leather recipe, top-sheen + grain layers only; box-shadow drops the `0 2px 1px rgba(225,245,220,.05) inset` highlight) sliding up over a scrim `rgba(4,8,5,.55)` fading `opacity .25s ease` — **the app's only scrim**. Brass header bar r4 pad `11px 14px` (header-plate recipe with padding overriding the plate's `15px 18px`; a 44px system-inset spacer sits above instead of the 6px top margin): 36px coin back button (`‹` 15px), centered title 15px `{typography.button}`-tracked in `{colors.ink-on-brass}`, 8px rivet dot (center-screw ramp — see Header plate) balancing right; search field below; results list pad `12px 14px 26px`, gap 10px, rows per favourites-row recipe at pad `11px 14px` with 40/31 coin, code 14px / name 11px, rate line vs the current Base ("1 EUR = 1.09 USD") in `{typography.numeric-meta}` at `rgba(236,223,194,.6)`, and a + button right. **Starred state** (already-a-Favourite rows, and the + → star swap on add): the + button is replaced in place by the star-button recipe, centered in the same 30×30 slot — no row reflow. [ASSUMPTION: state invented by the spines; the source shows + buttons only.]
- **Search field** — recessed well, `{rounded.md}`, pad `11px 14px`; transparent input in `{typography.search-input}`, `{colors.phosphor}` text, placeholder "TYPE CODE OR NAME…" at `rgba(205,228,170,.58)`; glass glare overlay.
- **+ button** — 30×30, `{rounded.sm}`, brass plate recipe (+ variant — see Elevation & Depth); `+` glyph 16px `{colors.ink-on-brass}` embossed.
- **Keypad** — bottom sheet `{colors.sheet}` r `20px 20px 0 0`, pad `16px 14px 26px`, surface `linear-gradient(180deg, rgba(255,255,255,.05), rgba(0,0,0,.12))` + vertical micro-brush, `box-shadow: 0 1px 0 rgba(230,242,220,.12) inset, 0 -18px 40px rgba(0,0,0,.65)`. **No scrim** — decision and rationale live in EXPERIENCE.md (Information Architecture). 44×5 handle r3 `linear-gradient(180deg,#3d473f,#1c231d)`; recessed readout well (amount `{typography.sheet-amount}` / symbol 15px / code 11px, phosphor); 3-column grid gap 9px of keys: r8, pad `12px 0`, face `linear-gradient(180deg,{colors.key-hi},{colors.key-mid} 55%,{colors.key-lo})`, `box-shadow: 0 1px 0 rgba(230,242,220,.14) inset, 0 -2px 3px rgba(0,0,0,.45) inset, 0 3px 4px rgba(0,0,0,.55)`, glyphs `{typography.keypad-key}` in `{colors.cream-primary}` engraved (`⌫` for delete). **Pressed**: the press-travel recipe in Elevation & Depth. DONE = brass plate r4 pad `14px 0` (DONE variant — see Elevation & Depth), `{typography.button}` embossed ink.
- **Dashed + ADD CURRENCY control** — `{rounded.lg}`, `border: 1.5px dashed rgba(212,190,130,.2)`, pad `13px`, centered "+ ADD CURRENCY" in `{typography.add-control}` at `rgba(238,228,200,.55)`. Same recipe for the NO MATCHES FOUND empty state (pad `22px`).
- **Section header (FAVOURITES)** — label `{typography.section-label}` at `rgba(238,228,200,.62)` · dashed brass divider (`repeating-linear-gradient(90deg, rgba(212,190,130,.24) 0 6px, transparent 6px 12px)`, 2px tall, r2) · "TAP TO CONVERT" hint 10px .12em at `.62`; pad `2px 22px 8px`.
- **Scrollbar (brass)** — both scrollable surfaces (Favourites list, Add Currency results) style their scroll indicators in brass, never default Material chrome: thumb `linear-gradient(90deg,#b89a55,#6e5926)`, hover/drag `linear-gradient(90deg,#cfb069,#7d6630)`, `{rounded.xs}`; thin form `scrollbar-width: thin; scrollbar-color: #8a7136 transparent`. On Android this maps to the scrollbar-indicator treatment (see `{components.scrollbar}`).

## Do's and Don'ts

| Do | Don't |
|---|---|
| Build every texture procedurally in CSS gradients (leather, brass, reeded coins, scanlines) | Ship bitmap textures, photos of leather, or SVG ornament |
| Keep brass squarer (3–4px) than green surfaces (7–14px) | Round brass plates or sharpen green cards |
| Keep one top-left light source — radial highlights at `circle at ~36% 30%`, light top bevels, dark bottom bevels | Mix highlight directions or drop shadows that imply a second light |
| Emboss ink-on-brass (`#171003` + `0 1px 0 rgba(255,240,190,.28)`); engrave light-on-green (`0 1px 1px rgba(0,0,0,.5–.8)`) | Set flat, unshadowed text on any material |
| Make every circle a coin: reeded conic rim + struck radial face | Draw plain flat circles or generic icon buttons |
| Breamcatcher for numerals only; Park Lane NF for all words | Mix faces within a role, or add a third typeface |
| Reserve copper (`{colors.selected-copper}`) for the selected/Quote row — one highlight per screen | Reuse copper for hovers, badges, or chrome |
| Let texture communicate affordance: raised = tappable, recessed = readout | Add decorative chrome, badges, or layers that carry no affordance — visual noise is bloat |
| Show data freshness as the rate-date block (day+month / year) | Say "LIVE", pulse LEDs, or imply realtime anywhere |
| Mute deltas to moss/clay (`{colors.delta-positive}`/`{colors.delta-negative}`); omit delta on the Base row | Use traffic-light red/green or put a % change on the Base row |
