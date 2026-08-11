# Design-Source Extract — "Currency Exchange" (brass & leather skeuomorphic dark)

Source: `imports/Currency Exchange.dc.html` (Claude design-tool export, all styles inline; textures are 100% CSS gradients — no image assets referenced).
Sibling assets: `imports/uploads/` PNGs (`pasted-1786387956805-0.png`, `pasted-1786389728061-0.png`, `pasted-1786389756960-0.png`, `Screenshot 2026-08-10 at 21.08.50.png`) and `imports/*.png` screenshots are reference images only — **not referenced by any CSS**. `imports/fonts/` (Breamcatcher-Rg.otf, DubbaDubbaNf-9B62.ttf, Dubbadubbaa-lP9q.ttf, ParkLaneNF.otf) is likewise **not referenced** — the HTML loads Google Fonts.

Device frame: 390×844 phone, bezel radius 52px / screen radius 42px. Everything below is the in-screen design language.

---

## 1. Colors

### 1.1 Backgrounds (greens, dark → light)
| Token idea | Value | Used on |
|---|---|---|
| page-bg | `#0c110e` | page body; darkest stop `#070a08`, light stop `#232d26` (page radial) |
| screen-leather | `#1b2620` | main screen + search screen base (leather texture on top) |
| well / display inset | `#18211a` | amount displays (YOU SEND / THEY GET), sheet readout, search input field |
| panel / converter card | `#202824` | converter panel container |
| row / card | `#222a25` | favourite rows, search result rows |
| sheet | `#242c26` | keypad bottom sheet |
| nav-tab | `#2b342e` | bottom nav buttons |
| key-face | `#3c463f → #2b332c 55% → #242b25` (linear 180deg) | keypad keys |
| badge-recess | `linear-gradient(180deg,#131a15,#1d2620 85%,#242e26)` | LIVE status badge |
| star-recess | `linear-gradient(180deg,#161d18,#212a23 85%,#28322a)` | star button |
| handle | `linear-gradient(180deg,#3d473f,#1c231d)` | sheet grab handle |
| bezel | base `#262a27`; `linear-gradient(160deg,#454b46 0%,#1f2320 26%,#333833 55%,#171a18 82%,#292d2a 100%)` | phone bezel |
| scrim | `rgba(4,8,5,.55)` | keypad overlay scrim |
| nav-fade | `linear-gradient(180deg,rgba(15,22,17,0),rgba(15,22,17,.94) 40%)` | bottom nav backdrop |

### 1.2 Brass / gold accents
| Token idea | Value | Used on |
|---|---|---|
| brass-plate | base `#93803f` (+ gradient recipe, §5) | header plate, DONE button, search header, + add button |
| brass-link | `#c9a45c`, hover `#e0bd76` | anchors |
| brass-active | `#d09a55` | active nav tab text, starred star |
| brass-scrollbar | `linear-gradient(90deg,#b89a55,#6e5926)`, hover `(90deg,#cfb069,#7d6630)`; Firefox `scrollbar-color:#8a7136 transparent` | scrollbars |
| coin-rim (row 46px) | radial `#a78c48 → #66521f 56% → #332708`, bg `#6a5a2e` | coin outer ring |
| coin-face (row 36px) | radial `#b99e5c → #7a6229 60% → #443310` | coin inner disc |
| coin-rim (swap/back) | radial `#94793d → #5c4a1c 55% → #332608`, bg `#5e5028` | swap button, back button outer |
| coin-face (swap/back) | radial `#bfa562 → #7d642c 58% → #42330f` | swap/back inner disc |
| rivet | radial `#bfa562 → #5c4a1c 60% → #332608`, bg `#5e5028` | 8px corner rivets |
| rivet-center | radial `#c9ae6c → #5c4a1c 62% → #2c2106` | 11px center rivet; search-header 8px dot |
| stitch / dashed | `rgba(212,190,130,.18)` (screen stitch), `.2` (add-currency / no-matches dashed), `.24` (section divider dashes) | dashed borders & divider |
| selected-ring | `rgba(198,128,62,.85)` ring + `rgba(198,128,62,.25)` glow | selected favourite row (copper-orange) |

