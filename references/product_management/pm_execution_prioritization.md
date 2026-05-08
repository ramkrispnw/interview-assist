# Execution & Prioritization Frameworks — Senior PM

For execution rounds at Meta (analytical thinking), Stripe, Anthropic, and most B2B PM loops. Distinct from product-sense; the question is "given limited resources, what do you ship and why?"

Sources: [Intercom — RICE](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/), [ProductPlan RICE glossary](https://www.productplan.com/glossary/rice-scoring-model), [Fygurs — RICE vs WSJF vs ICE vs MoSCoW](https://www.fygurs.com/blog/product-prioritization-frameworks-compared), [Shreyas Doshi — LNO framework](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi), [Mixpanel — guardrail metrics](https://mixpanel.com/blog/guardrail-metrics/), [Marty Cagan — empowered teams / discovery](https://www.svpg.com/principles/), [Aakash — North Star metric](https://www.aakashg.com/north-star-metric/).

---

## Prioritization frameworks

### RICE (Intercom)

[Intercom developed RICE](https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/) for internal use. Now industry-standard at B2B SaaS.

`Score = (Reach × Impact × Confidence) / Effort`

- **Reach** — number of users/events affected per time period (e.g., "users per quarter").
- **Impact** — Massive=3, High=2, Medium=1, Low=0.5, Minimal=0.25.
- **Confidence** — High=100%, Medium=80%, Low=50%.
- **Effort** — person-months.

**Strengths:** Forces explicit assumptions; comparable across teams.
**Weaknesses:** Confidence and Impact are gut-numbers that compound. "RICE-washing" — making a bad idea look good with optimistic Confidence. Use with peer review.

### ICE (Sean Ellis)

`Score = Impact × Confidence × Ease`

Lighter than RICE — drops Reach (because Ease ≈ 1/Effort and you can imagine Impact already includes scale). Faster for early-stage / startup contexts where reach data doesn't exist yet.

### MoSCoW

Categorize, don't score:

- **Must-have** — won't ship without it.
- **Should-have** — important, but not critical.
- **Could-have** — nice if there's time.
- **Won't-have (this time)** — explicitly out of scope.

Best for fixed-deadline scope discussions (launches, regulatory cutoffs). The "Won't-have" category is the actual differentiator — most orgs neglect to write it down.

### Weighted scoring

Custom criteria weighted to the org's strategy. Example for a dev-platform:

| Criterion | Weight | Initiative A | B | C |
|---|---|---|---|---|
| Strategic alignment | 30% | 8 | 4 | 9 |
| Customer-requested | 20% | 6 | 9 | 3 |
| Revenue impact | 25% | 7 | 5 | 8 |
| Effort | 15% | 5 | 8 | 3 |
| Risk | 10% | 7 | 5 | 4 |

Best when org strategy is well-defined and you need cross-team consistency.

### Opportunity sizing (Tony Ulwick / Outcome-Driven Innovation)

Importance × (1 - Satisfaction). Find features customers consider essential but are dissatisfied with. High-importance + low-satisfaction = the highest-value gap.

### Kano model

- **Must-be** — table stakes (no points for having; lose points for missing).
- **Performance** — linear satisfaction (more = better).
- **Delighters** — wow factor; absent isn't punished.

Useful for B2B feature debates: "this is must-be" vs. "this is a delighter." Forces explicit categorization of customer expectations.

### Cost of delay / WSJF (SAFe)

`WSJF = Cost of Delay / Job Size`

Where Cost of Delay = Business Value + Time Criticality + Risk Reduction. Better than RICE for launch-driven, deadline-bound work (regulatory compliance, partner integrations).

---

## Shreyas Doshi's LNO framework — task-level prioritization

From [Shreyas Doshi on Lenny's podcast](https://www.lennysnewsletter.com/p/episode-3-shreyas-doshi). Task triage, not roadmap prioritization.

- **Leverage (L)** — 10x to 100x return on effort. Strategy docs, hiring decisions, key customer conversations, the right question asked of the right exec at the right moment.
- **Neutral (N)** — 1.0 effort → 1.1x return. Most meetings, standard PRDs, status updates. Necessary but unglamorous.
- **Overhead (O)** — necessary admin (timesheets, expense reports, calendar Tetris). Provide little return — should be batched / delegated / minimized.

**Senior PM signal:** can articulate which tasks they treated as L (and made A+ effort on), which as N (B+, fast), and which as O (just-good-enough). Junior PMs treat everything as L and burn out.

---

## Trade-off thinking — common debates

### Tech debt vs. new features

Frame as **debt service**: if you don't pay 15–25% of velocity to debt, you compound. The senior move:

- Explicit debt budget per sprint/quarter.
- Quantify debt cost (incidents/quarter, eng hours wasted on broken systems, customer-reported bugs).
- Tag debt items with the *feature work they unblock* — never sell debt as "engineering felt like it."
- Push back on "we'll do it next quarter" unless you have a concrete trigger.

### Growth vs. quality

Coined by [John Cutler / Amplitude](https://amplitude.com/blog/good-bad-north-star-metric): growth metrics without guardrails is gaming. Always pair growth NSM with quality counter-metric:

| Growth NSM | Counter-metric |
|---|---|
| WAU | D30 retention, complaint rate |
| Time spent | Self-reported satisfaction |
| Conversion rate | Refund rate, support ticket rate |
| Tokens consumed (AI) | Hallucination rate, user thumbs-down rate |

### B2B vs. B2C considerations

| Dimension | B2C | B2B |
|---|---|---|
| Decision-maker | User = buyer | User ≠ buyer (decision committee) |
| Data | High volume, low signal | Low volume, high signal |
| Iteration speed | Fast (A/B test, ship daily) | Slow (procurement cycles, breaking changes painful) |
| Pricing | Subscription, freemium | Custom, contracts, usage-based |
| Distribution | Org/viral/paid acquisition | Sales-led / PLG / partnerships |
| Failure mode | Vanity metrics (DAU theater) | Champion-only adoption |

For dev-platform PMs (your target): you're typically PLG B2B — user is buyer for the bottom-up wedge, but a separate procurement decision triggers at $25k+. Plan both motions.

### Build vs. buy vs. partner

Frame: time-to-value, strategic ownership, switching cost, total cost of ownership.

- **Build** when it's a strategic moat or differentiator.
- **Buy** when it's commodity AND you need it now.
- **Partner** when it's complementary AND there's a credible vendor with aligned incentives.
- **OSS adopt** when the surface area is small AND there's a healthy upstream community.

For AI/dev-platform: the foundation-model decision (build a model, fine-tune, prompt-engineer on a third-party API) is this question wearing a hat. Default to API → fine-tune → train, escalating only when economics or moat demand it.

---

## Roadmapping

### Now / Next / Later (ProductPlan-style)

Avoid date-based roadmaps in execution interviews — they get stale and trap you. Now/Next/Later signals maturity:

- **Now** — actively building, dates known, scope locked.
- **Next** — committed to start within 1–2 quarters, scope ~80% known.
- **Later** — directional; could move based on learning.

### Theme-based roadmaps

Group work by **outcome** (e.g., "reduce time-to-first-API-call from 30 min to 5 min") rather than features. Forces alignment on the why, allows for solution flexibility.

### Senior+ tells in roadmap discussions

- Explicit *what we're not doing* section.
- Confidence levels per item (Now=100%, Next=70%, Later=30%).
- Ties to OKRs/strategy doc, not just feature requests.
- Hypothesis stated per initiative ("we believe X for Y will lead to Z; we'll know we're right when…").

---

## OKRs — how to do them well (and detect theater)

### Good OKRs
- Objective is qualitative, ambitious, time-bound, motivational.
- 3 Key Results, each measurable, hard but achievable (~70% target).
- Owned by one person; not a committee.
- Reviewed weekly, not just quarterly.

### OKR theater (red flags)
- Same KR targets every quarter regardless of outcome.
- KRs are output metrics, not outcome metrics ("ship feature X" is not a KR).
- 8 KRs per objective.
- "Aspirational" target with no concrete plan.
- Every team's KRs hit 100% — too easy.

### Senior+ move

Differentiate **OKRs** (what success looks like) from **roadmap** (how we'll try to get there). When asked "show me your OKRs," show both and the *gap* — what could go wrong and what the team hasn't figured out yet.

---

## Handling "everything is P0"

Senior interview classic. Frame:

1. **Reject the premise gently.** "If everything is P0, then nothing is — let me get specific about cost and benefit."
2. **Force trade-off articulation.** "If we ship A, we don't ship B until Q3. Are we OK with that?"
3. **Use the constraint to expose dependencies.** "Three teams need engineering capacity X but only one can be served. Which executive is willing to defer?"
4. **Document the deprioritization explicitly.** "Decisions/non-decisions log" so it doesn't re-litigate.
5. **Escalate with options, not problems.** Bring exec the 3 scenarios with implications, ask them to pick.

### Real-world example: pre-launch crunch

A 50-person dev-platform startup, 4 weeks pre-launch. PRD has 23 features marked "must-have." 8 engineers.

- Force MoSCoW. Push back on every "must-have" with: "what breaks if this slips to v1.1?"
- Identify the dependency tree — half the "must-haves" are downstream of the other half. Cut leaves.
- Reframe scope as *commitments to whom*. CEO wants demo polish; sales wants integration X; security wants SSO. 3 stakeholders, not 23 features.
- Result of one real such case: 23 → 9 must-haves, 14 deferred to fast-follow. Ship on time. (Aakash, 2024.)

---

## Senior+ signals interviewers actively look for

- **Naming the trade-off explicitly.** "If we choose X we lose Y." Junior PMs hide trade-offs; seniors surface them.
- **Quantifying confidence.** "I'm 70% sure about reach, 50% about impact" — gives interviewer room to discuss assumptions.
- **Pre-mortem thinking.** "Imagine we shipped this and it failed — what's the most likely cause?" (Shreyas Doshi.)
- **Strategy → metric → action coherence.** Each layer ladders up. Strategy without metric = vibes; metric without action = dashboard porn.
- **Knowing when to NOT prioritize.** "Some things should die. We're keeping zombie projects alive for political reasons."
- **Calibrating effort to leverage.** Picking a B+ approach for a Neutral task instead of A+ everywhere.
- **Naming the kill criteria.** "We ship and measure for 6 weeks; if D7 retention isn't above 25%, we sunset."

## Common failure modes

- "RICE all the things" without questioning the inputs.
- Confusing OKRs (outcomes) with roadmap (output).
- No counter-metric → growth-at-all-costs theater.
- Refusing to deprioritize anything.
- Treating tech debt as "later" forever.
- Optimizing for cross-functional consensus instead of right answer.
- Missing the second-order: "if we win at A, do we lose at B?"
