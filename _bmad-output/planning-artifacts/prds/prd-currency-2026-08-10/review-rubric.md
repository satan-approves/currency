# PRD Quality Review — currency

Calibration: hobby/solo consumer app, public Google Play release, deliberately minimal two-screen converter. Rigor bar is "tight and implementable," not enterprise-exhaustive. The PRD is chain-top (§0 names UX, architecture, and epics/stories as consumers), so downstream usability was weighted normally, not lightly.

## Overall verdict

This is a strong PRD for its stakes: decisive, product-specific, honest about what it can't measure, and nearly every FR carries a testable consequence. The thesis ("a converter, not a platform") is real and enforced — most visibly by the counter-metric SM-C1, which treats session growth as regression. The main risk is small but load-bearing: the headline cold-start bar is measured against an undefined "mid-range device," and a couple of interaction details (amount entry rules, blocked-unstar behavior) are neither specified nor routed to a downstream phase.

## Decision-readiness — strong

Decisions are stated as decisions, with what was given up named. §4.2: "There is no other navigation in v1 — two screens total, no bottom nav bar (returns only if/when Alerts ships)." §6: "No intraday/'live' rates — daily mid-market is the honest ceiling of free data, and the UI never pretends otherwise." FR-12 confronts a real tension head-on — the design's Base-row change chip is declared "impossible under this definition" with a `[NOTE FOR PM: design update]` rather than smoothed over. The §9 Open Questions are genuinely open (keypad-up layout never designed, provider currency-list overlap unconfirmed) and each is routed to a phase. Deferred decisions (staleness heuristic, locale→currency mapping, stack) are deferred explicitly, with feasibility facts on record in the brief addendum. No findings.

## Substance over theater — strong

No furniture. There is no persona section at all — JTBD (§2.1) plus four UJs do the work, and each UJ is realized by a specific FR (UJ-1→FR-1, UJ-2→FR-4, UJ-3→FR-9/10, UJ-4→FR-6/8). The Vision (§1) could not swap into another converter PRD: "cold-starts in under half a second, works in airplane mode, and never tries to sell anything." NFRs (§5) carry product-specific thresholds, not boilerplate: < 500 ms cold start, ≤ 15 MB (tagged as assumption), 48 dp targets, "Change indicators readable by sign, never by color alone." Even the privacy NFR has a concrete, non-generic bite: "the only network traffic is to the two Rate providers." No findings.

## Strategic coherence — strong

The thesis (minimalist converter vs. bloated platform apps, per the brief) drives everything: FR-1's zero-friction launch, FR-11's refusal to claim "LIVE," §6's "the moment these appear, the thesis is dead," and §7.2's restraint filter ("deferral is not a promise"). SM-C1 is the standout — a counter-metric that names time-in-app as the failure mode, directly guarding the thesis. MVP scope kind is experience/problem-solving and the scope logic matches.

### Findings
- **low** All Success Metrics are builder-seat; the public release has no external signal (§8) — SM-1..3 are measured entirely from Max's device, while "Play feedback" appears only in the section preamble. No-analytics is a thesis constraint, so this may be deliberate, but the PRD ships publicly and never says what external signal (if any) would count. *Fix:* either add one modest external SM (e.g., Play rating floor / absence of bloat-complaints) or state explicitly that external validation is a non-goal for v1.

## Done-ness clarity — strong

Held to the "be unforgiving" bar, this still holds up. Ten of thirteen FRs have explicit testable consequences or self-testing statements: FR-2 bounds latency to "within one frame of input," FR-9's consequences are precise negative tests ("Cache already holds the latest published Rate date → no network request made"), FR-11 specifies the date block down to typography behavior, FR-12 specifies the hidden-rather-than-wrong rule for missing previous-day data. FR-3 has no Consequences block but its one sentence is directly verifiable. The vague-adjective scan comes up nearly clean — "light" footprint in §5 is immediately pinned by the ≤ 15 MB assumption.

