# M&A, Growth, and Pricing Cases

These three case types share a structural feature: they all force you to compare a counterfactual ("what if we don't do this?") to a proposed action, with explicit synergy/risk/financial quantification. M&A is roughly 10–15% of MBB cases, growth ~10%, pricing ~5–10%. The senior-candidate move across all three is to volunteer the *"what would change your recommendation"* probe before the interviewer asks.

---

## M&A Cases

### The 5-Step M&A Framework

| Step | Question | Output |
| --- | --- | --- |
| **1. Strategic Rationale** | Why are we considering M&A vs build vs partner? | Articulated theory of value creation |
| **2. Target Attractiveness** | Is *this target* a good company? | Standalone market + financial assessment |
| **3. Synergy Quantification** | What's the deal worth above standalone? | $-quantified revenue + cost synergies |
| **4. Integration Risk** | What can go wrong? | Risk register with probability × impact |
| **5. Valuation & Recommendation** | What's it worth — should we walk? | Price range, walk-away price, go/no-go |

### Synergy Decomposition

```
Total Synergies
├── Revenue Synergies (harder to realize)
│   ├── Cross-sell to existing customer base
│   ├── New geography or channel access
│   ├── Pricing power from consolidation
│   ├── Reduced churn from broader offering
│   └── Bundle / package premium
└── Cost Synergies (easier to realize)
    ├── Headcount reduction (overlapping G&A, IT, finance)
    ├── Procurement scale (better supplier terms)
    ├── Facilities consolidation (real estate)
    ├── Technology rationalization (one ERP, not two)
    └── Manufacturing / operations consolidation
```

