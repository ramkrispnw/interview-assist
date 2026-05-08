# Operations and Cost-Cutting Cases

Operations cases are the bread-and-butter of McKinsey OPI (Operations Practice), BCG Operations, and Bain Performance Improvement. They're roughly 10–15% of cases overall but a much higher share if you target ops practice specifically. They differ from strategy cases in two ways: (a) the answer is almost always *quantitative-with-an-implementation-plan*, not just "yes/no enter," and (b) the constraints (capacity, lead time, fixed cost) actively shape the solution rather than just being context. This file covers four flavors: process improvement, supply chain, capacity / forecasting, and cost-cutting / turnaround.

---

## Operations Case Sub-Types

| Type | Typical Prompt | What's Tested |
| --- | --- | --- |
| **Process improvement** | "Manufacturing line yield is 80%, we want 95%" | Bottleneck analysis, throughput math |
| **Supply chain** | "Should we move our factory from China to Mexico?" | Cost structure, lead time, risk |
| **Capacity / forecasting** | "Will we have enough warehouse capacity in 3 years?" | Throughput forecast, sensitivity |
| **Cost cutting** | "Reduce SG&A by 25% in 12 months" | Cost decomposition, organizational impact |
| **Turnaround** | "Company is cash-burning, runway is 9 months — what do we do?" | Triage, prioritization, sequencing |

---

## The Operations Case Mental Model

For most operations cases, ask three questions in order:

1. **What's the bottleneck?** In any process or supply chain, one constraint dominates. Identify it before optimizing anything else (Theory of Constraints).
2. **What's the unit economics?** Cost per unit, time per unit, error rate per unit — operations cases are won on per-unit math.
3. **What's the trade-off?** Operations decisions almost always involve trade-offs (cost vs speed, quality vs throughput, flexibility vs efficiency). Name the trade-off explicitly.

If you don't say the words "bottleneck" and "trade-off" somewhere in the case, you're probably solving it wrong.

---

## Process Improvement Cases

**The structure:**

```
Process Performance
├── Throughput / Cycle time
│   ├── Step time analysis (where does time go?)
│   ├── Bottleneck identification (slowest step = system speed)
│   ├── Wait time / WIP queues
│   └── Setup / changeover time
├── Yield / Quality
│   ├── First-pass yield by step
│   ├── Defect modes (Pareto)
│   ├── Rework cost (often 2–4× initial cost)
│   └── Scrap rate
├── Cost
│   ├── Labor cost per unit
│   ├── Material cost per unit (incl. waste)
│   ├── Equipment / overhead allocation
│   └── Fixed cost amortization (utilization)
└── Flexibility
    ├── Changeover speed
    ├── Mix capability
    └── Volume scalability
```

**The bottleneck math:** If steps A → B → C have throughput rates of 100/hr, 60/hr, 90/hr, total throughput is 60/hr (slowest step). Doubling step C does *nothing* to total throughput. Doubling step B raises throughput to 90/hr (next bottleneck = C). This compounding logic is the central skill in process cases.

**Worked mini-example — "Auto parts manufacturer wants to double output without new capex":**
- Identify the bottleneck step (typically 1–2 steps with utilization >90% are the constraint)
- Quantify gain from de-bottlenecking (often 20–40% throughput from re-balancing)
- Test alternatives: 3-shift operation on bottleneck only, parallel station, micro-capex on the constraint
- Recommendation: rarely "buy new line." Almost always "re-balance + minor capex on bottleneck."

---

## Supply Chain Cases

**Common case prompts:**
- "Should we relocate manufacturing from country A to B?"
- "How do we reduce inventory by 30% without service-level loss?"
- "Should we vertically integrate suppliers?"

**The structure:**

```
Supply Chain Decision
├── Cost
│   ├── Production cost (labor, materials, energy)
│   ├── Transportation (freight, fuel)
│   ├── Inventory carrying cost (capital + storage + obsolescence ~25%/yr)
│   └── Tariffs / duties
├── Service
│   ├── Lead time (impacts inventory, customer service)
│   ├── Reliability / OTIF
│   └── Flexibility (mix, volume changes)
├── Risk
│   ├── Geographic concentration
│   ├── Geopolitical / trade
│   ├── Single-source dependencies
│   └── Climate / disruption
└── Strategic
    ├── IP / capability protection
    ├── Customer-proximity needs
    └── Sustainability / regulatory
```

**The classic relocation case math:**

