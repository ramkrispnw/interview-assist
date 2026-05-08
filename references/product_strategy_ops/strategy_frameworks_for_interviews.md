# Strategy Frameworks for S&O Interviews

The frameworks tested in Strategy & Ops loops are not the same as classic consulting case frameworks. Consulting cases ask "what should the client do?"; S&O interviews ask "what should *we* do, given this is our company, our P&L, our people, and our cap table." Below are the eight frameworks senior S&O candidates should be able to deploy without notes, plus a worked example for each.

Sources used: [Reforge — Don't Let Your North Star Metric Deceive You](https://www.reforge.com/blog/north-star-metric-growth), [Brian Balfour — North Star essays](https://brianbalfour.com/essays/north-star-metric-growth), [Working Backwards — Amazon Operating Cadence](https://workingbackwards.com/concepts/amazon-operating-cadence/), [Jason Cohen — More or Less pricing](https://longform.asmartbear.com/more-or-less/), [Reforge — Retention Cohorts](https://www.reforge.com/guides/evaluate-retention-cohorts), [Anaplan — GTM Capacity Planning](https://www.anaplan.com/solutions/go-to-market-capacity-planning/), [Lenny's Newsletter — Skills PMs need to build](https://www.lennysnewsletter.com/p/jobs-of-product-manager), [Crafting Cases — Issue Trees](https://www.craftingcases.com/issue-tree-guide/), [The Growth Practice — Amazon 6-pager](https://thegrowthpractice.com/what-every-business-can-learn-from-the-simple-yet-effective-amazon-six-pager/).

---

## 1. North Star Metric (NSM) Design + Counter-Metrics

The NSM is the single number that captures whether the business is delivering value. The interview test is whether you can defend an NSM *and* nominate the counter-metrics that prevent it from gaming the business.

### Design Rules
- The NSM must capture *delivered value*, not vanity engagement. "Daily logins" is bad; "weekly active builders shipping ≥1 commit" is good.
- Revenue is almost never a good NSM — it lags 2–4 quarters and resists diagnosis.
- Counter-metrics fall in three buckets: quality (e.g., NPS), cost (e.g., support contacts per active), and durability (e.g., L28 retention).

### Worked Example: Developer API Platform
| Layer | Metric | Why |
|---|---|---|
| North Star | Weekly Active Production Tokens (tokens used in non-test API keys, by org) | Captures real value, not free-tier noise |
| Input 1 | New orgs reaching 10K tokens within 14 days | Activation |
| Input 2 | Token volume retention W4 → W12 | Durability of usage |
| Input 3 | New use cases per org per quarter | Expansion within account |
| Counter (quality) | Error rate per 1K calls | NSM games this if you let it |
| Counter (cost) | GPU $/M tokens served | Margin guard |
| Counter (concentration) | % NSM from top 10 orgs | Strategic risk guard |

The senior signal: candidates who name **all three** counter-metric types. Junior candidates name one and stop.

---

## 2. OKRs and "Holding a Number"

Every senior S&O hire is expected to *own* a number, not just track one. "Holding the number" means: you are accountable, you can diagnose variance in real time, and you make trade-offs to defend it.

### Test Pattern
- "Tell me about a number you owned. What did you do when you started missing it?"
- Bad answer: rerun the dashboard. Good answer: re-cut the funnel, identify the segment that broke, decide on a corrective action with a deadline, communicate the miss with attribution.

### Worked Example: Holding a Self-Serve Conversion Number
- Number owned: trial-to-paid conversion, target 18%.
- Week 1 of the miss (15.5%): segment by acquisition source — paid is at 11%, organic at 22%. Paid mix shifted 8pp toward a low-intent campaign.
- Week 2 action: pause the bad campaign, re-allocate $400K, reset target to 16.5% for the quarter, communicate the reset to the CEO with the data-backed reason. Forecast is preserved by re-allocating spend, not by hiding the miss.
- The senior signal is that you treat a missed number as a *diagnosis problem*, not a confidence problem. See [OKR Tool — Goal Completion 26%](https://www.okrstool.com/blog/okr-ownership) on why single ownership matters.

---

## 3. Goldilocks Pricing Analysis

Jason Cohen's "More or Less" framework forces a positioning choice and the operational consequences that come with it. The interview question is *not* "what price?" — it's "what's the operational profile of the company that delivers that price?"

| Strategy | Customer signal | Operational consequence |
|---|---|---|
| More for More | "I want the best, money is not the constraint" | High-touch CS, slow ship cadence, brand investment, low feature velocity, long sales cycles |
| More for Fair | "I want everything I need at a reasonable cost" | Mid-touch CS, fast feature parity, mid-sales-cycle, expansion-led GDR |
| Less for Much Less | "I just want it to work and be cheap" | Low-touch / self-serve, ruthless feature scope, high automation, support deflection |

### Worked Example: Pricing the Mid-Tier of a Vector DB
- The startup has free, $99, and $999 tiers. Middle tier is 8% of revenue.
- The candidate's job is to choose: collapse to free-vs-enterprise, or double down on the middle.
- Goldilocks lens: if the middle is "More for Fair," the supporting ops (mid-touch CSM, ramp-up automation, in-product migration tooling) need to exist. If they don't, you are *operationally* selling Less-for-Less while *pricing* More-for-Fair — that's why the tier is dead.
- The senior recommendation pairs the price call with the operational change required to support it. See [Jason Cohen — More or Less](https://longform.asmartbear.com/more-or-less/).

---

## 4. Capacity Model Design

The interview test: "build me a capacity model." Senior candidates build a model with three layers — supply, demand, and friction — and explicitly call out the friction layer.

### Layers
- **Demand**: forecast inbound work units (deals, tickets, accounts).
- **Supply**: ramped FTE * effective hours * load factor.
- **Friction**: ramp curves, attrition, leave, onboarding tax, manager:IC ratio.

### Worked Example: AE Capacity for an SMB Land Motion
- Demand: 1,200 SMB MQLs/quarter, 25% conversion to SQL = 300 SQLs.
- Supply per AE: 60 SQLs/quarter at full ramp; new AEs ramp 30/60/90/100% across 4 quarters.
- Required ramped-equivalent AEs = 300 / 60 = 5.
- Friction: 25% attrition, hiring lead time 60 days. So you need 5 + (5 * 0.25) = ~6.5 hired heads to *hold* 5 ramped-equivalent.
- Senior signal: candidates who name the friction layer get the offer. Junior candidates assume FTEs are fungible and full-velocity from day 1. See [Anaplan GTM Capacity](https://www.anaplan.com/solutions/go-to-market-capacity-planning/).

---

## 5. Build / Buy / Partner

This is a *strategic*, not a checklist, framework. The senior signal is the candidate's ability to make the call across non-financial axes (talent, velocity, distribution, optionality), not just NPV.

| Axis | Build | Buy | Partner |
|---|---|---|---|
| Time-to-value | Slowest (12–24 mo) | Fastest if integration is clean | Fastest, but bounded scope |
| Cost profile | High up-front, low marginal | High up-front + integration tax | Low up-front, recurring rev share |
| Strategic control | Maximum | Maximum after integration | Lowest |
| Talent acquisition | Slow | Fast (acqui-hire) | None |
| Distribution gain | None | Some | High (partner brings channel) |
| Optionality preserved | High | Low (committed) | High (reversible) |
| Right when… | Capability defines moat | Market is closing fast | Capability is non-core |

### Worked Example: Adding Workflow Automation to a Vertical SaaS
- Build: 18 months, $8M, deepens IP. Right if "automation" is the wedge.
- Buy: 6 months, $30M acquisition of a competitor's workflow tool, faster but cultural risk.
- Partner: 3 months, integrate Zapier/n8n, weak differentiation but proves demand.
- Senior recommendation: *partner first, build second, never buy at this stage.* The partnership tests demand and de-risks the eventual build. The buy is for later-stage when you need a defensive consolidation. See [Build vs Buy vs Partner](https://thecodev.co.uk/build-vs-buy-framework/).

---

## 6. Org Design: Spans, Layers, BU vs. Functional

The interview question is usually "draw me the org you'd build for this team in 18 months."

### Heuristics
- Span of control: 6–8 ICs per manager for high-judgment work, 8–12 for high-process work.
- Layers: every additional layer adds ~20% latency to decisions; minimize layers more aggressively in S&O than in eng.
- BU vs. functional: BUs win when GMs need single-throat-to-choke for a P&L; functional wins when expertise depth is the bottleneck.

### Worked Example: Scaling S&O from 4 to 16
- Year 0 (4): all generalist S&O reporting to a Head of S&O.
- Year 1 (10): split into Sales S&O (3), Product Ops (3), Strategic Finance/BizOps (3), all reporting to Head of S&O.
- Year 2 (16): Head of S&O becomes a VP. Sales S&O moves under CRO (functional embed). Product Ops stays in Product. BizOps reports up through a strategic-finance lead to the CFO.
- Senior signal: candidate names the trigger event for each transition (revenue size, # of BUs, # of geos), not just the headcount.

---

## 7. Operating Cadence: WBR / MBR / QBR

The Amazon-style cadence is the standard reference. The senior test is whether you can design *a different cadence* for a company with different mechanics.

### Standard Stack
- WBR: top of funnel, leading indicators, anomaly detection. 60 minutes, ~12 charts.
- MBR: cohort movement, lagging metrics catching up to WBR signals, trade-off decisions.
- QBR: strategy adherence, big bets, capital allocation, OKR re-set.
- Annual: 6-pager + budget + headcount plan.

### Worked Example: Cadence for a 200-person AI Infra Company
- WBR Mon 8 AM: API revenue, GPU utilization, top-10-account health, on-call escalations, novel-failure-mode review.
- MBR last Wed of month: cohort retention, NDR, expansion deals committed, regrettable-attrition review.
- QBR mid-quarter +2: BU strategy review, 6-pager from each BU GM, capital re-allocation.
- Annual planning Oct: trailing 9-month review, 3-year strategic narrative, 18-month capacity model, headcount + GPU spend defended top-down.
- Senior signal: the cadence is *information-flow-design*, not meeting-design. The right question is "what decision happens at this cadence that doesn't happen elsewhere?" If nothing, kill the meeting. See [Working Backwards — Operating Cadence](https://workingbackwards.com/concepts/amazon-operating-cadence/) and [Commoncog — Amazon WBR](https://commoncog.com/the-amazon-weekly-business-review/).

---

## 8. Stage-Appropriate Strategy

Senior S&O candidates are tested on whether they can match the strategy and the stage. The wrong answer at any stage is "let's do everything."

| Stage | Primary mandate | Secondary | Anti-pattern |
|---|---|---|---|
| Seed (PMF hunt) | Faster experiment cycles | Customer obsession | Capacity modeling, OKRs, formal QBRs |
| Series A/B (scale-up of working motion) | Repeatable GTM, ramp model, NDR | Hiring velocity | Premature org design, premature M&A |
| Series C/D (multi-product) | Multi-BU operating cadence, capacity model, OKR architecture | Geo expansion, partnerships | Centralizing too aggressively |
| Pre-IPO/Mature | P&L discipline, margin, predictable forecast | Capital efficiency, M&A integration | Bet-the-company strategic pivots |

### Worked Example: Wrong-Stage Strategy
- A Series A 30-person dev tools company hires a Director of S&O who builds a full WBR/MBR/QBR cadence with 40 dashboards in month 1. Result: founders feel surveilled, the team feels slowed, the strategy lead is fired in month 6. The right week-1 output for that stage is one experiment-tracking sheet, a weekly customer-call review, and a *single* health metric, not a 40-chart dashboard. See [Lenny's Newsletter — early-career navigating](https://www.lennysnewsletter.com/p/navigating-your-early-career-issue) on stage-fit.

---

## How to Use These in Interviews

- Don't lead with the framework name. Lead with the answer; reach for the framework only when the interviewer pushes for structure.
- Always close with a counter-metric or a stage-fit caveat. That's the senior signal that separates the answer from a consulting case answer.
- If asked "what's your framework?" — name *one* and apply it concretely to the company. Don't list five.
- The frameworks above are "interview-grade." The job-grade version is messier; senior interviewers know that and reward candidates who acknowledge the mess.