### 1.3 Text tiers
| Tier | Value | Used on |
|---|---|---|
| phosphor (display) | `#cfe3a6` + glow `rgba(185,225,135,.35)` | YOU SEND amount, sheet amount, search input |
| phosphor-alt | `#d6e8b2` + glow `rgba(185,225,135,.3)` | THEY GET amount |
| phosphor-label | `rgba(205,228,170,.62)` / `.58` | well labels (YOU SEND / THEY GET / rate line in well) |
| phosphor-placeholder | `rgba(205,228,170,.4)` | input placeholder |
| cream-primary | `#ecdfc2` | currency codes, keypad key glyphs |
| cream-value | `#f0e5cb` | row converted value |
| cream-secondary | `rgba(236,223,194,.6)` (names), `.55` (rate line, sub-code), `.62` (inactive nav), `.28` (unstarred star) | list secondary text |
| cream-label | `rgba(238,228,200,.62)` FAVOURITES, `.52` TAP TO CONVERT, `.55` dashed controls; `rgba(238,230,204,.72)` LIVE label; `rgba(236,228,204,.6)` status bar | labels |
| ink-on-brass | `#171003` (titles/buttons), `rgba(23,16,3,.85)` (tagline), `#1c1403` (coin symbols) | text on brass, embossed via `text-shadow:0 1px 0 rgba(255,240,190,.28)` (`.22`/`.25` variants) |

### 1.4 Positive / negative / status
| Role | Value |
|---|---|
| positive delta | `#a8cf9c` |
| negative delta | `#dba08c` |
| LED live dot | radial `#c8f5be → #39b551 55% → #0e5220`; glow `rgba(110,235,130,.55)` / dim `rgba(110,235,130,.25)` |

### 1.5 Recurring shadow inks (borders/bevels)
- Top bevel highlight: `rgba(230,242,220,.07–.14)` inset (greens) / `rgba(255,240,190,.28)`+`rgba(255,244,205,.22–.25)` inset (brass)
- Bottom bevel shade: `rgba(0,0,0,.4–.7)` inset; brass bottom edge `rgba(20,14,2,.6)` inset
- Text engrave shadow (light-on-dark): `text-shadow:0 1px 1px rgba(0,0,0,.5–.8)` everywhere on green surfaces

---

## 2. Typography

### 2.1 Stacks
- Display/labels: `'Oswald',sans-serif` — weights **300, 500, 600** (Google Fonts)
- Numeric/mono: `'Share Tech Mono',monospace` — weight **400** only
- Body fallback: `"Helvetica Neue",Helvetica,sans-serif`
- Import: `https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Oswald:wght@300;500;600&display=swap`
- No `text-transform` used — all-caps is authored literally (treat as `uppercase` for labels/titles/codes).

