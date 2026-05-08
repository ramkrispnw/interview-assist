# Market Entry Strategy Cases

Market entry is the second-most common case type at MBB after profitability — roughly 15–20% of first-round cases per [Hacking the Case Interview](https://www.hackingthecaseinterview.com/pages/market-entry-case-interview). The prompt is some variant of *"Should client X enter market Y?"* — geographic, product-category, customer-segment, or all of the above. The traps are predictable: jumping to "yes" because the market is big, ignoring capability fit, or forgetting to actually answer the entry-mode question (build / buy / partner).

---

## The 4-Lens Framework

Don't call it "the market entry framework." Build it case-specific. But the four lenses below cover the MECE structure the interviewer expects to hear, in roughly this order.

| Lens | The Question | Disqualifying Signal |
| --- | --- | --- |
| **1. Market Attractiveness** | Is the market big enough, growing fast enough, profitable enough? | Market <$X bn or shrinking — usually no |
| **2. Competitive Landscape** | Is there room to win? What share is realistic? | Concentrated incumbents with structural advantages |
| **3. Capability Fit** | Can the client actually compete here? What's their right to win? | No relevant capability; product needs major adaptation; brand doesn't travel |
| **4. Financial Case** | Does the math work? NPV, payback, hurdle rate. | Negative NPV at realistic share assumptions |

A 5th lens worth mentioning in a senior-level case: **Strategic Rationale** — does this fit the broader corporate strategy, or is it a distraction? Tier-2 firms (especially Strategy& and Bain) often probe this specifically.

---

## Lens 1: Market Attractiveness — The Sub-Tree

```
Market Attractiveness
├── Size
│   ├── Today's TAM
│   ├── Growth rate (5-yr CAGR)
│   └── Addressable share (TAM → SAM → SOM)
├── Profitability
│   ├── Industry margin / ROIC
│   └── Margin trend (compressing or expanding?)
├── Customer dynamics
│   ├── Segment size + growth
│   ├── Willingness to pay
│   └── Switching costs / loyalty
└── Macro / regulatory
    ├── Regulation (entry barriers, compliance)
    ├── Economic / FX
    └── Tech / disruption risk
```

**Sizing approach:** see [`market_sizing_estimation.md`](./market_sizing_estimation.md). The expected output is "the market is ~$XB today, growing at Y%, with Z addressable to us — so SAM is ~$AB and SOM at realistic share is ~$CB."

---

## Lens 2: Competitive Landscape

The key question: *what share could we realistically capture, and how fast?*

| Market Type | Realistic Year-3 Share | Notes |
| --- | --- | --- |
| Fragmented (top 5 = <40%) | 5–15% | Easier to capture meaningful share |
| Concentrated (top 3 = >70%) | 1–5% | Hard; need clear differentiation |
| Duopoly | <1% organic, large via M&A | Build is rarely viable |
| Greenfield / nascent | 20–40% if first-mover | But size today is small |

**Don't forget competitor reaction.** A common rookie mistake is modeling share gain without modeling competitor response. Incumbents will price-cut, bundle, or copy features. Senior candidates always model "Year 1 reaction-free" vs "Year 2–3 with reaction."

---

## Lens 3: Capability Fit — The Underweighted Lens

Most candidates rush past capability — and most failed market entries are capability failures, not market failures. The question to drill on:

> *Why us? What asset, capability, or position do we have that others don't?*

Categories of capability:
- **Brand** — does it carry to the new market? Geographic, demographic, category extension all matter.
- **Distribution** — can we use existing channels, or is it a from-scratch build?
- **Technology / IP** — proprietary product or process that's a barrier?
- **Customer relationships** — existing accounts that buy more / cross-buy?
- **Operations / supply chain** — scale advantages, sourcing relationships?
- **Talent / know-how** — institutional knowledge specific to this market?

If you can't articulate a "right to win" in 2 sentences, the recommendation should not be "build."

---

## Lens 4: Financial Case

Standard NPV / payback structure. Components:

| Component | Typical Sources |
| --- | --- |
| Revenue forecast | Year 1–5 by share × market growth |
| COGS / variable cost | Industry benchmarks, scaled to volume |
| Fixed cost / overhead | Build cost, ongoing G&A |
| One-time entry cost | Capex, marketing launch, hiring |
| Terminal value | Year-5 multiple or perpetuity at industry margin |
| Discount rate | Client's WACC (typically 10–12% for established firms) |
| Hurdle rate / payback | Often "5-year payback or NPV positive at 12%" |

The senior move: explicitly state *break-even share* — "we need to capture 4% share by Year 3 for this to be NPV-positive — is that realistic given competitive landscape?" That single sentence connects financial case back to competitive lens.

---

## Build / Buy / Partner Decision Tree

You must address this. ~30% of candidates skip it entirely and lose points.

```
Should we enter market Y? → Yes
   ↓
What's the entry mode?
├── BUILD (organic / greenfield)
│   ✓ When: time isn't critical, capability transfers, capital allows
│   ✗ When: speed matters, local knowledge gap, no operational presence
├── BUY (acquire incumbent or new entrant)
│   ✓ When: need speed, brand/customer base/team is the prize, fragmented market
│   ✗ When: integration risk high, no good targets, valuation premiums excessive
├── PARTNER / JV
│   ✓ When: need local capability, regulated market (e.g., financial services in China),
│         shared risk on uncertain market
│   ✗ When: misaligned incentives, IP exposure, complex governance
└── LICENSE / FRANCHISE
    ✓ When: capital-light expansion, brand-driven category, low control acceptable
    ✗ When: brand quality at risk, technology IP at risk
```

**Common pattern:** the "yes-but" recommendation. Yes, enter — but via partnership / acquisition rather than greenfield, because timing and local knowledge dominate over capital cost. This is the most common winning recommendation in geographic-expansion cases.

---

## The "Yes-But" Recommendation Pattern

Pure-yes or pure-no answers are rare. Senior-level recommendations are almost always conditional:

- "Yes, but enter via acquisition rather than greenfield, because [time + capability]"
- "Yes, but enter the premium segment first, not mass market, because [capability + competitive]"
- "Yes, but only if you can secure [specific capability / partnership / talent] within 12 months"
- "No, not now — but revisit in 2 years if [trigger event happens]"

Frame your final recommendation this way to signal nuanced strategic thinking.

---

## The Trap of Saying Yes Too Quickly

The most common amateur mistake: market is big + growing → "yes, enter."

A market being attractive in absolute terms says nothing about whether *this client* can win in it. A $50B growing market dominated by 3 entrenched players with deep network effects is *unattractive* for a new entrant despite the headline numbers.

The right discipline:
1. Size the market — does it pass minimum threshold?
2. Test competitive winnability — is there room?
3. Test capability fit — can we win the room?
4. Test financial case — does the math work at realistic share?
5. Decide entry mode — build/buy/partner

Yes only if all four pass. No or "yes-but" otherwise.

---

## Worked Case End-to-End — "Should a US premium electric scooter brand enter India?"

**Prompt:** Mid-size US electric scooter brand ($500M revenue, premium positioning) considering India entry. Should they?

**Clarification (60 seconds):**
"What's the time horizon — 5 years? Are we talking premium scooter as the same product, or adapted? Is the question entry-or-not, or entry mode?"

Interviewer: 5-year horizon. Same core product platform but expect adaptation. Both entry decision and mode.

**Structure (90 seconds, walk through):**
"I'd evaluate this on four lenses. **Market attractiveness** — Indian 2-wheeler market is huge but mostly low-priced ICE; what's the EV premium segment specifically? **Competition** — both incumbent ICE giants (Bajaj, Hero, TVS) electrifying, plus EV-natives (Ather, Ola Electric). **Capability fit** — does our brand and product travel? **Financial** — NPV at realistic share. Hypothesis going in: market is attractive, but *unbranded* premium EV in India is a tough win. Recommendation will likely be partner or JV, not greenfield. Let me start with market."

**Lens 1 — Market sizing:**

| Step | Number | Notes |
| --- | --- | --- |
| India 2-wheeler unit sales | 20M/yr | rough |
| % electric (today) | 5% | ~1M EV |
| % premium (>$2K USD-equiv) | 10% of EV | 100K units |
| Avg price | $2,500 | |
| **Premium EV 2-wheeler TAM** | **~$250M** | small today |
| Expected 5-yr CAGR | 40% | EV penetration accelerating |
| **5-year TAM** | **~$1.3B** | meaningful |

Market is small today but attractive 5-year. Pass.

**Lens 2 — Competition:**
- Ather Energy: ~70K units, premium positioning, well-funded
- Ola Electric: scale-leader, currently mid-market
- Hero/Bajaj/TVS: ICE incumbents electrifying with brand and distribution
- New foreign entrants: 1–2 expected from China

Top 3 likely capture 70%+ of premium EV by Year 5. Realistic share for new foreign entrant: 5–10%, so ~$70–130M revenue at Year 5. Tight but viable.

**Lens 3 — Capability fit:**
- Brand: minimal recognition in India. Negative.
- Product: needs ruggedization (road quality), service network, language, charging form-factor adaptation. Substantial.
- Distribution: zero. Cost to build: high.
- Technology: battery tech may be 1–2 years ahead — *this is the right-to-win*.
- Operations: no India manufacturing, would face import duties (~70% on CBU) → must be CKD or local assembly.

Bottom line: technology advantage exists, but distribution and brand gaps are severe. Build alone = high failure risk.

**Lens 4 — Financial:**
At 5% Y5 share = $65M revenue. At 15% gross margin (post-tariff, post-distribution loaded), ~$10M gross profit — far below covering an estimated $50M+ greenfield build. NPV is negative on greenfield base case.

**Build / Buy / Partner:**
- Build: NPV-negative as shown
- Buy: Ather and Ola are public-listed at high valuations, expensive; smaller targets exist but limited scale
- Partner / JV: license tech to Bajaj or Hero in exchange for distribution + revenue share — *most likely positive NPV path*

**Recommendation:**
"Recommend yes-enter, but via technology licensing partnership with one of Bajaj/Hero/TVS, not greenfield. Rationale: market is structurally attractive (40% CAGR), but the client's right to win is technology, not brand or distribution. A licensing partnership monetizes the tech advantage without taking on the build cost. Target: 3% royalty on partner's premium EV revenue, equity option in case partnership extends.

Risks to monitor:
1. Partner could replicate technology over time — structure license with renewal contingencies
2. Ather/Ola scale advantages may foreclose the segment if we delay >18 months
3. Indian regulation on FDI / battery import policies could shift economics

What would change my recommendation: if a target with established premium-EV distribution (not the ICE incumbents) became available at <2x revenue, I'd consider acquisition over partnership for faster brand presence."

---

## Common Pitfalls

| Pitfall | Why it kills | Fix |
| --- | --- | --- |
| Saying "yes" because market is big | Ignores capability + competitive | Always test all 4 lenses |
| Ignoring entry mode | Half-finished recommendation | Always state build/buy/partner |
| No share / financial check | Hand-wavy recommendation | Compute break-even share, NPV |
| Treating new market as identical to home market | Product/brand often need adaptation | Ask about localization explicitly |
| No competitor reaction modeling | Naive share forecasts | Year 1 + reaction-adjusted Year 2–3 |
| Generic recommendation ("enter") | No conditionality | "Yes, but via X, conditional on Y, risk-mitigated by Z" |

---

## Sources

- [Market Entry Case Interview: Framework & Examples (2026) — Hacking the Case Interview](https://www.hackingthecaseinterview.com/pages/market-entry-case-interview)
- [The Market Entry Framework: A Step-by-Step Guide — My Consulting Offer](https://www.myconsultingoffer.org/case-study-interview-prep/market-entry/)
- [Market Entry Framework for Case Interviews & 8 Examples — Slide Science](https://slidescience.co/market-entry-framework/)
- [Market Entry Case Interview Preparation — PrepLounge](https://www.preplounge.com/en/case-interview-basics/market-entry)
- [What is a market entry case? — RocketBlocks](https://www.rocketblocks.me/blog/market-entry-cases.php)
- [Market Entry Framework: How to Apply — MConsultingPrep](https://mconsultingprep.com/market-entry-framework)