**The realization haircut.** Per [Bain's M&A reports](https://www.bain.com/insights/topics/mergers-and-acquisitions/), acquirers realize roughly 70% of *announced* cost synergies but only 40–50% of *announced* revenue synergies. Apply this haircut to your case math. If a candidate confidently models 100% of stated synergies, it signals naivety.

**Integration cost rule of thumb.** One-time integration costs typically equal 1–2 years of annual run-rate synergies. Model $30M annual synergy → expect $30–60M one-time integration spend.

### Integration Risks (the lens experienced hires sometimes underweight)

| Risk Category | Specific |
| --- | --- |
| Cultural | Operating cadence mismatch, decision rights, talent flight |
| Customer | Concentration overlap, customer attrition during integration |
| Operational | Systems integration (ERP, CRM, data), supply chain conflicts |
| Talent | Top-talent retention, golden handcuff design, key-employee flight in 6–18 months |
| Regulatory | Antitrust / HSR review, FDI restrictions, data sovereignty |
| Financial | Debt servicing if leveraged, FX if cross-border, accounting integration |

### M&A Worked Pattern — "Should client A acquire competitor B for $500M?"

Standard structure:

1. **Standalone value of B** (DCF or multiples): Suppose $400M.
2. **Synergy NPV:** $30M/yr cost synergies × 70% realization × 8x multiple = $168M ; $20M/yr revenue synergies × 45% × 8x = $72M ; less integration cost ($60M one-time). Net synergy NPV: $180M.
3. **Total value to A:** $400M (B standalone) + $180M (synergy) = **$580M**
4. **Price asked:** $500M. So **$80M of value capture** for A — positive, recommend yes.
5. **Walk-away price:** $580M (above which A pays too much for synergies it creates).
6. **Sensitivity:** at 50% cost-synergy realization, value drops to $530M — still positive but thin. At 30%, walk away.

### "What Would Change Your Recommendation?" — M&A Probe Pattern

| Probe | Likely Direction |
| --- | --- |
| Synergy realization is 30% not 70% | Walk away |
| Antitrust review takes 18 months | Reduce price by carrying-cost equivalent |
| Top 5 customers are common | Discount for revenue erosion |
| Key-employee retention rate falls below 80% | Withdraw — capability flight kills the case |

---

## Growth Strategy Cases

Three flavors, all common: **organic growth** (new products / new segments), **geographic expansion**, and **customer-base expansion** (cross-sell / upsell). Each has a different structure but a common parent.

### Growth Decomposition Tree

```
Revenue Growth
├── Same Customers, More Revenue (deepen)
│   ├── Cross-sell adjacent products
│   ├── Upsell / premium tier
│   ├── Increase usage / frequency
│   └── Price increases / repackaging
├── New Customers, Existing Products (widen)
│   ├── New segments (size, vertical, geography)
│   ├── New channels (DTC, retail, partnership)
│   └── New geographies
└── New Products, Any Customers (extend)
    ├── Adjacencies (logical product extensions)
    ├── White-space innovation
    └── Platform plays
```

The Ansoff Matrix (existing/new × product × market) is the textbook version of this tree. Senior candidates should mention it as vocabulary but build a case-specific version.

### Growth Case — Common Decision Patterns

| Question | What to weight |
| --- | --- |
| New product into existing customer base | Capability fit (we already serve them); cannibalization risk; CAC efficiency advantage |
| Existing product into new geography | See [`market_entry_strategy.md`](./market_entry_strategy.md) |
| Existing product into new segment | Why didn't we serve them already? Often distribution or product-market fit gap |
| New product into new market | Highest-risk quadrant; require strong strategic rationale |

### Growth Case Worked Pattern — "Premium gym chain wants to add a digital fitness app"

**Quick structure:**
- **Strategic logic:** complement to physical, retain members during travel/illness, recapture lapsed members → defensive (membership retention) + offensive (new revenue).
- **Market:** $2B US digital fitness, growing 20% post-pandemic; intense competition (Peloton, Apple Fitness+, Beachbody).
- **Capability fit:** content production yes (existing trainers); tech build no (must build or partner); brand transfers reasonably.
- **Cannibalization:** real but limited — research suggests <10% substitution if priced as add-on rather than alternative.
- **Financial:** at $20/mo for 30% of 500K members = $36M ARR; cost ~$15M/yr; positive contribution after Y2.

**Recommendation:** "Yes-build-but-partner — partner with an existing tech platform for the app infrastructure, license content from gym trainers. Position as member benefit at $5/mo upcharge rather than standalone $20 product, capturing membership defensive value while avoiding head-on competition with Peloton."

---

## Pricing Cases

Pricing cases test whether you understand the *three pricing approaches* and can choose the right one for the context.

### The Three Pricing Approaches

| Approach | Best For | Risk |
| --- | --- | --- |
| **Cost-plus** | Commodities; regulated utilities; cost-driven contracting | Leaves money on the table when value is high |
| **Competitor-based** | Mature markets with comparable benchmarks | Race-to-the-bottom; ignores differentiation |
| **Value-based** | Differentiated products; B2B with quantifiable ROI; new categories | Hard to compute; requires customer research |

The right answer in a case is almost always **value-based with competitor sanity check** — anchor on customer willingness-to-pay, validate against what alternatives cost.

### Value-Based Pricing — The Logic

> Price ≤ Customer's perceived value
> Price ≥ Cost + target margin
> Optimal price = max(profit) given demand curve

**Sub-questions to drill on:**
1. *What value does the customer perceive?* Direct $ savings, productivity, risk reduction, prestige.
2. *Quantify it.* "Customer saves $X with our product" is the input to value-based pricing. If you can't quantify, you can't value-price.
3. *Capture share of value.* Common rule: price at 25–50% of customer's quantified value, leaving the rest as their ROI.

### Price Elasticity — The Math Move

If price changes by ΔP%, volume changes by (ΔP × elasticity)%.

| Elasticity | Type | Pricing implication |
| --- | --- | --- |
| < 1 (inelastic) | Necessities, monopolies, luxury | Raise price |
| = 1 | Unit-elastic | Revenue neutral to price |
| > 1 (elastic) | Substitutes available, discretionary | Lower price (or differentiate) |

**Quick test in the interview:** if elasticity is 0.5 and we raise price 10%, volume falls 5%, so revenue rises ~4.5%. If elasticity is 2 and we raise price 10%, volume falls 20%, revenue falls ~12%. Senior candidates do this math fluidly.

### Pricing Case Worked Pattern — "B2B SaaS company considering a 30% price increase"

**Structure (quick):**
1. *Why now?* Cost inflation? Repackaging? Competitive parity?
2. *Customer willingness-to-pay analysis.* Do current customers see ROI that supports +30%?
3. *Elasticity.* What's the historical churn-on-price-change pattern? Industry data?
4. *Segmentation.* Should it be uniform, or only on certain tiers / segments?
5. *Implementation.* New customers only, grandfather existing, or all-in? Phasing?
6. *Risk.* Churn spike, competitive switching, brand damage.

**Recommendation pattern:** "Yes-conditional — implement +30% on new customers immediately, grandfather existing through current renewal cycle, then step them up +15% each renewal. Test on 1 customer cohort first. Target net price increase of +20% within 18 months. Walk-away if early churn signal exceeds 8% incremental within first 90 days."

---

## The "What Would Change Your Recommendation" Probe — Mastery Pattern

Every M&A / growth / pricing case should end with this. The goal is to demonstrate that your recommendation is *robust to the right things and sensitive to the right things*. State the key sensitivities proactively, in priority order:

> "My recommendation rests on three things:
> 1. **[Most-impactful assumption]** — if this proves false, the whole recommendation flips.
> 2. **[Important but bounded]** — if this proves wrong, magnitude changes but direction holds.
> 3. **[Watch-out]** — risk to monitor, contingency action.
>
> The first thing I'd validate post-engagement is [#1]."

This signals: you know your recommendation is conditional, you've prioritized which assumptions matter most, and you're already thinking about the validation plan. It's hallmark senior-candidate behavior.

---

## MECE Breakdowns Worth Memorizing

Don't recite these — but they're the underlying logic when you build case-specific structures.

**Growth options (Ansoff):**
| | Existing Product | New Product |
| --- | --- | --- |
| Existing Market | Penetration | Product development |
| New Market | Market development | Diversification |

**Pricing levers (3-axis):**
| Lever | Examples |
| --- | --- |
| Price level | List price up/down |
| Price structure | Subscription, usage-based, tier, bundle |
| Price discrimination | Segment, geography, time, volume |

**M&A value sources:**
| Source | Where It Comes From |
| --- | --- |
| Operational synergy | Cost out, scale, scope |
| Financial synergy | Tax, leverage, capital allocation |
| Strategic synergy | Capability, market position, optionality |
| Mispricing | Buying below intrinsic value |

---

## Common Pitfalls Across All Three Case Types

| Pitfall | Where it shows up | Fix |
| --- | --- | --- |
| Modeling 100% synergy realization | M&A | Apply 70% / 50% rule |
| Forgetting integration cost | M&A | 1–2x annual run-rate as one-time |
| "Yes, grow there" without segmentation | Growth | Always specify *which* customer / product / geo first |
| Ignoring cannibalization | Growth (especially adjacencies) | Always model substitution from existing |
| Cost-plus pricing in a value-rich market | Pricing | Default to value-based unless commoditized |
| Single-point price recommendation | Pricing | Provide a range with sensitivity |
| No competitive reaction modeling | All three | Year 1 vs Year 2–3 with response |

---

## Sources

- [M&A Case Interview Framework: Step-by-Step — Road to Offer](https://www.roadtooffer.com/blog/m-and-a-case-framework)
- [Deep dive into M&A synergies — The Thinksters](https://thethinksters.com/deep-dive-into-ma-synergies-a-complete-guide-for-interview-preparation/)
- [Synergy Case Interview - Revenue vs Cost Synergies — CaseBasix](https://www.casebasix.com/pages/synergy-case-interview-synergies)
- [Pricing Case Interview Guide — CaseBasix](https://www.casebasix.com/pages/pricing-case-interview-guide)
- [How to approach pricing consulting case interviews — IGotAnOffer](https://igotanoffer.com/blogs/mckinsey-case-interview-blog/pricing-case-framework)
- [Pricing case interviews — RocketBlocks](https://www.rocketblocks.me/blog/pricing-case-interviews.php)
- [Pricing Strategy Cases: Cost-Based, Value-Based & Competitive — Road to Offer](https://www.roadtooffer.com/blog/pricing-strategy-cases)
