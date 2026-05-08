# Profitability Cases

The single most common case type at MBB — roughly 30–40% of all cases per Management Consulted's data, and even higher for interviewer-led McKinsey cases. The prompt is almost always a variant of *"Profits dropped X%, why?"* or *"How do we improve margin by Y points?"*. The skill being tested is your ability to decompose Revenue – Cost in a hypothesis-driven way, isolate the moved variable, and pivot fluidly between leading and lagging indicators.

---

## The Canonical Decomposition Tree

Memorize this *structure*, not as a script, but so you can sketch it in seconds and choose which branch to drive down based on the prompt.

```
Profit (or Margin)
├── Revenue
│   ├── Price
│   │   ├── List price / sticker
│   │   ├── Realized price (after discounts, promos)
│   │   ├── Mix (premium vs budget SKU mix)
│   │   └── Channel mix (DTC vs wholesale)
│   └── Volume
│       ├── # Customers
│       │   ├── New customer acquisition
│       │   ├── Existing retained
│       │   └── Churned / lost
│       │   = Market size × Market share
│       ├── Purchase frequency (visits/year)
│       └── Units per purchase (basket size)
└── Cost
    ├── Variable Cost (per unit)
    │   ├── COGS / raw materials
    │   ├── Direct labor
    │   ├── Distribution / shipping
    │   ├── Sales commissions
    │   └── Payment processing
    └── Fixed Cost
        ├── Rent / occupancy
        ├── Salaried headcount (G&A, R&D)
        ├── Depreciation / amortization
        ├── Insurance
        └── Marketing (mostly fixed in short run)
```

A common 4th branch: **Other Income / One-Time Items** — write-downs, FX, restructuring charges, gain/loss on sale. Always worth mentioning to be MECE, even if you de-prioritize it.

---

## The Diagnostic Sequence (Profits-Down Case)

Don't decompose symmetrically — *find the moved variable first*.

1. **Establish baseline.** "Has revenue moved or has cost moved? Or both?" Ask for a P&L delta if you can.
2. **If revenue moved** — is it price or volume? Get unit/price split.
3. **If price moved** — is it list price, realized price (discounting up), or mix shift?
4. **If volume moved** — is it customer count (acquisition or churn?), frequency, or basket size?
5. **If cost moved** — is it variable (per-unit shifted) or fixed (overhead absorbed differently)?
6. **External vs internal.** Has the *industry* moved? Competitor pricing? Input costs? Or is this idiosyncratic to the client?

The worst answer to "why did profits drop" is "let me consider revenue and cost equally" — that's structure without hypothesis. The right answer is "the prompt mentioned flat sales, so I want to start on the cost side, specifically variable cost…" — that's structured *and* hypothesis-driven.

---

## Leading vs Lagging Indicators (The Senior Distinction)

Senior candidates are expected to know the difference and to push the conversation toward leading indicators when the case allows.

| Lagging | Leading |
| --- | --- |
| Revenue, profit | Pipeline value, customer signups |
| Customer churn (after they leave) | NPS, engagement decline, support tickets |
| Market share | Win rate on competitive deals, share of voice |
| Gross margin | Input cost forwards, supplier contract terms |
| EBITDA | Operating leverage on next-quarter volume |
| Customer count | New-account activation rate, time-to-first-value |

**Why this matters in the interview:** when you've diagnosed a lagging indicator (revenue down 20%), the next question is *"what leading indicator could we have monitored to catch this earlier?"* — and proposing one signals that you think operationally, not just analytically.

---

## Internal vs External (The Other Senior Distinction)

Always ask: has the *industry* done what the client has done?

- **Industry-wide decline + client decline** = macro / category problem. Recommendation tilts toward defensive (cost cut, share consolidation).
- **Industry growth + client decline** = market share loss. Diagnose competitor moves, customer switching, internal execution.
- **Industry decline + client growth** = client is gaining share through some advantage. Recommendation: protect the advantage and possibly invest counter-cyclically.
- **Industry growth + client growth, but margins compressed** = likely cost / mix problem despite revenue tailwind.

The 4-quadrant question is one of the highest-leverage clarifying questions to ask 2 minutes into a profitability case.

---

