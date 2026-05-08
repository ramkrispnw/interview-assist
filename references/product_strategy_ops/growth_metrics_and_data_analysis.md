# Growth Metrics & Data Analysis for S&O Interviews

The "metric diagnosis" round is now a near-universal screen for senior S&O candidates. It's typically a 45–60 minute live problem: "X dropped Y%; tell me why and what you'd do about it." The interviewer doesn't expect the right answer; they expect a clean MECE tree, smart segmentation, a defensible hypothesis ranking, and a recommendation under uncertainty.

Sources: [Reforge — North Star Metrics](https://www.reforge.com/blog/north-star-metrics), [Reforge — Cohort Retention](https://www.reforge.com/guides/evaluate-retention-cohorts), [Lenny's Newsletter — Cohort Retention Measurement](https://www.lennysnewsletter.com/p/measuring-cohort-retention), [For Entrepreneurs — SaaS Metrics 2.0](https://www.forentrepreneurs.com/saas-metrics-2-definitions-2/), [Statsig — Multiple Comparison Corrections](https://www.statsig.com/blog/multiple-comparison-corrections-in-a-b), [Amplitude — Bonferroni Correction](https://amplitude.com/explore/experiment/what-is-bonferroni-correction), [Crafting Cases — Issue Trees](https://www.craftingcases.com/issue-tree-guide/), [Wall Street Prep — LTV/CAC](https://www.wallstreetprep.com/knowledge/ltv-cac-ratio/).

---

## 1. The AARRR Pirate Funnel

| Stage | Definition | Metric to track | Frequent gotcha |
|---|---|---|---|
| Acquisition | First touch with the product or brand | Visits, signups, activated leads | Counts everyone, not the right ICP |
| Activation | First "aha" moment | % of new users hitting activation event in N days | Activation-event drift; product team redefines it quarterly |
| Retention | Continued, repeated value | DAU/MAU, W4 retention, L28 retention | DAU/MAU is gameable — you want cohort curves |
| Referral | Users bringing other users | K-factor, % invites accepted | Survivorship; your power-users skew the ratio |
| Revenue | Monetized usage | ARR, NDR, ARPU | Mixes new logo and expansion; always decompose |

Senior S&O candidates do not stop at AARRR — they map each stage to *the system that would catch a regression there.*

---

## 2. SaaS Operating Metrics — What "Good" Looks Like

| Metric | Formula | Best-in-class | "Investigate" threshold |
|---|---|---|---|
| Net Dollar Retention (NDR) | (Start ARR + Expansion − Churn − Contraction) / Start ARR | 120%+ | <105% (private) |
| Gross Dollar Retention (GDR) | (Start ARR − Churn − Contraction) / Start ARR | 95%+ | <90% |
| LTV / CAC | Avg gross profit per customer / Fully-loaded CAC | 3–5x | <3x or >5x (under-investing) |
| CAC Payback | CAC / (ARR per customer × Gross margin), in months | <12 mo | >24 mo |
| Magic Number | (Quarterly ARR added × 4) / Prior quarter S&M spend | >1.0 | <0.5 |
| Quick Ratio | (New ARR + Expansion ARR) / (Churn + Contraction) | >4 | <2 |
| Burn Multiple | Net burn / Net new ARR | <1 | >2 |
| Rule of 40 | Growth % + FCF margin % | >40 | <20 |

Benchmarks compiled from [Wall Street Prep](https://www.wallstreetprep.com/knowledge/ltv-cac-ratio/), [Drivetrain LTV/CAC](https://www.drivetrain.ai/strategic-finance-glossary/what-is-the-ltv-cac-ratio), and [For Entrepreneurs](https://www.forentrepreneurs.com/saas-metrics-2-definitions-2/). Treat the "best-in-class" column as directional only — vary by stage and category.

---

## 3. Retention Curves & Cohorts

### What to look for in a retention curve
- **The drop-off shape**: a curve that flattens by W6–W8 means there is a real "core" user. A curve that keeps decaying means you have no core.
- **The asymptote**: the long-run retention line is the proxy for product-market fit. Brian Balfour's rule of thumb: B2C consumer apps need ~25%, prosumer ~50%, B2B SaaS ~85%+ at L12 to be considered durable.
- **Cohort movement**: are newer cohorts retaining better than older? If yes, activations or product changes are working. If no, your inputs are degrading.

### Common interview traps
- "Retention improved" can mean "we shrunk the funnel and only let in better users" — always check acquisition mix.
- L28 retention is gameable by frequency-padding (e.g., notification spam). Pair with revenue retention.
- Survivorship bias: a "great" retention number on a small denominator is noise.

See [Reforge — Evaluate Cohorts](https://www.reforge.com/guides/evaluate-retention-cohorts) and [Lenny — Measuring Cohort Retention](https://www.lennysnewsletter.com/p/measuring-cohort-retention).

---

## 4. Leading vs. Lagging Indicators

| Layer | Examples | Time lag | Interview principle |
|---|---|---|---|
| Lagging | Revenue, NDR, churn-cohort-LTV | 90–360 days | Don't manage with these; they're report cards |
| Lagging-fast | Activation, W4 retention, expansion bookings | 30–90 days | Best for OKRs |
| Leading | New signups, support contacts, first-week feature adoption | 7–30 days | Best for WBRs |
| Leading-edge | Search demand, partner pipeline, early funnel quality | 1–14 days | Best for anomaly detection |

The senior framing: **never optimize a metric whose feedback loop is longer than the cadence at which you make decisions about it.**

---

## 5. A/B Test Design — Signals Senior S&O Candidates Are Tested On

### The four questions interviewers love
1. **Power & MDE**: "We have 200K weekly users. What's the smallest effect you can detect on a 12% baseline conversion in 14 days?" → know the formula and at-least the magnitude.
2. **Multiple comparisons**: "We ran 12 simultaneous tests, three were significant at p<0.05. How many would you expect by chance? What correction do you apply?" → expected false positives = 12 × 0.05 = 0.6, so 3 is real signal but you'd still want Bonferroni (α/m) or Benjamini-Hochberg FDR. See [Statsig](https://www.statsig.com/blog/multiple-comparison-corrections-in-a-b).
3. **Novelty effect**: "We see +12% in week 1, +3% in week 4. Is the test won?" → flag novelty/primacy, segment by new vs. returning users, hold for ≥2 retention cycles.
4. **Sample ratio mismatch (SRM)**: "Test was 50/50, allocation came in 51.2/48.8. Is this OK?" → run a chi-square; if SRM is significant, your test is invalid, full stop.

### Common interview traps
- Stopping the test early when significance hits ("peeking") inflates Type I error 3–5x.
- Reporting *one* primary metric and ignoring guardrails (e.g., +5% conversion but +20% returns).
- Pretending under-powered tests = "no effect." Power < 80% means you can't conclude.

---

## 6. Worked Diagnosis #1 — "Why is conversion down 12%?"

**Setup:** Self-serve B2B SaaS. Trial-to-paid conversion dropped from 18% → 15.8% over 4 weeks, holding statistically significant. Time on stage: 30–45 min.

### Step 1: Frame the problem MECE
A drop in conversion = (a) different mix of users entering trial, OR (b) same users converting differently, OR (c) the measurement itself broke.

```
Conversion = Trials → Paid

Branch A: Mix change (who's coming in)
   A1: Acquisition source mix shift (paid vs organic vs referral)
   A2: ICP shift (new geo, new persona, new company size)
   A3: Promo / discount mix change

Branch B: Funnel friction (how trials behave)
   B1: Activation rate change (did fewer trials hit the 'aha' event?)
   B2: Time-to-value change (longer onboarding?)
   B3: Pricing / paywall change
   B4: Sales-assist coverage change (did SDR follow-up rate change?)

Branch C: Measurement / pipeline
   C1: Tracking event change (instrumentation regression)
   C2: Definition change (someone redefined "trial" or "paid")
   C3: Reporting lag / data freshness
```

### Step 2: Rank hypotheses
Senior candidates rank by *prior probability × ease of falsifying*:
- C1 (instrumentation) — cheap to check, surprisingly common; 5 minutes to confirm.
- A1 (source mix) — likely; 1-hour SQL.
- B1 (activation) — likely if there was a recent product release.
- A2/A3, B2/B3 — medium prior, larger investigation.

### Step 3: Diagnose
- C1 cleared via QA.
- A1: paid-search share moved from 35% → 52% of trial volume. Paid converts at 9%, organic at 24%. Mix shift alone explains ~1.6pp of the 2.2pp drop.
- B1: activation held steady at 62%. Not it.
- Remaining ~0.6pp drop: a small product change to the activation flow shipped 3 weeks ago.

### Step 4: Recommend
- **Now (this week)**: cut the underperforming paid-search campaign or re-target it to higher-intent keywords. Estimate +1.0pp impact in 2 weeks.
- **Next 30 days**: revert or fix the activation regression. Estimate +0.4pp.
- **Strategic**: tighten ICP definition for paid acquisition; build conversion-by-source guardrail in WBR.
- **Communicate**: a one-page memo to the exec team with attribution, action plan, and a defended new forecast.

The senior signal: Step 1 (MECE), Step 4 (action with owners and dates), and *quantifying which branch explains what %*.

---

## 7. Worked Diagnosis #2 — "Why is enterprise NRR slipping?"

**Setup:** B2B platform. Enterprise NDR dropped from 122% → 108% over two quarters. ~120 enterprise accounts. Time on stage: 45 min.

### Step 1: Decompose NDR
NDR = (Start ARR + Expansion + Upsell − Contraction − Churn) / Start ARR.

A drop in NDR = expansion fell, or contraction/churn rose, or both. Always start by *re-deriving the number from the components.*

```
NDR drop:
A: Expansion / upsell decline
   A1: Fewer accounts expanding (penetration of expansion motion)
   A2: Smaller average expansion (deal size compression)
   A3: Expansion timing pushed (deals slipping out of period)

B: Contraction increase
   B1: Seat downgrades (fewer users per account)
   B2: Tier downgrades (Enterprise → Pro)
   B3: Usage / consumption-based contraction

C: Churn increase
   C1: Logo churn (full account loss)
   C2: Concentration: was the churn in 1–2 large accounts?

Cross-cutting:
D: Cohort vintage effect (newer enterprise cohorts are smaller and behave differently)
E: Macro / external (budget cycles, vertical-specific)
F: Internal: pricing change, packaging change, CSM coverage cut, product breakage
```

### Step 2: Run the segmentation
- Split by acquisition cohort (year landed): 2022 cohort NDR 130%, 2024 cohort NDR 95%. → Cohort-quality story.
- Split by industry: financial services NDR 145%, mid-market manufacturing 88%. → Vertical concentration story.
- Split by CSM: top quartile of CSMs run 135% NDR; bottom 95%. → Coverage / talent story.
- Split by product tier: Enterprise tier NDR 118%, "Enterprise Lite" tier 82%. → Packaging story.

### Step 3: Quantify contribution
- Cohort vintage: −6pp.
- Vertical concentration (manufacturing slowdown): −3pp.
- Two large logo churns in 2024-Q4: −4pp (one-time).
- Enterprise Lite packaging issue: −3pp.
- Sums to −16pp; reported drop is −14pp; rounding/timing.

### Step 4: Recommend (must include trade-offs)
- **Stop selling Enterprise Lite to the manufacturing vertical** within 2 weeks; push manufacturing to a custom-priced full-Enterprise SKU.
- **Reweight 2026 ICP** away from manufacturing for new logo, hold or grow in financial services.
- **Re-allocate top-quartile CSMs** to the lowest-NDR vintage cohort for a 90-day rescue program.
- **Hold pricing increase** that was planned for Q3 — a price hike on a slipping NDR is a self-inflicted wound.
- **Forecast**: target +6pp recovery in 2 quarters; the cohort-vintage and one-time churns won't recover this period.

The senior signal: contribution-attribution that adds up, a willingness to *kill an SKU*, and not pretending you can recover the full 14pp in one quarter.

---

## 8. The Senior Signal: What Differentiates the Offer Candidate

| Junior pattern | Senior pattern |
|---|---|
| Names a framework (AARRR, MECE) before answering | Answers, then names the framework when asked |
| Lists 30 hypotheses | Ranks 5–7 by prior × falsifiability cost |
| One number to fix | Quantified contribution by branch |
| Recommends a single action | Sequences actions with owners + dates |
| Optimistic recovery forecast | Reset forecast with attribution and a credibility-preserving comms plan |
| Avoids killing things | Recommends what to stop doing first |

If your live diagnosis includes a contribution table that adds up to the observed delta, you are already in the top decile of the loop.
