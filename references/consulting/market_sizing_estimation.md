# Market Sizing & Estimation

Market sizing (and its cousin, the Fermi guesstimate) shows up in 30–50% of MBB and tier-2 cases — sometimes as a standalone case, often as a sub-question inside a market entry, M&A, or new-product case. The skill being tested is *not* arithmetic. It's: structured decomposition, sensible anchor-number recall, comfort with assumptions under pressure, and the judgment to sanity-check an answer before stating it.

---

## Top-Down vs Bottom-Up — The Decision

| Approach | When to Use | Strengths | Weaknesses |
| --- | --- | --- | --- |
| **Top-Down** | Consumer markets where population/macro is the natural anchor (US → households → segment → adoption × spend) | Fast, anchored to a hard number | Can drift far from reality if filter rates are wrong |
| **Bottom-Up** | B2B markets, physical-unit markets, location-based businesses (stores × throughput × ticket) | Connected to operational reality, easier to defend | Requires good unit-economics intuition; can miss long-tail |

**Default: top-down for B2C, bottom-up for B2B and operational businesses.** State your choice explicitly and *say why* — the meta-signal you give an MBB interviewer is that you chose deliberately, not from habit.

**The pro move — triangulate:** top-tier candidates do *one* approach in detail, then run a quick second-approach cross-check at the end as a sanity test. "I got $4B top-down. As a sanity check, if there are roughly 10K stores nationally averaging $400K/year per store, that's also $4B — consistent."

---

## Essential Anchor Numbers (Have These Cold)

| Number | Value | Notes |
| --- | --- | --- |
| US population | 330M | Round. Don't say 332M — it slows you down. |
| US households | 130M | ~2.5 people/HH |
| US adult population (18+) | 260M | |
| US workforce | 165M | |
| US 25–54 working-age | 130M | |
| US driving-age (16+) | 270M | |
| US small businesses | 33M | ~5M with employees, ~28M sole-proprietorships |
| US enterprises (500+ EE) | ~20K | |
| US Fortune 500 | 500 | obvious, but useful B2B anchor |
| US GDP | ~$28T | 2025 figure, round to $28T |
| World population | 8B | |
| World households | 2.5B | |
| EU population | 450M | |
| China population | 1.4B | |
| India population | 1.4B | |
| Average US HH income | $80K | median ~$75K, mean ~$105K |
| Days/year for round math | 350 | *not* 365 |
| Hours/year worked (FT) | 2,000 | 50 wks × 40 hrs |
| Smartphone penetration US | ~90% adults | |
| Vehicle ownership US | ~280M registered vehicles, ~2 per HH | |

**Lifecycle anchors:**
- US life expectancy: 80 (round)
- US birth rate: ~3.6M births/year → if you need "kids age X" → 3.6M per cohort year
- College-age cohort (18–22): ~5 × 3.6M ≈ 18M, close enough

---

## The 5-Step Process (Repeat for Every Sizing)

1. **Clarify scope.** Geography? Time horizon? B2B / B2C / both? New units only or installed base? Revenue or units?
2. **Choose top-down vs bottom-up** — and state why.
3. **Lay out the tree silently** (60s), then walk the interviewer through it before any math.
4. **Compute with round numbers.** 350 days/year, $4 average coffee, $80K avg income.
5. **Sanity-check** with a second method or by comparing to a known reference point ("US Starbucks revenue is ~$30B, so if my answer is $300B for the US coffee shop market, that's 10x Starbucks — feels too big").

---

## Handling Interviewer Pushback on Assumptions

Pushback is *good news* — it usually means the interviewer is engaged. The wrong moves are: (a) immediately abandoning your assumption, (b) defending it stubbornly, or (c) freezing.

**The right move (3-step):**
1. **Acknowledge the challenge specifically** ("That's fair — I assumed 50% smartphone penetration in this segment, you're suggesting it's higher.")
2. **Decide if it changes the answer materially.** Often it doesn't — say so. ("Let's say it's 80% instead of 50% — that increases my number by ~60%, from $4B to $6.4B.")
3. **State whether it changes your conclusion / the recommendation.** ("Either way, the market is large enough to merit entry — the order of magnitude is what matters here, not the precision.")

This signals senior thinking: you're using estimates *for decisions*, not for accuracy. Many candidates lose points by debating decimal places when the answer is "a few billion either way, so yes proceed."

---

## When to Switch from Top-Down to Bottom-Up Mid-Case