## Worked Case 1 — "European Airline, profits down 25% YoY despite stable passenger numbers"

**Step 1 — Restate / clarify:**
"So passenger volume is flat, but EBITDA / net profit is down 25%. I'd want to confirm: are we looking at the airline's total business or a specific segment (long-haul, short-haul, cargo)? And is this a 1-year drop or a sustained trend?"

Interviewer: total business, 1-year drop, all geographies.

**Step 2 — Top-down structure (~30 seconds):**
"Profit is revenue minus cost. Volume is flat, so revenue is moving on price (yield per seat, RASK) or mix (cargo / ancillary), or cost is moving — most likely fuel, labor, or maintenance, since those are the big lines for an airline. I'd start with cost because the magnitude of profit drop with stable volume strongly suggests cost inflation. Specifically I'd test fuel first."

**Step 3 — Drive down the cost branch:**

| Cost line | % of airline cost (typical) | YoY hypothesis |
| --- | --- | --- |
| Fuel | 25–30% | Highly volatile, oil up Q3 → likely culprit |
| Labor (pilots, crew, ground) | 25% | Union renegotiation? |
| Maintenance | 10% | Aircraft age? |
| Aircraft ownership / leasing | 12% | Stable usually |
| Airport fees / handling | 10% | Tied to volume — should be flat |
| Other | 15% | |

If fuel is up 30% and fuel is 25% of cost, that's a ~7.5pp cost inflation on revenue — could explain most of the 25% profit drop on a thin-margin business.

**Step 4 — Validate hypothesis with data ask:**
"Can I see fuel cost per available seat-kilometer (CASK) YoY?"

Suppose answer: fuel CASK up 30%, all other CASK lines flat or +1–2%.

**Step 5 — Recommendation (top-down):**
"The 25% profit decline is driven primarily by fuel cost inflation, not operational decline. Three things I'd evaluate:
1. **Hedging program review** — how much of fuel exposure was hedged and at what duration?
2. **Yield management response** — can a fuel surcharge or fare increase be passed through? Industry has historically captured ~50% of fuel inflation in fare via lagged repricing.
3. **Fleet efficiency mix** — accelerate retirement of older, less fuel-efficient aircraft if economics support.

Risk to the recommendation: if fuel reverses in the next quarter, surcharge moves are reputationally costly to reverse. I'd structure pricing as a temporary surcharge with a sunset trigger."

---

## Worked Case 2 — "B2B SaaS company tripled customer count over 3 years, still missing operating margin targets"

**Step 1 — Restate / clarify:**
"So customer count tripled — that's volume. But operating margin hasn't expanded the way SaaS typically does with scale. So either revenue per customer is falling, or costs are scaling proportionally rather than sub-linearly. SaaS unit economics typically improve with scale because gross margin is high (~70–80%) and S&M ratio falls as customer base matures."

**Step 2 — Hypothesis going in:**
"Two leading hypotheses: (a) customer mix shifted down-market (smaller deal sizes diluting ARPC), or (b) S&M and customer success spend scaled with the new logos faster than expected. I'd want to see ARR per customer trend, then S&M as % of revenue."

**Step 3 — Data ask & decomposition:**

Interviewer reveals: total ARR went from $50M → $90M over 3 years. Customer count went from 500 → 1,500.

| Metric | Year 0 | Year 3 | Change |
| --- | --- | --- | --- |
| Customers | 500 | 1,500 | 3.0x |
| ARR ($M) | 50 | 90 | 1.8x |
| ARR per customer | $100K | $60K | -40% |
| Headcount | 200 | 600 | 3.0x |
| Cost per HC ($K) | 200 | 200 | flat |
| Total cost ($M) | 40 | 120 | 3.0x |
| Operating margin | +20% | -33% | collapsed |

**Diagnosis:**
"Two compounding problems. First, ARPC dropped 40% — they grew by adding smaller customers, not bigger ones, so revenue grew slower than logo count. Second, cost scaled linearly with logo count — they hired in CS and AE proportional to customers, but smaller customers don't support that cost. The math: $60K ARR per customer can't profitably support a fully-loaded $80K CSM allocation."