### 2.2 Per role (`font:` shorthand — weight size/line-height family)
| Role | Spec | Letter-spacing | Color |
|---|---|---|---|
| Header title "EXCHANGE" | 600 17px/1 Oswald | .2em | `#171003` + emboss `0 1px 0 rgba(255,240,190,.28)` |
| Tagline "LIVE MID-MARKET RATES" | 300 10px/1 Oswald | .17em | `rgba(23,16,3,.85)` |
| Status badge label (LIVE) | 500 9.5px/1 Oswald | .14em | `rgba(238,230,204,.72)` |
| Status bar (9:41/LTE) | 500 12px/1 Oswald | .08em | `rgba(236,228,204,.6)` |
| Section label FAVOURITES | 500 10px/1 Oswald | .2em | `rgba(238,228,200,.62)` |
| Section hint TAP TO CONVERT | 300 10px/1 Oswald | .12em | `rgba(238,228,200,.52)` |
| Well label (YOU SEND / rate) | 400 10px/1 Share Tech Mono | .16em | `rgba(205,228,170,.62)` |
| Amount display | 31px/1 Share Tech Mono | .02em | `#cfe3a6` + glow |
| Amount symbol | 17px STM, opacity .75 | — | inherits |
| Amount unit code | 12px STM, opacity .62 | — | inherits |
| Sheet amount / symbol / code | 26px / 15px (.75) / 11px (.62) STM | — | `#cfe3a6` |
| Currency code (row) | 500 15px/1 Oswald | .13em | `#ecdfc2` |
| Currency name (row) | 300 11px/1 Oswald | .06em | `rgba(236,223,194,.6)` |
| Delta % | 400 10.5px/1 Share Tech Mono | — | `#a8cf9c` / `#dba08c` |
| Rate line | 400 10.5px/1 Share Tech Mono | — | `rgba(236,223,194,.55)` |
| Row value | 400 16px/1 Share Tech Mono | — | `#f0e5cb` |
| Row sub-code | 300 9.5px/1 Oswald | .14em | `rgba(236,223,194,.55)` |
| Coin symbol | 600 17px/1 Oswald (row) · 14px (search) · 15px (swap/back) | — | `#1c1403` |
| Search result code / name | 500 14px Oswald .13em / 300 11px Oswald .06em | | as rows |
| Keypad key | 400 21px/1 Share Tech Mono | — | `#ecdfc2` |
| DONE button | 600 12px/1 Oswald | .2em | `#171003` |
| Nav tab | 500 10.5px/1 Oswald | .15em | `#d09a55` active / `rgba(236,223,194,.62)` inactive |
| + ADD CURRENCY / NO MATCHES | 300 11px/1 Oswald | .16em | `rgba(238,228,200,.55)` |
| Search screen title | 600 15px/1 Oswald | .2em | `#171003` |
| Search input | 400 15px/1.3 Share Tech Mono | .08em | `#cfe3a6`; placeholder `rgba(205,228,170,.4)`, text "TYPE CODE OR NAME…" |
| + add button glyph | 600 16px/1 Oswald | — | `#171003` |

Line-height is `1` almost everywhere (dense, machined); input is `1.3`.

---

## 3. Spacing & layout

- Screen side gutter: **14px** (header plate margin `6px 14px 0`; converter panel margin `14px`; list padding `2px 14px 86px`)
- Inner paddings: panel **14px**; wells **12px 14px**; rows **12px 14px** (search rows 11px 14px); header plate **15px 18px**; badge **8px 11px**; nav bar **12px 20px 26px**; sheet **16px 14px 26px**; section header **2px 22px 8px**
- Gaps: list rows **10px**; converter well↔swap **12px**; row internals **13px**; nav tabs **12px**; keypad grid **9px**; section header **10px**; badge dot↔label **9px**
- Vertical rhythm inside cards: label→value **8px**; code→rate line **6px**
- Bottom safe area: list bottom padding **86px** clears absolute nav (nav bottom pad 26px)
- Fixed sizes: swap button **54px** (inner 38px); row coin **46px** (inner 36px); search coin **40px** (inner 31px); back button **36px** (inner 26px); star button **28×28**; + button **30×30**; nav tab height = 11px pad × 2 + 10.5px text; handle **44×5**; rivets **8px**, center rivet **11px**; LED **7px**; keypad keys pad **12px 0**; DONE pad **14px 0**
- Layout: single column; converter = flex row (well flex:1 + 54px swap); keypad = `grid-template-columns:repeat(3,1fr)`; rows = flex with `flex:1;min-width:0` middle
- Scroll areas: `overflow-y:auto;scrollbar-width:thin;scrollbar-color:#8a7136 transparent`

Spacing scale (observed): **2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 22, 26** — core steps ≈ 6/8/10/12/14.

---

## 4. Shape (border-radius)

