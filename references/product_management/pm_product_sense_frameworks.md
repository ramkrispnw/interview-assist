# Product Sense Frameworks — Senior PM Reference

For "design X for Y" / "improve Z" / "what would you build for [user]" questions. Real frameworks only — no invented acronyms.

Sources: [CIRCLES — Lewis Lin / Decode & Conquer](https://www.lewis-lin.com/blog/mastering-product-design-interviews-2-examples-using-lewis-lins-circles-method), [AARM Method™ (Lin)](https://modernanalyst.com/Careers/InterviewQuestions/tabid/128/ID/5350/What-is-the-AARM-Framework-and-how-is-used-by-Business-Analysts-and-Product-Managers.aspx), [GAME framework](https://www.myproductthoughts.com/index.php/2020/05/21/answering-product-metrics-interview-questions-with-game-framework/), [Lenny — definitive product sense guide](https://www.lennysnewsletter.com/p/the-definitive-guide-to-mastering), [Meta's "Understand-Identify-Execute"](https://www.productalliance.com/guides/meta-pm-interview-cheat-sheet), [Aakash on AI PM interviews 2026](https://www.news.aakashg.com/p/ai-pm-interview-guide-2026).

---

## CIRCLES Method™ (Lewis Lin)

The canonical product design framework. Seven steps:

- **C — Comprehend the situation.** Clarify scope, platform, stakeholders, business goals. Restate the question. ("When you say 'design a product for new parents,' are we constrained to digital products? US-only? Existing brand or greenfield?")
- **I — Identify the customer.** Segment users. Don't take "new parents" at face value — split by first-time vs. multi-kid, single vs. dual-parent, urban vs. rural, income tier, age of child (0–3 mo behavior is wildly different from 18 mo). Pick one segment to focus.
- **R — Report the customer's needs.** Pain points, jobs-to-be-done, unmet needs for the chosen segment. Bias toward concrete observations ("first-time parents Google 'is this normal' 12x/day in month one") over vague generalities.
- **C — Cut, through prioritization.** Of the pains identified, which are most painful AND most addressable? Use a 2x2 (impact vs. frequency, or value vs. uniqueness).
- **L — List solutions.** Generate 3+ distinct solutions for the top pain. Distinct means orthogonal, not "premium vs. free version of same thing."
- **E — Evaluate trade-offs.** For each solution: feasibility, cost, defensibility, time-to-value, risks. Recommend one.
- **S — Summarize.** State your recommendation crisply, name the metric of success, name the top risk.

Failure modes interviewers flag:

- **Skipping C and I → jumping straight to features.** This is the #1 disqualifier at Meta and Google product sense rounds. Spend 5+ minutes on C+I before naming a single solution.
- **"Generic personas."** "Busy professionals 25–45" gets a fail. Specific, narrow personas with names and behaviors get a pass.
- **No prioritization criteria stated.** If you cut, say WHY (impact × frequency × addressability). Interviewer will probe.
- **Solutions that are all the same idea.** If your three solutions are all "an app with X feature," they're not distinct.

## AARM Method™ (Lin)

For growth-flavored design questions ("design a feature to improve retention," "how would you grow X"). The user lifecycle as a framework:

- **A — Acquisition.** How users discover the product (organic, paid, viral, referral, partner).
- **A — Activation.** First-experience aha moment. Define the activation event explicitly (Slack: "10 messages in a workspace by 1+ team," Dropbox: "1 file synced across 2 devices in 1 hour").
- **R — Retention.** D1, D7, D30 curves; cohort analysis; the "smile curve" of resurrection.
- **M — Monetization.** Free→paid, expansion, ARPU, LTV.

When to use: any question where the prompt is about a metric, growth, or business model rather than user pain. CIRCLES is better for "design something new"; AARM is better for "grow this existing thing."

## GAME framework (metrics-flavored design)

For "what metrics would you track for X" questions:

- **G — Goal.** What is the product/feature trying to do? Mission-level intent.
- **A — Actions.** What user actions ladder up to that goal?
- **M — Metrics.** Which actions are measurable? Pick a north star + 2–3 input metrics + 1–2 guardrails.
- **E — Evaluate.** Sanity-check: can the metric be gamed? Can it move without value being delivered?

## Meta's internal mental model: "Understand → Identify → Execute"

Meta PMs are coached to use this 3-phase model and Meta interviewers ([Product Alliance](https://www.productalliance.com/guides/meta-pm-interview-cheat-sheet)) look for it implicitly:

- **Understand** the people problem (users, pains, context).
- **Identify** the best place to start solving (segmentation, prioritization).
- **Execute** flawlessly (solutions, metrics, GTM).

It's a coarser CIRCLES; use it as a top-level structure if you blank, then nest CIRCLES under "Understand" + "Identify."

## Lenny / Ben Erez 5-part framework

From [Lenny's definitive product sense guide](https://www.lennysnewsletter.com/p/the-definitive-guide-to-mastering). Built from coaching 50+ Facebook PM candidates.

- **Lead with structure / set assumptions** — name the assumptions before the interviewer asks.
- **Define a clear mission** — one sentence: "I'm going to design X for Y so that Z." Every later decision laddars to this.
- **Segment users + develop personas** — concrete personas with daily behaviors, not demographics.
- **Map user journey + surface high-impact problems** — walk through the day-in-life of one persona, mark friction.
- **Brainstorm → prioritize → scope** — quantity first, then cull.

The mental upgrade over CIRCLES: leading with **mission**. Forces you to choose what success means before solutioning.

---

## Worked walkthrough: "Design a product for new parents"

Below is what a strong Principal-level answer looks like. Time-budget: ~35–40 min in a 45-min round.

### 1. Comprehend (3 min)

> "Let me make sure I have the scope. Are we constrained to digital? Any existing parent-product I'm extending, or greenfield? Geography — US-only or global? Business goal — revenue, engagement, mission? I'll assume: greenfield digital product, US-first, mission is to genuinely improve outcomes (not maximize ad revenue), and we're a 50-person startup with $10M to spend over 18 months."

### 2. Identify the customer (5 min)

Generate sub-segments before picking one:

- First-time vs. experienced parents (very different anxiety levels)
- Stage of child: pregnancy → 0–3 mo → 4–12 mo → toddler → preschool
- Single parent vs. dual-parent vs. extended-family-supported
- Income tier (free apps vs. premium services)
- Working vs. non-working primary caregiver
- Special-needs vs. neurotypical child

> "I'll focus on **first-time parents in the 0–6 month window in dual-income US households**. Highest anxiety, highest unmet need, highest willingness to pay. Excluding pregnancy because that's well-served by What to Expect / Flo."

### 3. Report customer needs (5 min)

Concrete pain points — name 5–7, prioritize:

- "Is this normal?" anxiety — Googling at 3am with bad results.
- Sleep — getting child to sleep, adult sleep deprivation.
- Decision fatigue — 200 baby-product choices, no trustworthy comparison.
- Coordination overhead between two parents (who fed last? meds?).
- Pediatrician access — 4-day wait for non-emergency questions.
- Social isolation / postpartum mental health.
- Daycare logistics + cost.

### 4. Cut (2 min)

2x2: frequency × pain intensity × under-served by existing apps.

- Top tier: "Is this normal?" anxiety + Pediatrician access (collapse into one).
- Mid tier: Coordination, sleep.
- Low tier (well-served): Daycare logistics (Care.com), product reviews (Wirecutter).

> "I'll go after the 'is this normal?' / micro-pediatric-question pain."

### 5. List solutions (5 min)

Three distinct approaches:

- **Solution A: AI-first chat** — multimodal Claude-style assistant fine-tuned on pediatric guidance + photo intake ("rash photo → next steps"). On-demand, 24/7, ~$15/mo.
- **Solution B: Pediatrician network** — Telehealth marketplace, async + sync. Real MDs. Higher trust, higher cost (~$50/visit).
- **Solution C: Community + curated guidance** — Verified-parent forum with editorial overlay (think Reddit + The New York Times). Cheap to run, slow trust-building.

### 6. Evaluate trade-offs (5 min)

- Solution A: highest scalability, lowest cost-per-interaction, but liability + hallucination risk in a medical context. Mitigate with strict guardrails ("for emergencies, call 911 / pediatrician") and clear disclaimers; route ambiguous cases to human review.
- Solution B: highest trust, hardest to scale, slowest to ROI; pediatrician-supply-constrained.
- Solution C: cheapest, weakest "is this normal NOW at 3am" answer.

> "Recommend a **hybrid: Solution A as the primary surface with Solution B as escalation.** AI handles 80% of low-stakes 'is this normal' queries; high-confidence triage routes to human MDs. Solution C plays as marketing, not core product."

### 7. Summarize (3 min)

> "I'd build an AI-first new-parent assistant for first-time dual-income parents in the 0–6 month window, with a pediatrician escalation network. North-star metric: weekly questions answered per active family with positive resolution (self-reported). Top guardrail: % of medically-incorrect AI responses (target: <0.5%, gated by red-team). Top risk: liability — mitigate with clear disclaimers, mandatory human escalation for symptom keywords (fever in 0–3 mo, breathing changes, etc.), and a $5M product-liability policy. Pricing: $15/mo subscription, escalation visits at-cost. 6-month MVP, 18-month ramp to 50k subscribers."

---

## Common failure modes (Principal-level edition)

- **No quantification.** "Many parents struggle" instead of "first-time parents make 12 'is this normal' searches/day per Google Trends." Senior interviewers want orders-of-magnitude estimates even if you make them up — show the muscle.
- **Solutions that ignore feasibility.** "Build an AGI for parents" earns a fail. Stay in the realm of plausible 18-month builds.
- **No counter-metric.** Always name the guardrail. AI medical accuracy. Notification fatigue. Engagement-quality (not just engagement).
- **Risk-blind.** Senior PMs are paid to anticipate. Always surface 1–2 real risks unprompted.
- **Refusing to commit.** "It depends" is a fail. Pick one, defend it, acknowledge what you'd do differently with more info.
- **Overrunning Comprehend.** 3 minutes max. If you spend 10 minutes asking clarifications, you've lost the room.
- **Generic AI handwaving.** Saying "we'll add an AI assistant" without addressing eval, hallucination, latency, cost, RLHF — at AI/dev-platform companies, this is a tell that you don't understand AI products.

## Senior+ moves that earn upgrade signal

- Naming a 10x-bigger version of the problem unprompted ("if this works, we extend to toddlers / preschool — that's the playbook").
- Treating the question as a wedge into a strategy ("we'd start with new-parent because the LTV is high and it's a beachhead into family-tier subscriptions").
- Calling out org/team implications ("this requires a clinical advisory board — not optional").
- Referencing comparable products by name and what they got wrong ("Babylist nailed registry but never crossed into care").
- Connecting to platform / ecosystem implications ("this is iOS-first because of HealthKit integrations, Android in v2").