| Component | Country A (current) | Country B (proposed) |
| --- | --- | --- |
| Labor cost / unit | $5 | $3 |
| Material cost / unit | $20 | $20 |
| Transportation to market | $1 | $4 |
| Tariff / duty | $0 | $2 |
| **Total cost / unit** | **$26** | **$29** |
| One-time relocation cost | — | $50M |
| Lead time | 2 weeks | 6 weeks |
| Inventory required (at $30 carrying / yr / unit) | 2 wks WIP | 6 wks WIP |
| Inventory carrying cost / yr | $300K | $900K |

Despite labor savings, total landed cost is *higher* — and inventory cost compounds it. This is the classic "China-to-Mexico" or "Mexico-to-Vietnam" trap: the obvious labor arbitrage doesn't survive transport + tariff + inventory.

**Recommendation pattern:** "No, do not relocate on cost grounds — but reconsider if (a) labor inflation in country A continues at >5%/yr, or (b) tariff regime shifts, or (c) lead-time-sensitive products can be split into nearshore + offshore mix."

---

## Capacity / Forecasting Cases

**Typical prompt:** "We're at 80% capacity utilization today, growing 15%/yr. Do we need a new facility?"

**The math:**
- Today: 80% × 100 capacity = 80 demand
- Year 3 demand: 80 × 1.15³ ≈ 122 — exceeds 100 capacity in Year 2 (at ~92), needs investment
- New facility lead time: 24 months (typical for industrial)
- Decision: must commit *now* even though shortage is 18 months out

**The senior move:** decompose the *uncertainty*. Don't model just one growth rate — model 3 scenarios (10%, 15%, 20%) and identify which decision is robust. Often the answer is "build now if capacity-add costs <X, defer if >X" because capex is asymmetric.

---

## Cost-Cutting Cases

These are increasingly common in 2025–2026 given the macro environment. Two flavors: **target-driven** ("cut SG&A 25%") and **diagnostic** ("we're 20% over peer cost benchmarks, why?").

### Cost-Cutting Decomposition

```
Total Cost
├── Direct (COGS)
│   ├── Materials → procurement, vendor, mix, waste
│   ├── Labor (direct) → productivity, automation, offshoring
│   └── Manufacturing overhead → utilization, scrap
├── SG&A
│   ├── Selling → sales force productivity, channel mix
│   ├── G&A → finance, HR, IT, legal, real estate
│   └── Marketing → ROAS, mix, agency fees
└── R&D
    └── Project portfolio prioritization
```

### The Six Cost-Cut Levers (use in order of cost-benefit)

| Lever | Speed | Magnitude | Org impact |
| --- | --- | --- | --- |
| 1. Demand management ("do less") | Fast | Medium | Low if done right |
| 2. Spec / scope reduction | Fast | Medium | Low |
| 3. Vendor renegotiation / consolidation | Medium | Medium-large | Low |
| 4. Process redesign | Slow | Large | High |
| 5. Org restructuring (layoffs) | Slow + costly | Large | Very high |
| 6. Outsourcing / offshoring | Slow | Large | High |

**The senior move:** sequence them. "Fast/low-impact first to fund the slow/high-impact later." Don't lead with layoffs unless the prompt forces it.

### Which Costs to Cut — The MECE Framework

Two MECE cuts to apply:

**Cut 1 — Strategic relevance × Cost size:**

| | Low Cost | High Cost |
| --- | --- | --- |
| Core to differentiation | Protect | Carefully optimize |
| Not core | Eliminate fast | Aggressively cut |

**Cut 2 — Effort to cut × Magnitude:**

| | Low effort | High effort |
| --- | --- | --- |
| Low magnitude | Quick wins (do all) | Skip — not worth it |
| High magnitude | Top priority | Sequence later |

### Worked Cost-Cut Case — "Industrial conglomerate needs 20% SG&A reduction in 18 months"

**Quick decomposition:**

| SG&A line | % of SG&A | Cut potential | First-pass approach |
| --- | --- | --- | --- |
| Real estate | 20% | 30–40% | Hybrid work, footprint reduction |
| IT / systems | 15% | 20–30% | License rationalization, consolidation |
| Finance / shared services | 15% | 20–30% | Offshore, automation |
| Sales force | 25% | 10–20% | Productivity, segment-based reorg |
| Marketing | 10% | 20–30% | Agency consolidation, channel mix |
| Other (legal, HR, etc.) | 15% | 15–20% | Org delayering |

**Roll-up:** weighted-average ~22% reduction achievable with the above. Just clears the 20% target.

**Sequencing:**
- Months 0–3: real estate (sublease decisions), license rationalization, agency cut
- Months 3–9: shared-services offshoring, marketing channel rebalance
- Months 9–18: sales force restructuring, org delayering