| Radius | Components |
|---|---|
| 2px | scrollbar thumb, dashed section divider, battery outline |
| 3px | LIVE badge, sheet handle |
| 4px | brass header plate, DONE button, search header plate, + add button |
| 6px | star button |
| 7px | display wells (amount, sheet readout, search field) |
| 8px | keypad keys, bottom nav tabs |
| 9px | favourite rows, search rows, dashed add-currency / no-matches |
| 14px | converter panel |
| 20px 20px 0 0 | keypad bottom sheet |
| 50% | all coins, swap, back, rivets, LED |
| (frame) 36 / 42 / 52px | stitch inset / screen / bezel |

Signature: brass elements are **squarer** (3–4px) than green surfaces (7–14px). Everything circular is a coin.

---

## 5. Depth & texture (full recipes)

### 5.1 Leather (screen background) — base `#1b2620`
```
background-image:
 radial-gradient(130% 85% at 50% -10%, rgba(214,235,210,.06) 0%, transparent 55%),          /* top sheen */
 radial-gradient(55% 24% at 26% 38%, rgba(0,0,0,.18), transparent 70%),                     /* wear patches */
 radial-gradient(48% 20% at 78% 60%, rgba(0,0,0,.16), transparent 70%),
 radial-gradient(60% 26% at 40% 82%, rgba(0,0,0,.14), transparent 72%),
 repeating-radial-gradient(circle at 22% 28%, rgba(255,255,255,.02) 0 1px, transparent 1px 4px), /* grain */
 repeating-radial-gradient(circle at 74% 66%, rgba(0,0,0,.1) 0 2px, transparent 2px 5px),
 repeating-linear-gradient(23deg, rgba(225,245,220,.035) 0 1px, rgba(0,0,0,.09) 1px 2px, transparent 2px 8px),
 repeating-linear-gradient(-34deg, rgba(0,0,0,.11) 0 1.5px, rgba(225,245,220,.028) 1.5px 2.5px, transparent 2.5px 12px),
 repeating-linear-gradient(64deg, rgba(0,0,0,.07) 0 2px, transparent 2px 19px);
box-shadow: 0 0 0 1px rgba(0,0,0,.9) inset, 0 2px 1px rgba(225,245,220,.05) inset, 0 24px 50px rgba(0,0,0,.55) inset;
```
(Search screen reuses base + top sheen + grain layers — const `LEATHER` in the script — with the same box-shadow minus the 2px highlight.)
Stitching: `inset:7px; border-radius:36px; border:1.5px dashed rgba(212,190,130,.18)`.

### 5.2 Brass plate — base `#93803f`
```
background-image:
 linear-gradient(180deg, rgba(255,236,180,.28) 0%, rgba(255,236,180,.05) 20%, rgba(40,30,6,.22) 54%, rgba(240,220,160,.08) 78%, rgba(22,15,2,.38) 100%),  /* vertical metal sheen */
 radial-gradient(95% 130% at 15% -5%, rgba(38,58,42,.32), transparent 55%),   /* green env. reflections */
 radial-gradient(80% 110% at 88% 105%, rgba(32,50,36,.3), transparent 58%),
 repeating-radial-gradient(circle at 62% 38%, rgba(30,20,2,.05) 0 3px, transparent 3px 9px),  /* header only */
 repeating-linear-gradient(90deg, rgba(255,255,255,.035) 0 1px, transparent 1px 2px, rgba(0,0,0,.04) 2px 3px, transparent 3px 4px); /* brushed */
box-shadow: 0 1px 0 rgba(255,240,190,.28) inset, 0 -1px 0 rgba(20,14,2,.6) inset, 0 1px 2px rgba(0,0,0,.55), 0 7px 16px rgba(0,0,0,.45);
```
(DONE button: same minus dot layer, drop `0 5px 12px rgba(0,0,0,.4)`; + button: `0 1px 2px rgba(0,0,0,.5)` only.)
Machined edge strips (header/search plates), 5px tall at top+bottom: `linear-gradient(180deg, rgba(46,34,10,.5) 0 1px, rgba(255,242,198,.2) 1px 2px, transparent 2px 3px, rgba(46,34,10,.5) 3px 4px, rgba(255,242,198,.2) 4px 5px)`.

