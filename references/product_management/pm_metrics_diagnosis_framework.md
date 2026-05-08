# Metric Diagnosis Framework — "X dropped/spiked, why?"

For execution-flavored PM rounds at Meta, Google, Stripe, OpenAI, Anthropic. The most-failed question type at senior levels because candidates skip the clarifications and jump to hypotheses.

Sources: [Aakash — product metrics interview](https://www.news.aakashg.com/p/product-metrics-interview), [IGotAnOffer Meta analytical thinking](https://igotanoffer.com/blogs/product-manager/facebook-execution-interview), [Interview Query — diagnosing metrics](https://www.interviewquery.com/learning-paths/product-metrics-interview/diagnosing-and-investigating-metrics/diagnosing-metrics-framework), [Towards Data Science metric change guide](https://towardsdatascience.com/answering-the-data-science-metric-change-interview-question-the-ultimate-guide-5e18d62d0dc6/), [PM Exercises — video metric drop](https://www.productmanagementexercises.com/393/streaming-video-service-office-that-metric-dropped-what-will).

---

## The 5-step structure

Memorize this and use it on every metric question. Senior interviewers care about **structure** more than any specific hypothesis.

1. **Clarify the metric.** Definition, time window, baseline.
2. **Validate the data.** Is the change real?
3. **Segment.** Where is the change concentrated?
4. **Hypothesize.** Internal vs. external causes — MECE tree.
5. **Recommend next steps.** Action, not just analysis.

---

## Step 1: Clarify the metric (don't skip — fails ~40% of candidates)

Ask before hypothesizing. Real example clarifications:

- **Definition.** "Is DAU defined as logged-in users with any session, or with a meaningful action (e.g., post / message / search)? Different companies have different bars."
- **Time window.** "Is the 5% drop a single day, week-over-week, or 30-day rolling? Snapshot vs. trend matters."
- **Comparison baseline.** "5% drop compared to last week? Last year same week? Forecast?"
- **Magnitude in context.** "What's normal volatility? Is 5% within historical noise or is this a 5-sigma event?"
- **Geography of measurement.** "Is this global or US-only? Are we sure it's not a single-country anomaly dragging the global number?"

If interviewer waves you off, state your assumption: "I'll assume this is week-over-week, defined as logged-in users with one+ active session, global, and outside historical 2-sigma bands."

## Step 2: Validate the data (the easy points senior PMs skip)

- **Instrumentation.** Did logging change? Was a tracking event renamed/deprecated? Did a SDK upgrade ship?
- **Pipeline.** Is the data warehouse fully loaded? Late-arriving data?
- **Definition drift.** Did finance/data team change the metric definition recently?
- **Bot/spam filter changes.** Spam filter tightening can look like a DAU drop overnight.
- **Calendar effects.** Holiday? Daylight savings? Sports event? Election day?

If this is the answer, you've solved it in 30 seconds. Senior interviewers love when you raise this first because it shows you don't immediately blame the product.

## Step 3: Segment (the heart of the answer)

Cut the metric across MECE dimensions and find the lift/drop concentration:

- **User dimensions** — new vs. returning, free vs. paid, cohort tenure, persona, geo, language, platform (iOS / Android / web), device type, OS version, user role (admin vs. member).
- **Product dimensions** — surface (home / search / inbox), feature, content type, journey step (funnel).
- **Time dimensions** — hour of day, day of week, ramp pattern (cliff vs. gradual), correlation with deploys.
- **External dimensions** — competitor launches, news cycles, OS updates (iOS 18 ATT-style changes), regulator actions.

Senior move: ask "where is the drop NOT happening?" Carving out unaffected segments is faster than searching the affected ones.

## Step 4: Hypothesize — Internal vs. External MECE tree

Use this canonical decomposition:

```
Metric change
├── Data/measurement issue (validate first — Step 2)
├── Internal cause
│   ├── Product change
│   │   ├── Recent feature launch / A/B test
│   │   ├── UX regression / bug
│   │   ├── Performance / latency regression
│   │   ├── Pricing / packaging change
│   │   └── Algorithm change (ranking, recsys, model swap)
│   ├── Marketing change
│   │   ├── Channel mix shift / campaign end
│   │   ├── Promo expiration
│   │   └── SEO / app-store changes
│   └── Operational change
│       ├── Pipeline / infra outage
│       ├── Notification delivery degradation
│       └── Customer-support backlog
└── External cause
    ├── Competitor launch / outage / price change
    ├── Macro (recession, seasonality, holidays)
    ├── Regulatory (privacy regs, app-store policy, ATT)
    ├── Platform (iOS update, Android distribution shift)
    └── Cultural / news event (election, viral trend)
```

Always rank hypotheses by **prior probability**, not just plausibility. Recent product changes are the modal cause. ~70% of unexplained drops at mature consumer-product companies trace to a recent ship.

## Step 5: Recommend next steps

Don't end on "I'd analyze." End on **action**:

- Validate the top hypothesis with a specific query / dashboard cut.
- If product regression: instrument, hot-fix, or roll back. Define the kill criteria upfront.
- If external/macro: communicate up, set a watch on derivative metrics, don't overreact.
- If data issue: backfill, fix instrumentation, communicate corrected number.

Always state the **decision criteria** that would lead to roll back, escalate, or wait-and-see.

---

## Worked Case 1: "Facebook DAU dropped 5% week-over-week"

### Clarify
> "DAU defined as logged-in users with one+ session in 24h? Global or US? Compared to last week, same week last year, or forecast? I'll assume logged-in 1+ session, global, week-over-week, and we're past historical noise (>2-sigma)."

### Validate data
> "Two checks first: (1) Is logging clean? Did mobile SDK ship a new version this week? Sometimes SDK upgrades drop a fraction of pings. (2) Did data pipeline catch up — sometimes the warehouse is 24h behind on Saturdays. Assuming both clean."

### Segment
> "I'd cut DAU by: platform (iOS / Android / web / mobile-web), geo (top 5 countries + RoW), cohort (new last 7d / returning / dormant resurrected), and surface (home / messenger-on-fb / marketplace). I'm looking for where the 5% concentrates."

### Hypothesize
Pick 3 most likely:

- **Internal product:** A/B test or feature ramp. "Did anything ship in the last 7 days? News Feed ranking change is the highest-prior — Meta deploys ranking changes constantly and a regression there silently tanks DAU."
- **External platform:** "iOS update with new ATT prompts, or Android distribution issue. If drop is iOS-only and post-update, this is likely."
- **External cultural:** "If the drop is in a single country (e.g., Brazil), check for outages in a competing app (a *spike* in WhatsApp = drop in FB), or a new viral platform pulling time."

### Recommend
> "Next 24h: pull the segment cuts, identify the concentration, look at the top 5 ships in the last 14 days. If a ranking model regression: roll back the model, communicate the rollback to leadership with expected DAU recovery. If iOS-only ATT: this is structural — recalibrate forecast and prioritize the ATT mitigation roadmap. If competitor: monitor without overreacting; one week is not a trend."

---

## Worked Case 2: "Stripe checkout conversion is up 15% — investigate"

The "spike" version is harder than the drop version because candidates default to "great, ship more of it." Senior signal: treat the spike with the same rigor as a drop, because:

- Spikes can be data artifacts (events double-counted).
- Spikes can be from removing a guardrail and you're now letting fraud through.
- Spikes can be from a single mega-customer onboarding and not generalizable.

### Clarify
> "Conversion = checkout-completed / checkout-started? Time window = 1 day, 1 week? Across all merchants or a specific tier (SMB / mid / enterprise)? Standard checkout or a specific flow (Link / Elements / Sessions)?"

### Validate
> "Checkout-started instrumentation could be under-counting — if a recent SDK change skipped logging the start event, completed/started ratio would jump. Also: did we deduplicate retries? A retry that previously counted as 2 starts and 1 complete (50%) now counts as 1 and 1 (100%)."

### Segment
> "Cut by: merchant tier, geo, payment method (card / bank debit / wallet), retry-policy enabled (yes/no), Link-enabled merchants, and 3DS challenge rate. I'd particularly check: is the lift concentrated in a single mega-merchant or distributed?"

### Hypothesize
- **Real product win.** A recent change to fallback logic / retries / 3DS step-up shipped and is genuinely working. Easy and exciting; treat skeptically.
- **Single-merchant artifact.** A new megaco signed and their conversion is 95%+ — they pull the average up. Generalization fails.
- **Fraud/risk-rule loosening.** Risk team eased a rule; conversions are up but fraud is also up. Net: bad for Stripe, eventually catches up in chargebacks.
- **Measurement artifact.** See "validate" above.
- **External: macro buying pattern.** Black Friday or seasonal effect.

### Recommend
> "Three actions: (1) Confirm it's not measurement — re-run conversion with explicit dedup. (2) Check guardrail metrics: chargeback rate, fraud rate, false-positive risk-decline rate. If conversion went up AND fraud went up, this is a regression dressed as a win. (3) If genuine product win: identify the specific change, verify on a holdout, then ramp; communicate carefully — 'we found a 15% win, expect partial reversion on full ramp due to mix effects.'"

---

## Senior+ moves on metric questions

- **Always raise data-quality first** — it's the cheapest hypothesis to falsify and signals maturity.
- **State the prior on each hypothesis.** "70% odds it's a recent ship, 20% data, 10% external."
- **Name the guardrail.** When investigating a spike, always ask what could be silently degrading.
- **Bring time-context.** "How big is this drop relative to historic week-over-week noise?" — separates Senior from Principal.
- **Don't propose a survey.** Surveys are slow and have selection bias; senior interviewers want log-based answers.
- **End with the decision tree.** "If X, then roll back. If Y, then escalate. If Z, then watch for 2 weeks."
- **Anticipate the second-order question.** "If this is a competitor launch, what's our 30-day response?"

## Failure modes

- Jumping to hypotheses without clarifying or validating.
- Listing 15 hypotheses without prioritizing.
- Refusing to commit to a most-likely cause.
- Forgetting external causes (especially seasonality and competitors).
- Treating a spike as obviously good.
- Recommending "more analysis" instead of decisions.