### Findings
- **medium** "Mid-range device" is never pinned (FR-1, §5 Cold start, SM-2) — the PRD's first-class constraint ("< 500 ms … on a mid-range Android device") is unfalsifiable without a reference device, and SM-2 ("measured locally" on "a mid-range reference device") inherits the gap. This is the number the stack decision hangs on. *Fix:* name a reference device or device class (e.g., a specific model / Android performance class), or tag it `[ASSUMPTION: reference device chosen in architecture]` and add it to §9.
- **low** Amount entry rules unspecified (FR-2, §4.1) — display formatting is covered by the device-locale assumption, but input is the core interaction and nothing defines decimal entry (locale separator on the keypad), maximum digits, or handling of degenerate input ("00", ".", overflow-length amounts). Not routed to any phase in §9. *Fix:* one line under FR-2 or a new §9 open question → UX phase.
- **low** FR-7's blocked case has no defined behavior — "The Base currency cannot be unstarred while active" doesn't say what the star does: disabled, no-op, or feedback on tap. A story writer must invent it. *Fix:* one clause (e.g., "the Base row's star renders disabled").

## Scope honesty — strong

The best-executed dimension. §6 Non-Goals distinguishes "ever" (wallet, transfers, promotions) from v1-only (iOS, bottom nav, notifications). §7.2 de-scopes honestly with re-entry conditions and a `[NOTE FOR PM]` on the one item the builder actually wants (Alerts). Fourteen inline `[ASSUMPTION]` tags are all indexed in §9, and the four open questions each name their resolution phase. Open-items density (4 OQs + 14 assumptions) is high in absolute terms but appropriate here: nearly all are UX-surface details or architecture parameters, none blocks the requirements contract itself. No findings.

## Downstream usability — strong

Glossary (§3) is real and load-bearing: Base/Quote/Favourite/Rate date/Change indicator are used with consistent meaning across FRs, UJs, and SMs, and the Rate provider entry resolves the concrete providers via the addendum. FR IDs are unique and the full set FR-1…FR-13 is contiguous; SMs name the FRs they validate; the Assumptions Index roundtrips cleanly (every inline tag indexed, every index entry traceable to an inline tag). Each feature section reads standalone.

### Findings
- **low** SM-1 validates "FR-1…FR-12 collectively" (§8) — FR-13 (manual reorder) is excluded from the range, almost certainly a stale reference from FR-13 being added late (it sits in §4.2 between FR-8 and the §4.3 block). Ambiguous whether reorder is deliberately outside the replace-XE test. *Fix:* change to "FR-1…FR-13" or note the exclusion as intentional.

## Shape fit — strong

Right shape for the product: a consumer app with meaningful UX gets four short UJs that are all load-bearing (each realized by a named FR), a capability-style FR list proportionate to a two-screen app, and hobby-calibrated SMs that admit "mostly unmeasurable by design" instead of inventing dashboards. §5's "the near-final design is the spec" plus "UX phase formalizes; this PRD does not restate visuals" is the correct division of labor for a chain-top PRD with screens already on file. No over-formalization detected — no persona roster, no traceability matrix, no invented compliance sections. No findings.

## Mechanical notes

- **FR numbering out of document order:** FR-13 appears inside §4.2 (after FR-8), before §4.3's FR-9…FR-12. No gaps or duplicates; purely an ordering wrinkle for anyone extracting FRs by position rather than ID.
- **Glossary case drift, minor:** UJ-2 says "taps the JPY favourite row" (lowercase) vs. the Glossary's capitalized "Favourite"; everywhere else the capitalized term is used. One occurrence.
- **UJ protagonists:** UJ-1 has a named protagonist (Max); UJ-2/3/4 use roles ("a traveler," "an expat," "a new user in Poland"). Acceptable at hobby stakes — each role carries enough context inline to stand alone.
- **Assumptions Index roundtrip:** clean. 14 index entries cover all inline tags, including the three bare `[ASSUMPTION]` tags (FR-4, FR-6, FR-7), which the index expands with their content.
- **Required sections:** all present for these stakes; no addendum exists for this PRD run (§0 correctly points at the brief's addendum instead).