### 5.3 Coin construction (signature technique)
Two nested circles:
- **Outer rim (reeded edge):** `repeating-conic-gradient(rgba(255,240,200,.16) 0deg 2.5deg, rgba(16,10,1,.34) 2.5deg 5deg)` over `radial-gradient(circle at 66% 74%, rgba(38,58,42,.38), transparent 60%)` over `radial-gradient(circle at 38% 30%, #a78c48, #66521f 56%, #332708)`; bg `#6a5a2e`; shadow `0 2px 3px rgba(0,0,0,.55), 0 1px 1px rgba(255,244,205,.22) inset, 0 -1px 2px rgba(0,0,0,.4) inset`. (Swap/back rim uses 3deg/6deg steps and `#94793d/#5c4a1c/#332608`, bg `#5e5028`.)
- **Inner face:** `radial-gradient(circle at 36% 28%, #b99e5c, #7a6229 60%, #443310)` (row coins, **struck/recessed**: `0 1px 2px rgba(0,0,0,.5) inset, 0 -1px 1px rgba(255,244,200,.15) inset, 0 1px 0 rgba(255,244,200,.13)`) or `#bfa562/#7d642c/#42330f` (swap/back, **raised**: `0 1px 2px rgba(0,0,0,.5), 0 1px 1px rgba(255,244,205,.25) inset, 0 -1px 2px rgba(0,0,0,.4) inset`); symbol 600 Oswald `#1c1403` + emboss.
- Light source is consistently top-left (`circle at ~36% 30%`).

### 5.4 Rivets (brass plate corners)
8px circles at plate corners (`9px` inset): `repeating-conic-gradient(rgba(255,240,200,.18) 0deg 20deg, rgba(12,8,1,.4) 20deg 40deg), radial-gradient(circle at 36% 30%, #bfa562, #5c4a1c 60%, #332608)`; bg `#5e5028`; `box-shadow: 0 1px 1px rgba(0,0,0,.5), 0 0 0 1px rgba(20,14,2,.4), 0 1px 1px rgba(255,244,200,.2) inset`. Center screw 11px: `radial-gradient(circle at 36% 30%, #c9ae6c, #5c4a1c 62%, #2c2106)`, `0 1px 2px rgba(0,0,0,.45), 0 0 0 1px rgba(30,22,6,.5), 0 1px 1px rgba(255,244,200,.25) inset`.

### 5.5 Raised card (favourite row / nav tab / converter panel)
Row: base `#222a25`; `linear-gradient(180deg, rgba(255,255,255,.07), rgba(255,255,255,.01) 42%, rgba(0,0,0,.18) 100())` + micro-brush `repeating-linear-gradient(90deg, rgba(255,255,255,.02) 0 1px, transparent 1px 2px, rgba(0,0,0,.018) 2px 4px)`;
`box-shadow: 0 1px 0 rgba(230,242,220,.09) inset, 0 -1px 0 rgba(0,0,0,.45) inset, 0 1px 1px rgba(0,0,0,.6), 0 5px 9px -3px rgba(0,0,0,.5)`.
Nav tab: `#2b342e`, gradient `.075/.01 45%/,.18)`; `0 1px 0 rgba(230,242,220,.1) inset, 0 -1px 0 rgba(0,0,0,.45) inset, 0 1px 1px rgba(0,0,0,.6), 0 4px 8px -2px rgba(0,0,0,.5)`.
Converter panel: `#202824`, `linear-gradient(180deg, rgba(255,255,255,.05), rgba(255,255,255,0) 18%, rgba(0,0,0,.22) 100%)` + brush; `0 1px 0 rgba(230,242,220,.08) inset, 0 -1px 0 rgba(0,0,0,.55) inset, 0 2px 3px rgba(0,0,0,.5), 0 10px 20px rgba(0,0,0,.35)`.