**Step 4 — Recommendation:**
"Three plays in priority order:
1. **Tier the cost-to-serve.** Smaller customers (<$50K ARR) should move to digital / pooled CSM model, not 1:1. Target: cut CS cost-to-serve on the bottom segment by 60%.
2. **Reprioritize sales motion.** Sales team is incented on logos, not ACV. Shift comp to reward larger deals; consider segment-based AE specialization.
3. **Pricing repackaging.** Look at whether the entry-tier offering is structurally underpriced — common in PLG-to-sales transitions. Test +20% on entry tier with grandfathering.

What would change my recommendation:
- If small-customer NDR is >130%, the strategy is *not* cost-cut but accelerate land-and-expand — they'll grow into profitable accounts.
- If R&D is a disproportionate cost share (>40%), the diagnosis shifts to product investment phase, not GTM efficiency."

---

## The "What Would Change Your Recommendation" Probe

Interviewers often end profitability (and any strategy) cases with this. Senior candidates should pre-emptively volunteer it before being asked. Two formats:

**Format 1 — Variable sensitivity:**
"My recommendation assumes fuel stays elevated. If fuel reverses below $X, I'd reverse the surcharge and reassess hedging instead."

**Format 2 — Counterfactual scenario:**
"If we found that the small-customer NDR was actually 140% rather than the 95% I assumed, the recommendation flips — we should *accelerate* small-customer acquisition, not cut cost-to-serve. So that's the first data point I'd want to validate."

This signals: you know your recommendation is conditional, you've thought about the sensitivities, and you're not over-claiming certainty. It's a hallmark of senior thinking and is explicitly looked for at EM/Principal level interviews.

---

## Common Pitfalls

| Pitfall | Why it kills | Fix |
| --- | --- | --- |
| Symmetric structure (revenue *and* cost both 50%) | No hypothesis | Pick the side that moved, drive down |
| Ignoring industry / external context | "Internal-only" diagnosis often wrong | Always ask: has the industry moved? |
| Confusing % point and % change | "Margin fell 5 points" ≠ "margin fell 5%" | Be precise; if margin was 20% and is now 15%, that's a 25% relative decline (5/20) and a 5pp absolute decline |
| Over-investing in cost detail when revenue is the issue | Wasting case time | If volume is flat, drive cost; if cost is stable, drive revenue |
| Forgetting unit economics in B2B | Treating customer count as the metric | ARR/customer, NRR, CAC payback are the right SaaS metrics |
| No quantification | "Costs are higher" | Always: "Costs are higher *by X%*, contributing *Y%* of the profit decline" |

---

## Profitability Sub-Patterns to Watch For

| Sub-pattern | Signal | Common cause |
| --- | --- | --- |
| Margin compression with revenue growth | Top-line up, EBITDA flat | Cost growing faster than revenue — usually mix shift or input inflation |
| Volume up but profit down | Customer count up, margin per customer down | Down-market mix shift OR price pressure from larger volume buyers |
| Revenue flat, profit collapsed | Volume + price both flat | Cost-side: usually fixed cost leverage going wrong, or input shock |
| Profit down but only in one segment | Segment-level data shows divergence | Competitive entry in that segment OR product line failure |
| Profit down only in one geography | Geographic data shows divergence | Currency, regulation, local competitor, or distribution issue |

Each sub-pattern has a different recommended path — recognizing the pattern in the first 2 minutes saves you the next 20.

---

## Sources

- [Profitability Case Interview: Step-By-Step Guide (2026) — Hacking the Case Interview](https://www.hackingthecaseinterview.com/pages/profitability-case-interview)
- [Profitability Framework For Case Interviews & 7 Examples — Slide Science](https://slidescience.co/profitability-framework/)
- [6 Variants of Profitability Framework — MConsultingPrep](https://mconsultingprep.com/profitability-case-framework)
- [Profitability case interview questions — RocketBlocks](https://www.rocketblocks.me/blog/profitability-case-questions.php)
- [Profitability Case Interview: How to Solve It in 2026 — StrategyCase](https://strategycase.com/profitability-case-interview/)
- [Profitability Framework: Revenue & Cost Breakdown — Road to Offer](https://www.roadtooffer.com/blog/profitability-framework)