You should **switch** if:
- The interviewer pushes back on your top-down filter rates more than once (signal: my anchor segmentation isn't matching their mental model)
- Your number fails a sanity check by >2x
- The question is fundamentally about *operations* (units, throughput, capacity) — bottom-up reveals more
- You realize you don't have a clean macro anchor for the segment

**How to switch gracefully:** "I'd like to validate this from the bottom up — let's count the number of stores in the US, average revenue per store, and see if we land in the same neighborhood." Don't apologize for switching; frame it as triangulation.

---

## Worked Example 1 — "How many gas stations are there in the US?"

**Approach:** bottom-up (operational unit market → easier to anchor).

| Step | Assumption | Calculation | Running |
| --- | --- | --- | --- |
| US population | 330M | given | 330M |
| US households | 130M | 330 / 2.5 | 130M |
| HHs with ≥1 car | 90% | 130M × 0.9 | 117M |
| Cars per HH (avg) | 2 | 117M × 2 | 234M cars |
| Fillups per car per year | 50 | (~1/wk for daily drivers, less for weekend cars) | 11.7B fillups/year |
| Fillups per pump per day | 50 | (~1 every 15 min during 12-hour active period) | 18,250/yr |
| Pumps needed | 11.7B / 18,250 | | 640K pumps |
| Pumps per station | 6 | (3 islands, 2 sides) | 107K stations |

**Sanity check:** publicly cited US gas station count is ~150K. We're within ~30% — reasonable for a back-of-envelope. The undercount likely reflects ignoring commercial vehicles (trucks, fleets). Mention this.

**The senior move:** "I got 107K. The actual number is closer to 150K. The gap is probably commercial / fleet fueling, which I excluded. So my framework was directionally right but underweighted B2B demand — would adjust upward in any real analysis."

---

## Worked Example 2 — "Size the US market for premium pet food"

**Approach:** top-down (consumer market, household-anchored).

| Step | Assumption | Calculation | Running |
| --- | --- | --- | --- |
| US households | 130M | given | 130M |
| HHs with a pet | 65% | (typical figure ~60–70%) | 85M HHs |
| Of those, % with dog or cat (premium-relevant) | 90% | 85M × 0.9 | 76M HHs |
| Avg pets per HH | 1.5 | (some HHs have multiple) | 114M pets |
| % "premium food" buyers | 25% | (price-segment estimate) | 28M premium pets |
| Annual spend per premium pet on food | $800 | (~$65/month) | $22B |

**Result:** ~$22B US premium pet food market.

**Sanity check:** Total US pet food market is publicly cited around $50B. Premium being ~40% feels plausible — within the right zone. If interviewer says "actually premium is 60%," I'd revise to ~$33B and note that it doesn't change the conclusion that this is a big-enough market to merit entry strategy work.

**Sensitivity:** the number that matters most here is "% premium" (the 25%) — a swing from 20% to 35% changes the answer from $18B to $32B. State that explicitly.

---

## Worked Example 3 — "How many commercial airline passengers fly in the US per year?"

**Approach:** mixed — top-down for passenger demand, bottom-up sanity check via aircraft.

**Top-down:**

| Step | Assumption | Calculation | Running |
| --- | --- | --- | --- |
| US adults | 260M | given | 260M |
| % who fly at all in a year | 50% | (rough) | 130M flyers |
| Avg trips per flyer per year | 3 | (mostly leisure, some heavy business) | 390M trips |
| Avg legs per trip | 2.5 | (some direct, some 1-stop, both directions) | ~975M passenger-legs |

So roughly **~1B passenger-legs/year**, or **~700M one-way passenger-trips** depending on counting convention.

**Bottom-up sanity check:**

| Step | Assumption | Calculation | Running |
| --- | --- | --- | --- |
| Commercial aircraft in US fleet | 7,000 | (rough industry figure) | 7,000 |
| Daily flights per aircraft | 5 | | 35,000 flights/day |
| Days/year operating | 350 | | 12.25M flights/year |
| Avg seats per flight | 150 | | 1.84B seat-positions |
| Avg load factor | 85% | | ~1.6B passenger-legs |

**Reconciliation:** top-down (~1B) and bottom-up (~1.6B) are within 50% — close enough that we can confidently say "roughly 1–1.5 billion US passenger-legs per year." The actual number in 2023 was ~850M enplanements (BTS), so top-down was closer; bottom-up may have overstated load factor or aircraft utilization.

---

## Common Pitfalls

| Pitfall | What It Looks Like | Fix |
| --- | --- | --- |
| Calculating before structuring | "OK so 330 million times…" | Pause. Tree first. Math after. |
| Non-round numbers | "365 days × 12 months × $3.50 average" | Use 350, $4 — saves time, accuracy is irrelevant |
| Assumption black-boxing | "Let's say 30% — moving on" | Justify every assumption in 5 words ("30% — about a third of HHs own a dog") |
| No sanity check | Stating answer with no triangulation | Always cross-check, ideally bottom-up vs top-down |
| Over-precision | "$4.27 billion" | "$4 billion, give or take 30%" — bands signal sophistication |
| Ignoring the *purpose* of the size | Going to 4 decimal places when client only cares "is it >$1B?" | Front-load: "Client cares whether market is >$X — let me size to confirm" |

---

## The Senior-Candidate Move: Order-of-Magnitude First

Before you do any math, state the order of magnitude you expect ("I'd be surprised if this market is less than $1B or more than $10B") and *then* compute. If your computation lands outside that range, something is wrong — go check before stating the answer.

This is what differentiates a senior consultant from a junior one: the senior has internalized enough business benchmarks that they can ballpark *before* the analysis confirms it. Demonstrate that pattern in the interview.

---

## Sources

- [Market Sizing: Step-By-Step Guide with Examples (2026) — Hacking the Case Interview](https://www.hackingthecaseinterview.com/pages/market-sizing)
- [Market Sizing Framework: 5-Step Method + Worked Examples — Road to Offer](https://www.roadtooffer.com/blog/market-sizing-framework)
- [Market Sizing: The Ultimate Guide — IGotAnOffer](https://igotanoffer.com/blogs/mckinsey-case-interview-blog/market-sizing)
- [Market Sizing Questions: Our 7-Step Approach — My Consulting Offer](https://www.myconsultingoffer.org/case-study-interview-prep/market-sizing/)
- [Market Sizing Case Interview Examples — Crafting Cases](https://www.craftingcases.com/market-sizing-examples/)
- [Market sizing case interviews: 7 steps to nail them — CaseCoach](https://casecoach.com/b/market-sizing-case-interview/)