### 5.6 Recessed well (displays / input)
Base `#18211a`; `linear-gradient(178deg, rgba(210,240,170,.05), rgba(0,0,0,.18) 70%)` + scanlines `repeating-linear-gradient(180deg, rgba(0,0,0,.09) 0 1px, transparent 1px 3px)`;
`box-shadow: 0 2px 4px rgba(0,0,0,.7) inset, 0 0 0 1px rgba(0,0,0,.6), 0 1px 0 rgba(230,242,220,.07)`.
**Glass glare overlay** (absolute, pointer-events:none): `linear-gradient(115deg, rgba(255,255,255,.09) 0%, rgba(255,255,255,.025) 14%, transparent 32%)` (short form `.08 0% → transparent 30%`).

### 5.7 Pressed recess (badge / star)
LIVE badge: `linear-gradient(180deg,#131a15,#1d2620 85%,#242e26)`; `0 1px 2px rgba(0,0,0,.65) inset, 0 -1px 2px rgba(0,0,0,.4) inset, 0 1px 0 rgba(255,240,200,.25)` (bottom-edge brass glint).
Star button: `linear-gradient(180deg,#161d18,#212a23 85%,#28322a)`; `0 1px 2px rgba(0,0,0,.6) inset, 0 1px 0 rgba(230,242,220,.1)`.

### 5.8 Keypad key (raised, pressable)
`linear-gradient(180deg,#3c463f,#2b332c 55%,#242b25)`; `0 1px 0 rgba(230,242,220,.14) inset, 0 -2px 3px rgba(0,0,0,.45) inset, 0 3px 4px rgba(0,0,0,.55)`.
Active: `transform:translateY(1.5px); box-shadow:0 2px 5px rgba(0,0,0,.6) inset`.

### 5.9 Sheet & selection
Sheet: `#242c26` + `linear-gradient(180deg,rgba(255,255,255,.05),rgba(0,0,0,.12))` + vertical micro-brush; `0 1px 0 rgba(230,242,220,.12) inset, 0 -18px 40px rgba(0,0,0,.65)`.
Selected row ring (overlay span): `box-shadow: 0 0 0 1.5px rgba(198,128,62,.85), 0 0 10px rgba(198,128,62,.25)`.
Page frame drop: bezel `0 60px 90px -30px rgba(0,0,0,.9), 0 1px 0 rgba(255,255,255,.14) inset, 0 -1px 0 rgba(0,0,0,.7) inset, 0 0 0 1px rgba(0,0,0,.6)`.
Page background: `#0c110e` + `radial-gradient(120% 90% at 50% 0%, #232d26 0%, #0c110e 62%, #070a08 100%)` + faint 13deg 1px/3px noise lines. Bezel adds `repeating-linear-gradient(160deg, rgba(255,255,255,.015) 0 1px, transparent 1px 3px)`.

---

## 6. Components (recipes)

