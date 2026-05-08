# Pricing & Packaging Frameworks for Senior PMM Interviews

Pricing is one of the highest-leverage things a senior PMM owns and one of the most common interview cases at director / head level. This file covers the frameworks, the common 2026 patterns, and 3 worked cases.

This is reference material — not a "how to design a pricing meeting" how-to. The user's existing prep doc covers tactical PMM workflows.

---

## The Three Pricing Philosophies

- **Cost-plus** — price = cost + margin. Used for commodities, bad for software. Almost never the right answer in an interview.
- **Competitive / benchmark** — price = competitor's price ± delta. Useful for context, dangerous as the primary lens (you become a follower, not a leader).
- **Value-based** — price = a fraction of the economic value the customer captures. The right default for B2B software. Hardest to instrument; requires knowing customer ROI.

In an interview, the strongest answer almost always names value-based pricing as the philosophy and uses competitive pricing as a sanity check. Cost-plus is rarely defensible for software. See [hackingthecaseinterview.com pricing](https://www.hackingthecaseinterview.com/pages/pricing-case-interview) for the consulting framework version.

## The Packaging Stack (Good / Better / Best, modernized)

- **Free / Hobby**: marketing line item, not a revenue tier. Goal: time-to-value < 10 minutes, conversion to Pro within 30 days.
- **Pro / Team**: workhorse SKU. Self-serve, monthly or annual, credit card. Most ARR for many infra/dev companies sits here.
- **Business / Growth**: collaboration, admin, audit, SSO, role-based access. Sometimes called "Team" — the real distinguisher is workspace-level features.
- **Enterprise**: governance, security, compliance, dedicated support, data residency, custom contracts. Not on the pricing page (or "Contact us" only).

[Alguna's intro to SaaS packaging](https://blog.alguna.com/pricing-and-packaging-saas/) is a clean overview; [Stripe's resource on AI pricing](https://stripe.com/resources/more/ai-saas-pricing-models) covers the modern AI patterns.

## Feature Gating — the senior-PMM lens

- Gate features by **buyer persona**, not by price-point. SSO/SCIM goes Enterprise because IT/security is the buyer; usage caps go Pro/Team because the user is the buyer.
- Gate by **risk** (governance, compliance, audit) for upmarket movement.
- Gate by **collaboration unit** — single user → team → workspace → org. Each tier maps to a different procurement gate.
- Don't gate **time-to-value features** — onboarding, basic functionality, key integrations. Free tier needs to deliver real value or PLG breaks.
- The classic mistake: gating something the user expects is free (e.g., search history, light usage). Backlash is disproportionate to revenue gain.

## Usage-Based Pricing — when and how

Per [Bessemer's AI Pricing Playbook](https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook), usage and hybrid models now dominate AI/infra. Key patterns:

- **Token / API call / event** — most granular, most transparent for technical buyers, opaque for economic buyers
- **Per workflow / per outcome** — Intercom Fin charges $0.99 per resolution; EvenUp charges per legal letter; Decagon per support conversation. Higher value alignment, harder to forecast.
- **Hybrid (subscription + metered)** — base platform fee for predictability, metered usage for upside. The 2026 default for enterprise AI.
- **Capacity commit / prepaid credits** — customer commits annually, draws against pool, gets discount. CFO-friendly, easier procurement.

Pros: aligns price to value, expansion happens automatically with growth. Cons: revenue forecast harder, customer surprise bills are a churn vector, sales comp gets complicated. See [PYMNTS](https://www.pymnts.com/news/artificial-intelligence/2026/ai-moves-saas-subscriptions-consumption/) on the 2026 shift.

## Enterprise Discounting — the PMM-owned policy

- **List price** is the public anchor. Don't drop it permanently for a single deal — set deal-level discount caps.
- **Discount tiers by deal size / multi-year**: 10% / 20% / 30% as size and term length increase. Anything beyond 30% should require VP+ approval.
- **Discount-for-value swaps**: case study, reference call, logo rights, multi-year commit, prepay. Don't give discount for nothing.
- **Floor pricing** (the line below which sales can't go without finance approval) — PMM should know this and reflect it in pricing comms.
- **The annual price-increase memo**: PMM-led, communicated 60+ days before renewal. Frames the increase against shipped value, not inflation.

## Expansion Revenue Mechanics

- **NRR (net revenue retention)** above 120% is the bar for top-quartile B2B SaaS; 130%+ is exceptional. Hot AI infra companies are seeing 130–150%+.
- **Three expansion levers**: more seats, more usage (tier upgrades), more products (cross-sell)
- **Usage expansion is the cleanest** — happens silently, invisible to the buyer, no negotiation. PLG companies live and die here.
- **Seat expansion** requires the workspace-tier admin features to convert; PMM's role is making the team-tier worth the upgrade.
- **Product expansion** is the hardest — usually requires a new buyer / champion, additional security review. Best done off the back of an existing happy customer.
- Track expansion as: gross expansion (+) vs. churn/downgrade (−) = NRR. Sales-led companies often miss this; PMM should educate on it.

## Pricing Change Communications

- **Existing customers are your highest-risk audience** when raising prices. Give 60+ days notice; grandfather where you can; offer a pre-paid annual to lock in old pricing.
- **Email sequence**: heads-up email from CEO (60 days), follow-up with detailed changes (30 days), final notice (7 days). PMM owns the messaging.
- **Public-facing**: blog post explaining the why ("more capability, evolving usage patterns"), updated pricing page on the same day.
- **Internal**: sales / CS enablement 2 weeks before customer comms. Battlecards on objection handling. Talk track for renewal calls.
- **The dreaded social media moment**: prep for it. If pricing is more for less, the screenshot tweet will fly within 30 minutes.
- For AI products, customers are especially sensitive to per-token rate hikes. Anthropic, OpenAI, and others typically *cut* token rates over time as inference costs drop — opposite trajectory from typical SaaS.

## Worked Case 1 — "A competitor just dropped price by 30%. What do you do?"

What they're testing: composure, judgment, customer-segmentation, willingness to NOT cut price.

- **Don't react in 24 hours.** Most price-cuts have a half-life of weeks before the market settles.
- **Diagnose the competitor's move:** Is this a permanent re-position, a promo, a sign of distress, or a wedge into a specific segment? Read their analyst calls / job posts / customer signals.
- **Segment your impact:** of your top 50 accounts, who is in active eval against this competitor? (Sales pipeline + CS calls). Of your free / SMB users, who is most price-sensitive? Don't paint with a broad brush.
- **Decide the response, in this order:**
  1. **No change to list** — defend with value narrative, customer success outreach, fast battlecard refresh
  2. **Targeted discounting** — give Sales a deal-desk-level discount latitude for at-risk competitive deals (3–6 months only)
  3. **Re-segment offering** — introduce a leaner SKU at a lower price for SMB; protect the upmarket SKU
  4. **Permanent price cut** — last resort. Only if value perception has truly shifted, not because of a temporary move.
- **Communicate inside-out**: arm sales with messaging within 48 hours; brief CS for renewals; public response only if asked. Don't make this a public fight.
- **Measure**: win-rate vs. competitor over the next 60 days. If win-rate stays stable, you didn't need to react. If it drops 20%+, escalate.
- Pitfall to avoid: matching their price = ceding pricing power permanently. Once you cut, you can't easily raise.

## Worked Case 2 — "Design pricing for a new AI feature in an existing $50/seat platform"

What they're testing: hybrid-pricing fluency, packaging judgment, monetization vs. adoption tradeoff.

- **Clarify**: is the feature for all users or a subset? Is it an "AI assistant" inside the product or a standalone agent? What's the inference cost per usage event?
- **Three packaging options to consider, with tradeoffs:**
  1. **Bundle into existing seat** — pro: drives adoption; con: leaves money on the table; risks margin if usage spikes
  2. **AI add-on per seat** ($10–$20/seat extra) — pro: predictable revenue, easy procurement; con: under-monetizes power users
  3. **Metered usage on top of seat** — pro: aligns to value; con: creates bill-shock anxiety
- **The 2026 default**: hybrid. Include a generous "AI starter" allowance in the existing $50/seat (X queries/credits per month), then either an AI-Pro add-on tier OR metered overage above the allowance.
- **Free trial**: turn the feature on for 30 days for everyone, force adoption signal, then introduce gating. Best telemetry you'll get for setting the allowance level.
- **Anchor the value**: instrument time-saved or workflow-completed before launch. Without measurable value, usage-pricing has no defensible anchor.
- **Risks to flag**: cannibalization of seats (if AI does a job a person did, do they pay for fewer seats?), confusing buyer ("do I get this or not?"), CS load from billing surprises.
- **Sequencing**: launch as included → after 90 days, introduce the metered overage → after 180 days, consider standalone Pro tier. Earn the right to charge.

## Worked Case 3 — "We're moving from per-seat to usage-based. Walk me through how you do it without driving churn"

What they're testing: change management, customer communication, sales-comp implications, sequencing.

- **Don't flip a switch.** Migration is a 6–18 month program, not a single launch.
- **Phase 0 — model the impact**: per top 200 accounts, what would they pay under the new model vs. today? Identify big winners, big losers, and indifferent. Most of the energy goes to the losers.
- **Phase 1 — "no surprise" period**: introduce the new model as opt-in for new customers; existing customers stay on per-seat. Run them in parallel for at least 2 quarters.
- **Phase 2 — selective migration**: move expansion conversations onto the usage model. Renewals stay on per-seat unless customer initiates change.
- **Phase 3 — "price-increase-equivalent" migration**: for the long-tail of customers, communicate the move 90 days ahead; offer a price-protected legacy plan for 12 months at a small premium for those who want stability.
- **Sales comp implications**: usage-based comp is harder. Plan a parallel comp model: % of net new logo + % of expansion. Reps will resist if comp drops.
- **Customer comms**: emphasize "you'll only pay for what you use" — but show side-by-side what their bill would look like, no surprises.
- **Pricing page change**: public anchor change, must be ready before any external comms.
- **The lesson**: existing customers don't owe you the right to repackage. Earn the migration with value, not coercion.

## Common Pricing Pitfalls in Interviews

- Jumping to "lower price" as the answer to a competitive threat
- Not asking about cost basis, gross margin, or unit economics before designing a price
- Not segmenting customers before answering
- Forgetting sales comp implications of the change
- Forgetting CS / renewals impact (the most common miss)
- Reaching for "value-based pricing" as a buzzword without saying *what value* and *measured how*
- Designing pricing in isolation from go-to-market motion (PLG vs. sales-led)
- Forgetting the buyer persona for each tier — gating things at the wrong level

## Reference Sources

- [Bessemer Atlas: AI Pricing Playbook](https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook)
- [Stripe: AI SaaS pricing models](https://stripe.com/resources/more/ai-saas-pricing-models)
- [PYMNTS: AI moves SaaS to consumption](https://www.pymnts.com/news/artificial-intelligence/2026/ai-moves-saas-subscriptions-consumption/)
- [Lago: 6 pricing models for AI SaaS](https://getlago.com/blog/6-proven-pricing-models-for-ai-saas)
- [Alguna: SaaS pricing intro](https://blog.alguna.com/pricing-and-packaging-saas/)
- [Hacking the Case Interview: Pricing](https://www.hackingthecaseinterview.com/pages/pricing-case-interview) — for the consulting-style framework
- [Monetizely: AI pricing 2025](https://www.getmonetizely.com/articles/how-to-price-ai-services-in-2025-models-examples-and-strategy-for-saas-leaders)
