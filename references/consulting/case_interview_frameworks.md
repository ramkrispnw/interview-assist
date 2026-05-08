# Case Interview Frameworks (MBB + Tier-2)

The canonical frameworks every consulting candidate is expected to know — but the meta-rule matters more than the list. At MBB, naming a framework upfront is a fail signal. The interviewer wants a *case-specific* structure that draws on framework vocabulary, not a recited template. This file covers the seven frameworks you need fluent (Profitability, 3Cs, Porter's 5 Forces, 4Ps/Marketing Mix, Value Chain, Capability/Customer/Cost/Competitor, Issue Tree/MECE), when to use each, the most common pitfalls, and a worked mini-example for each.

---

## The Meta-Rule: Don't Pick a Framework Before Clarifying the Case

The single biggest fail signal at MBB is "framework dumping" — saying "I'd use the 3Cs framework" before you've understood the question. This signals memorized template, not thinking. According to [Hacking the Case Interview](https://www.hackingthecaseinterview.com/pages/case-interview-frameworks), the McKinsey explicit guidance to interviewers is to penalize candidates who name frameworks.

What to do instead — the 60–90-second opening sequence:

1. **Restate the prompt in your own words** ("So the client is X, they want Y, the success metric is Z — is that right?")
2. **Clarify objectives** ("Are we optimizing for profit, share, time-to-market, or something else?")
3. **Ask 2–3 high-value clarifying questions** (business model, geography, time horizon — *not* easy facts you should infer)
4. **Take 60–90 seconds of silent structuring** (this pause is expected; don't fill it with words)
5. **Lay out a top-down structure** in 3–4 buckets, signposting *why* those buckets matter for *this* case

The buckets you reach for *will* often resemble a textbook framework — but you assemble the pieces case-by-case. Strategy& and McKinsey partners commonly describe this as "frameworks as vocabulary, not script."

| Signal | What it Says About You |
| --- | --- |
| "I'll use the profitability framework" | Memorized; junior; templated |
| "Profit is revenue minus cost. Given the prompt is about declining margin despite stable volume, I want to start on the cost side, specifically..." | Hypothesis-driven; case-specific; senior |

---

## 1. Profitability Framework (Revenue – Cost)

**When to use:** Profitability decline, margin compression, "why are profits down" — the single most common case type at MBB. Roughly 30–40% of all cases per Management Consulted data.

**The decomposition:**

```
Profit = Revenue - Cost
  Revenue = Price × Volume
    Price: list price, realized price, mix, discounts
    Volume = Customers × Purchase Frequency × Units per Purchase
      Customers = Market size × Market share
                = New + Existing - Churned
  Cost = Fixed + Variable
    Fixed: rent, salaried headcount, depreciation, insurance
    Variable: COGS, hourly labor, shipping, transaction fees, commissions
```

**Common pitfalls:**
- Going straight to cost when prompt suggests revenue (or vice versa) without first asking which side has moved
- Forgetting to ask about *competitor / industry* movement before diagnosing internal-only causes
- Decomposing too symmetrically — if the case is clearly a price-volume problem, deep on revenue and treat cost as secondary

**Worked mini-example — "A regional grocery chain's EBITDA fell 15% YoY despite flat sales":**
> Profit moved but revenue didn't, so this is a cost story. Costs decompose into COGS, labor, occupancy, and overhead. COGS is the largest line for a grocer (~70% of revenue), so I'd start there — has there been input inflation, supplier change, or shrinkage? Then labor (second-largest), where minimum wage changes or staffing levels are the usual culprits. I'd want to see a YoY P&L line by line to confirm the hypothesis.

---

## 2. 3Cs (Customer / Competition / Company)

**When to use:** "Should we…?" strategic questions where the answer depends on understanding the situation broadly before drilling in. Market entry, new product, growth strategy. Frequently used as the *outer shell* for a structure that then plugs in profitability or 4Ps inside.

**The structure:**
- **Customer:** segments, needs, willingness to pay, behavior trends, switching costs
- **Competition:** who, share, capabilities, likely response, threat of new entrants
- **Company:** capabilities, financial health, cost position, brand, distribution

**Common pitfalls:**
- Treating it like a checklist instead of weighting the C that drives the decision
- Missing **Context / Macro** — many practitioners now teach 4Cs (adding Context: regulatory, macro, technology shifts) for completeness
- Stopping at the 3 buckets without sub-branches — you're expected to go 2 levels deep

**Worked mini-example — "A premium coffee chain considering launching a budget sub-brand":**
> Customer: Are existing customers price-sensitive? Is there an unmet sub-segment? Do they cross-shop with budget chains?
> Competition: Is the budget segment fragmented or dominated? How would Dunkin / McCafé react? Could a new entrant respond fast?
> Company: Do we have the operational capability to serve a budget format? Will it cannibalize the premium brand? Distribution fit?
> Hypothesis going in: budget sub-brand likely cannibalizes more than it captures unless serving a meaningfully different geographic or demographic segment.

---

## 3. Porter's Five Forces

**When to use:** Industry attractiveness questions ("should we enter this market?", "why are returns in this industry compressed?"). Less common as a primary structure in MBB cases — more often a diagnostic input to a market entry or M&A recommendation.

**The five forces:**
1. **Threat of new entrants:** capital requirements, regulation, brand power, switching costs
2. **Bargaining power of suppliers:** concentration, switching cost to alternative supplier
3. **Bargaining power of buyers:** concentration, price-sensitivity, ability to integrate backward
4. **Threat of substitutes:** functional alternatives, relative price-performance
5. **Competitive rivalry:** number of competitors, growth rate, exit barriers, differentiation

**Common pitfalls:**
- Treating it as an academic exercise. In a case interview, you must connect each force to a *recommendation* implication — not just describe.
- Missing the "sixth force": complementors / regulation / technology disruption. Mention you'd consider these.
- Using it for a clearly internal problem (cost cutting, ops). Wrong tool.

**Worked mini-example — "Is the US airline industry structurally attractive?":**
> Rivalry: high (commodity service, high fixed cost, hub overlap) — negative.
> Suppliers: very concentrated (Boeing/Airbus duopoly, oil markets, pilot unions) — negative.
> Buyers: low individual power but commoditized via metasearch — moderately negative.
> Substitutes: rail (limited US), Zoom (post-2020 business travel) — moderate.
> New entrants: high capital + slot scarcity — positive (one of the few protective forces).
> Conclusion: Industry is structurally unattractive (consistent with historical industry ROIC near or below cost of capital).

---

## 4. 4Ps / Marketing Mix (Product, Price, Place, Promotion)

**When to use:** New product launch, marketing strategy, brand positioning, go-to-market cases. Best as a *sub-branch* under a broader structure (e.g., under "Company" in 3Cs or "Capability" in market entry).

**The 4Ps:**
- **Product:** features, quality, packaging, breadth, brand
- **Price:** list price, discounts, financing, value-based vs cost-plus
- **Place (Distribution):** channels, geographic coverage, e-com vs retail, partnerships
- **Promotion:** advertising, sales promotion, PR, direct sales, content

Some practitioners extend to 7Ps (adding People, Process, Physical Evidence) for services. **4Cs** is a customer-centric reframe: Customer Solution, Cost-to-Customer, Convenience, Communication.

**Common pitfalls:**
- Using it as a primary case structure for non-marketing problems
- Forgetting profitability check inside Price (margin not just price level)
- Treating Promotion as "advertising spend" when sales force / channel incentives are often more important in B2B

**Worked mini-example — "A consumer electronics brand wants to launch in India":**
> Product: Do existing SKUs need adaptation (voltage, language, regional taste)? Which 2–3 SKUs lead?
> Price: Indian market price-points are 30–50% below US for comparable category — does cost structure support? Local competition pricing?
> Place: Modern retail (~10%), traditional kirana (~70%), e-com fast-growing (~20%) — channel mix decision is the central question.
> Promotion: digital-first given demographic and infrastructure; cricket sponsorships; influencer; festival timing (Diwali).

---

## 5. Value Chain (Porter)

**When to use:** Operations/cost cases, integration questions, "where does the company create vs lose value?". Common at McKinsey OPI and BCG operations.

**Primary activities:**
- Inbound logistics → Operations → Outbound logistics → Marketing & Sales → Service

**Support activities:**
- Firm infrastructure, HR, Technology, Procurement

**Common pitfalls:**
- Listing every link without identifying the 1–2 that drive most cost or differentiation
- Missing benchmarking — value chain analysis is most powerful when you compare each link to a competitor or industry benchmark

**Worked mini-example — "A vertically integrated coffee retailer thinking about outsourcing roasting":**
> Roasting sits between procurement (green coffee bean buying) and operations (in-store brewing). Question: does in-house roasting create proprietary product differentiation worth its capital + complexity, or is it a parity activity better outsourced? Compare to peers — Starbucks roasts in-house (brand-defining), most regional chains do not. Decision driver: does the customer perceive a difference?

---

## 6. Capability / Customer / Cost / Competitor (4C — internal-strategy variant)

**When to use:** Strategic posture questions — "should we double down here, exit, or change positioning?". Differs from the marketing 4Cs (Customer Solution / Cost / Convenience / Communication).

| Lens | Question |
| --- | --- |
| Capability | What can we uniquely do? Where do we lack? |
| Customer | What do they want, will they pay, are they loyal? |
| Cost | What's our cost position vs alternatives? |
| Competitor | Who else is here, what's their move next? |

This is essentially a senior-level reframing of the 3Cs that emphasizes capability fit — useful for experienced-hire cases where the interviewer expects strategic perspective, not textbook structure.

---

## 7. Issue Tree + MECE

**When to use:** Always. This is not optional. Issue trees are the *meta-tool* that organizes any of the above. MECE — Mutually Exclusive, Collectively Exhaustive — is the quality bar.

**Issue tree construction:**
- Top node: the case question
- Level 1: 3–4 mutually exclusive branches (each addresses part of the question; together they cover 100%)
- Level 2+: drill down on the branches your hypothesis points to first

**MECE quality check:**
- **Mutually Exclusive:** no branch overlaps with another (revenue and price are *not* ME — price is a sub-branch of revenue)
- **Collectively Exhaustive:** the branches together cover the full problem (don't drop "external/macro" if the question allows it)

**Common pitfalls:**
- Branches that are conceptually overlapping ("growth strategy / new product launch / international expansion" — new product launch and international expansion are both forms of growth strategy)
- Branches that aren't really exhaustive — easy to forget regulatory, technology, or competitor-action branches
- Going too deep before driving down the priority path — you should signpost which branch you'll start with and why

**Worked mini-example — "Why did our manufacturing client's defect rate spike 40% in Q3?":**
> Level 1 (MECE buckets): Inputs / Process / Output measurement / External
> Inputs: raw material lot change? Supplier swap? Component variability?
> Process: equipment failure / drift, operator change, shift pattern, training
> Output: measurement methodology change, calibration drift in testing
> External: humidity, temperature shift in the plant, regulatory definition change
> Hypothesis: "Inputs" most likely given the magnitude — start with supplier-lot analysis on Q3 dates.

---

## Quick-Reference Table: When to Use Which

| Case Prompt | Primary Framework | Notes |
| --- | --- | --- |
| Profits down X% | Profitability (Rev − Cost) | The default starting point |
| Should we enter market Y? | Market Entry (4-lens) | See `market_entry_strategy.md` |
| Should we acquire company Z? | M&A (synergy + valuation) | See `m_and_a_and_growth_cases.md` |
| Should we launch a new product? | 3Cs outer shell + 4Ps inner | Don't lead with 4Ps |
| Why is industry ROIC compressed? | Porter's 5 Forces | Connect each force to recommendation |
| How do we cut costs by 20%? | Value Chain or Cost decomposition | See `operations_and_cost_cases.md` |
| Strategic posture decision | 4C (Capability/Customer/Cost/Comp) | Senior-level framing |
| Anything ambiguous | Issue tree built case-specific | The senior-candidate move |

---

## What Senior Candidates Get Wrong

For experienced hires (5+ years out of consulting), the typical failure mode is *not* failing to recall frameworks — it's:

1. **Reverting to descriptive analysis instead of hypothesis-driven** — a 5-year ZS Associates background trained you to do exhaustive analysis. MBB wants you to commit to a hypothesis in the first 90 seconds and prioritize the analysis that confirms or refutes it.
2. **Going too broad in structure** — at experienced-hire level interviewers expect your structure to be *narrower and sharper*, not more comprehensive. A 3-bucket structure with a clear priority is better than a 5-bucket fully MECE structure with no priority.
3. **Treating the structure as the deliverable** — at EM/Principal level, the structure is the *map*. The deliverable is the *recommendation with implications*. You should be visibly trying to converge on an answer, not still expanding the tree at minute 25.

---

## Sources

- [Case Interview Frameworks: Ultimate Guide — Management Consulted](https://managementconsulted.com/case-interview-frameworks/)
- [Case Interview Frameworks: 7 Models Every Candidate Must Know — Road to Offer](https://www.roadtooffer.com/blog/case-interview-frameworks-complete-guide)
- [Common Case Interview Frameworks (and how to create your own) — IGotAnOffer](https://igotanoffer.com/blogs/mckinsey-case-interview-blog/118288068-case-interviews-frameworks-comprehensive-guide)
- [Mastering Case Interview Frameworks — MECE Academy](https://mece.academy/resources/mastering-case-interview-frameworks-a-complete-guide-2025)
- [Case Interview Frameworks: The Ultimate Guide (2026) — Hacking the Case Interview](https://www.hackingthecaseinterview.com/pages/case-interview-frameworks)
- [Minto's Pyramid Principle in consulting interviews — My Consulting Coach](https://www.myconsultingcoach.com/case-interview-pyramid-principle)