**Recommendation:** "Yes, 20% is achievable. Sequence quick wins first to fund the harder structural moves. Two risks to manage: (a) sales force restructuring during the same period as cost-out elsewhere creates morale risk — stagger by 6 months; (b) IT consolidation may slow if M&A pipeline activates, build optionality into vendor contracts."

---

## Turnaround Cases

Distinguish from cost-cutting: turnaround is *survival* mode (cash runway <12 months), not optimization. Different rules apply.

### Turnaround Sequence (the order matters)

1. **Cash triage.** What's the runway? Where's the bleed? Stop unnecessary outflows immediately.
2. **Stabilize core.** Identify the profitable core; protect it. Cut peripheral aggressively.
3. **Restructure debt / capital structure.** Renegotiate or refinance.
4. **Operational restructure.** Layoffs, asset sales, exit non-core businesses.
5. **Strategic reset.** Once stabilized, reset the value proposition.

The mistake junior candidates make: jumping straight to step 5 (strategy) when the company has 6 months of cash. Wrong sequence.

### Turnaround Worked Pattern — "Mid-size retailer, 8 months cash runway, 200 stores, declining SSS"

**Triage decisions (Day 0–30):**
- Pause all non-essential capex
- Hold inventory buys to existing levels (let it draw down)
- Freeze hiring; layoffs by Day 60
- Identify bottom-50 stores by 4-wall contribution; close on 90-day notice

**Stabilize (Months 1–6):**
- Top-100 stores generate 80% of profit — protect
- Cut HQ headcount 30% (remove duplication, contract roles)
- Renegotiate top-3 vendor terms (extended payment, volume discount)

**Restructure (Months 4–9):**
- Refinance senior debt or consider rescue capital
- Sell non-core: distribution center, e-com platform IP, lease assignments

**Reset (Months 9+):**
- New positioning around top-100 store strategy
- E-com investment if cash returns

**Hard truth in turnaround cases:** the recommendation will involve layoffs, store closures, vendor concessions. Senior candidates name these clearly without flinching, while also addressing the human and reputational risk. Avoiding the hard call signals weakness.

---

## Common Pitfalls

| Pitfall | Why it kills | Fix |
| --- | --- | --- |
| Optimizing non-bottleneck | Wastes effort | Identify constraint first |
| Cost out without service / quality lens | Often increases total cost | Always check service trade-off |
| Average analysis only | Hides outliers driving most cost | Always Pareto / segment |
| Forgetting one-time costs | Makes payback look better than it is | Include integration / transition cost |
| Org change as first lever | High risk, slow, costly | Sequence: easy first, structural last |
| Skipping the trade-off statement | Sounds shallow | Name the trade-off explicitly |
| Average rate, not marginal | Wrong for capacity decisions | Marginal cost on next unit, not blended |

---

## What MBB Operations Practices Actually Look For

Per public statements from McKinsey OPI and BCG Operations recruiters (Management Consulted, LinkedIn posts):

- **Quantitative fluency under pressure.** Not arithmetic — sequenced math (utilization × capacity × yield × cost) without losing thread.
- **Hands-on credibility.** "Have you stood on a factory floor / been in a DC / read a P&L of a single store?" Operations cases reward operational realism.
- **Constraint-thinking.** TOC, queueing, cycle-time intuition. *Where does the system slow down?*
- **Implementation orientation.** A great strategy recommendation that ignores change management or sequencing is *not* a great recommendation in operations.

For experienced hires from a non-ops background, signal these by referencing operational details from your past work: throughput, cycle time, yield, or cost-per-unit metrics from your industry.

---

## Sources

- [Operations Case Interview Guide — CaseBasix](https://www.casebasix.com/pages/operations-case-interview-guide)
- [Operations Case Study Interview — IGotAnOffer](https://igotanoffer.com/en/advice/operations-case-interview)
- [Operations Case Interview — Management Consulted](https://managementconsulted.com/operations-case-interview/)
- [Supply Chain Case Interview Guide — CaseBasix](https://www.casebasix.com/pages/supply-chain-case-interview-guide)
- [Supply chain case interviews — RocketBlocks](https://www.rocketblocks.me/blog/supply-chain-case-interviews.php)
- [Operations & Cost Optimization Framework — Road to Offer](https://www.roadtooffer.com/blog/operations-cost-framework)
- [How to Solve a Supply Chain Case Study Interview — My Consulting Offer](https://www.myconsultingoffer.org/case-study-interview-prep/supply-chain-case-interview/)