- **Header plate**: brass plate (§5.2) r4, margin 6px 14px 0, pad 15px 18px; machined edge strips top/bottom; 4 corner rivets + center screw; left: title 600 17 Oswald .2em `#171003` + tagline 300 10 .17em; right: LIVE badge.
- **LIVE badge**: pressed recess (§5.7) r3, pad 8px 11px, gap 9px; 7px LED dot (radial `#c8f5be→#39b551→#0e5220`) pulsing `led` anim; label 500 9.5 Oswald .14em `rgba(238,230,204,.72)`.
- **Converter panel**: raised card `#202824` r14, margin/pad 14px; contains two wells + swap.
- **Amount wells** (YOU SEND / THEY GET): recessed well (§5.6) r7, pad 12px 14px; top line = STM 10px .16em label left, code/rate right; 8px below = symbol 17px (.75) + amount 31px phosphor + optional unit 12px (.62) right; glass glare overlay.
- **Swap button**: 54px coin, reeded rim 3°/6°, inner 38px raised disc, `⇅` glyph 600 15 Oswald `#1c1403`.
- **Section header**: FAVOURITES label + dashed brass divider (`repeating-linear-gradient(90deg, rgba(212,190,130,.24) 0 6px, transparent 6px 12px)`, 2px tall, r2) + TAP TO CONVERT hint; pad 2px 22px 8px.
- **Favourite row**: raised card (§5.5) r9, pad 12px 14px, gap 13px; 46px coin (struck face, symbol 17px) · code 15/name 11 stack, 6px below delta+rate (STM 10.5) · right value 16 STM `#f0e5cb` over sub-code 9.5 Oswald · 28px star button (★ 13px; `#d09a55` starred / `rgba(236,223,194,.28)` not). Selected: copper ring overlay.
- **Add-currency dashed control**: r9, pad 13px, `border:1.5px dashed rgba(212,190,130,.2)`, centered "+ ADD CURRENCY" 300 11 Oswald .16em. (Same recipe for NO MATCHES FOUND, pad 22px.)
- **Bottom nav**: absolute bottom, pad 12px 20px 26px, gap 12px over nav-fade gradient; 3 equal raised tabs r8, pad 11px 0, label 500 10.5 Oswald .15em; active `#d09a55`, inactive `rgba(236,223,194,.62)`.
- **Keypad sheet**: r20 top, pad 16px 14px 26px, slides up; handle 44×5 r3; readout well; 3-col grid gap 9px of keys (§5.8) r8; DONE = brass plate r4 pad 14px 0.
- **Search screen**: full-screen leather panel slides in from right; 44px top spacer; brass header r4 pad 11px 14px (36px coin back button `‹`, centered title, 8px rivet balance dot); search field = recessed well r7 pad 11px 14px with transparent input (STM 15/1.3 .08em, placeholder "TYPE CODE OR NAME…"); results list pad 12px 14px 26px gap 10px.
- **Search result row**: favourite-row recipe, pad 11px 14px, 40/31px coin, code 14/name 11; right **+ button** 30×30 r4 brass plate, `+` 600 16 Oswald `#171003`.
- **Status bar**: pad 14px 26px 6px, 500 12 Oswald .08em `rgba(236,228,204,.6)`; battery 22×10 r2 outline `rgba(236,228,204,.42)`, fill inset 1.5px `rgba(236,228,204,.58)` r1.

---

## 7. Motion, states, misc

- `@keyframes led`: `0%,100% {opacity:1; box-shadow:0 0 5px 1px rgba(110,235,130,.55), 0 1px 1px rgba(0,0,0,.6) inset}` / `50% {opacity:.55; box-shadow:0 0 2px 0 rgba(110,235,130,.25), 0 1px 1px rgba(0,0,0,.6) inset}`; `animation: led 2.4s ease-in-out infinite`.
- Keypad sheet: `transform .3s cubic-bezier(.3,.9,.35,1)` (translateY 110% ↔ 0); scrim `opacity .25s ease`.
- Search screen: `transform .32s cubic-bezier(.3,.9,.35,1)` (translateX 105% ↔ 0). **Signature easing: `cubic-bezier(.3,.9,.35,1)`** (fast-out, gentle settle).
- Press states (keys, DONE): `transform: translateY(1.5px)` + flattened/inset shadow — physical key travel.
- Hover: links `#c9a45c → #e0bd76`; scrollbar thumb brightens. No other hover states defined.
- Status refresh: label swaps LIVE → "SYNC…" for 900ms.
- All text on green surfaces carries engrave shadow `0 1px 1px rgba(0,0,0,.5–.8)`; all text on brass carries emboss `0 1px 0 rgba(255,240,190,.22–.28)`.
- Numbers formatted `en-US` locale, 2 decimals (0 for JPY/KRW); deltas signed with explicit `+`/`-`.
- No images, SVGs, or external assets in CSS; glyphs used: `⇅` swap, `★` star, `‹` back, `⌫` delete, `+` add.
