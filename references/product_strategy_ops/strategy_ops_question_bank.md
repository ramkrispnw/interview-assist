# Senior Strategy & Operations Interview Question Bank

A focused bank of ~125 questions for senior Strategy & Ops loops: BizOps Manager, Strategy & Operations Manager, Product Operations Lead, Chief of Staff (operating-style), and BU GM-adjacent roles. These are pulled from the rounds that real loops at Stripe, Uber, DoorDash, Airbnb, OpenAI/Anthropic, Ramp/Brex, and PLG B2B (Notion/Figma/Linear) actually use — not generic "tell me about your strengths" prompts.

Sources: [Glassdoor Stripe Sales Strategy & Ops](https://www.glassdoor.com/Interview/Stripe-Sales-Strategy-and-Operations-Interview-Questions-EI_IE671932.0,6_KO7,36.htm), [Exponent BizOps prep](https://www.tryexponent.com/blog/ace-the-bizops-interview), [RocketBlocks BizOps case interviews](https://www.rocketblocks.me/guide/bizops/case-interviews.php), [DoorDash S&O Glassdoor](https://www.glassdoor.com/Interview/DoorDash-Strategy-and-Operations-Manager-Interview-Questions-EI_IE813073.0,8_KO9,40.htm), [Uber BizOps guide (Exponent)](https://www.tryexponent.com/guides/uber-business-operations-manager-interview-guide), [IGotAnOffer Operations case prep](https://igotanoffer.com/en/advice/operations-case-interview), and patterns from senior-level S&O loops shared in [Lenny's Newsletter](https://www.lennysnewsletter.com/) and the [BizOps Network](https://www.bizops.network/).

---

## 1. Strategy: Market Analysis & Competitive Positioning

- Pick a market our company isn't in. Sketch the entry thesis, the size of the prize, and the first-12-month plan.
- Walk me through how you size a market when there is no public data and no analyst coverage (e.g., LLM agents for legal workflows).
- Our largest competitor just dropped pricing 30%. What's the analysis you run in the first 48 hours, and what do you recommend?
- Our incumbent share is shrinking 2 points per quarter in segment X. Diagnose root cause and propose a response.
- We're considering exiting product line Y. Walk me through the divestiture analysis and the customer-comms plan.
- Sketch the competitive map for our category. Where are we under-positioned and where are we over-positioned?
- A new entrant launched a free tier that overlaps 70% with our paid SKU. Defend or fold?
- How do you decide between a moat-deepening strategy vs. a market-expansion strategy when capital is constrained?
- Our growth slowed from 80% to 35% YoY. Is it the market, the product, or the GTM? How do you tell?
- A board member asks: "Are we one product or three?" Walk through your answer.
- A category we're in is being commoditized by AI. What's your 18-month strategy?
- Pick one of our competitors. If you ran their strategy team, what would you do to us?

## 2. Strategy: Geo-Expansion & Market Entry

- We're a US-only company. Sequence international expansion: which 3 markets, in what order, and why?
- A "city ops"-style problem: launch in Charlotte, NC. How do you prioritize merchant supply, dasher/driver supply, and demand?
- What's the kill criteria for a new geo? When do you pull out?
- How do you adapt a product/pricing strategy for a market with 1/10th the per-capita GDP without margin destruction?
- Compare a hub-and-spoke vs. distributed launch model for international expansion.
- Sketch a launch P&L for entering Mexico City. What are the line items you defend hardest?
- Local competition has 40% share. Do we localize, partner, or acquire?
- What changes — operationally, not just go-to-market — when you add 5 countries to a 2-country business?

## 3. Strategy: M&A Diligence & Build-Buy-Partner

- We're considering acquiring a $40M ARR company growing 80%. What are the 5 questions you'd answer before recommending yes/no?
- Walk through the diligence model you'd run on a tuck-in acquisition vs. a "buy a business" deal.
- We have $200M to deploy: M&A, in-house build, or partnership? Walk me through the decision tree.
- A target says they have 90%+ NDR. How do you pressure-test that in 5 business days?
- Two acquisitions are integrating into the same product line. How do you sequence?
- Day-1 to Day-100 integration plan for an acquired team. Where do you over- and under-invest?
- We acquired a company a year ago and revenue synergy is 30% of plan. Diagnose.
- When does "partner" beat "build" beat "buy"? Give me a recent example from our market.

## 4. Operations: Process Design & Workflow

- A core ops process (e.g., onboarding, billing reconciliation, escalation routing) takes 3x longer than peers. Diagnose and redesign.
- We have 4 systems of record for the same customer entity. Walk me through your unification plan.
- Design a triage / escalation system for an enterprise sales pipeline of 800 deals.
- The CFO says ops cost as a % of revenue is increasing. Where do you go first?
- Sketch an end-to-end RACI for a launch involving 6 functions. What goes wrong if you skip it?
- An ops team is 80% reactive, 20% proactive. How do you flip that ratio?
- Walk me through a service-level objective (SLO) you've set, what the SLO ladder looked like, and how you reported it.
- We process 50K manual exceptions per quarter. Build the case for automation vs. offshoring.
- How do you decide between adding headcount, outsourcing, and automating?

## 5. Operations: Capacity / Staffing / Team Sizing

- Build a capacity model for a 50-person sales team scaling to 200. What ramps the slowest?
- A CSM team is at 1:50 books-per-rep. Should it be 1:25 or 1:100? How do you decide?
- Our support backlog grows 8% a month while volume grows 6%. What's broken?
- Forecast headcount for a launch in market Y. Defend the FTE count.
- A team has a 30% attrition rate. Quantify the dollar cost and propose interventions.
- An exec asks for a "lean" team plan. How do you push back without sounding precious?
- Top of funnel doubled. What stays manual, what gets automated, and what gets outsourced?
- Walk me through building a "ramp curve" for new AEs, and how it changes the hiring plan.

## 6. Operations: KPI / Metric / Dashboard Design

- Design the KPI tree for a B2B SaaS line with self-serve and enterprise motions. What's the North Star and what are the counter-metrics?
- A growth team optimizes activation. What goes wrong if you don't watch retention curves?
- Sketch the WBR for a marketplace business. Which 8 metrics make the front page?
- A leader wants "one number" to track the health of the platform. Resist or oblige? What do you give them?
- The CRO and the PM disagree on what defines a "qualified" lead. How do you adjudicate?
- Pick a metric we track today that you'd kill. Why?
- A dashboard has 60 charts and nobody looks at it. How do you fix the dashboard *and* the meeting that uses it?
- Define lagging vs. leading indicators for a developer platform with self-serve activation.

## 7. Quant & Analytical Problem Solving

- Conversion is down 12% week-over-week. Walk me through the diagnosis tree.
- Enterprise NDR dropped from 122% to 108%. Find the cause.
- We A/B tested a paywall and saw +8% conversion, p < 0.01. What questions do you ask before shipping it to 100%?
- A team ran 12 simultaneous experiments. How do you correct for multiple comparisons? What's the trade-off?
- New-user retention is flat W4 to W12 — is that a good or a bad sign? Defend.
- The growth team reports +15% activation. Finance reports flat revenue. Reconcile.
- I give you a SQL table of `events(user_id, event_name, ts)`. How do you compute D7 retention?
- A cohort analysis shows the August cohort retains 20pp better than July. Is this real? What do you check first?
- Design an experiment to test a 30% pricing increase on the SMB tier without burning the funnel.
- What's the smallest sample size you'd accept to make a $5M decision? Walk me through the math.
- We have 80% statistical power and detected no effect. The PM wants to ship anyway. What's your call?

## 8. Pricing & Monetization

- Sketch a pricing test for usage-based vs. seat-based on a developer platform.
- A flagship customer wants a 40% discount for a 3-year deal. Does that survive your discount-leakage analysis?
- An enterprise SKU is 5% of customers and 60% of revenue. Is that a strength or a vulnerability?
- We have 3 pricing tiers. The middle tier is 8% of revenue. Re-design.
- Walk me through how you'd Goldilocks-test a price point without telling sales.
- Net dollar retention at 95% vs. 115% — what's the operational difference inside the company?

## 9. Leadership & Cross-Functional

- The CEO wants to launch in 90 days. Engineering says 9 months. You have 30 minutes. Walk me through what you do.
- A BU GM is missing the number and blaming the central platform team. Adjudicate.
- You're the "neutral" party between Sales and Product. They both think you work for them. How do you handle it?
- A founder asks you to "just figure it out." Walk me through how you scope and bound an ambiguous mandate.
- An exec asks you to do something you think is wrong. How do you disagree-and-commit in writing?
- The CFO wants ops headcount cut 15%. The COO wants it grown 20%. Build a position paper that the CEO can decide on.
- A peer leader is hoarding information. How do you fix the system, not the person?
- Walk me through the most uncomfortable cross-functional escalation you've owned.
- How do you write a memo that lands with a non-technical CEO and a technical CTO at the same time?
- Tell me about the last time you killed an initiative someone above you wanted to fund.

## 10. Behavioral: Ambiguous Mandates & Broken Things

- "Fix billing." That's the whole mandate. Walk me through the first 30 days.
- You're hired to "scale ops." There's no team, no roadmap, no budget. What's week 1?
- Tell me about a time you owned a number you didn't hit. What did you do in week 1, week 4, and week 12?
- A process is broken but every team you'd need to fix it says it's not their problem. Now what?
- Tell me about an ops fire you let burn on purpose. Why?
- The CEO escalates an issue to you on Friday afternoon. Walk me through Monday.
- You inherit an ops team that's exhausted, demoralized, and 40% under-leveled. First 60 days?
- Tell me about a time the right answer was unpopular. How did you carry the room?
- A metric you've reported for a year was wrong. You just discovered it. Walk me through the next 24 hours.
- A senior exec asks for a number you don't have time to compute well. What do you do?

## 11. Senior-Specific: Scaling Yourself, Replacing Yourself, Killing Things

- Walk me through the last initiative you killed that *you* had championed. What changed your mind?
- How do you know you've out-scaled the role? What does a "graceful handover" look like?
- Tell me about the last person you hired into your role-1 to replace you on a workstream.
- A direct report does a critical workstream better than you do. How do you avoid being the bottleneck?
- What's the last thing you stopped doing that 12 months ago you'd have insisted on doing personally?
- How do you scale yourself from a team of 4 to a team of 20 without becoming a bureaucrat?
- Describe an "ops debt" trap you walked into. How did you know to stop manually fixing it?
- What does your operating cadence look like (weekly / monthly / quarterly) and why?
- A direct report wants to be promoted to your role. They're not ready. Walk me through the conversation.
- Describe a time you replaced a process you built. What forced the rebuild?

## 12. Specific to AI / Frontier-Tech / Developer Platform Companies

- Forecast the unit economics of a 1B-token-per-day API customer 18 months out. What's the margin sensitivity?
- Pick our biggest enterprise deal. Walk me through the 5 things that determine whether it renews.
- A frontier model release from a competitor changes our cost curve by 50%. What's your 30-day plan?
- Inference costs drop 10x next year. What does your strategy team do differently this quarter because of that?
- We're choosing between deepening API revenue and building applications. How do you frame this for the CEO?
- A new AI feature has high engagement but is GPU-cost-negative. Hold or cut?
- Our enterprise customers are asking for on-prem / VPC. Strategy?
- An open-source model now matches our paid SKU on 6 of 10 evals. What do you do?
- Developer activation is 30%. Is that good? What's the comparable you anchor against?
- Our top 10 customers are 40% of revenue and 6 of them are AI-native startups. What's the concentration-risk plan?

## 13. Mission-Alignment / Frontier-Lab Specific (OpenAI, Anthropic-style)

- A commercial decision is in tension with our safety / mission posture. Walk me through how you frame the trade-off for the CEO.
- We're under-priced relative to value delivered. The mission says broad access. The board says efficiency. Resolve.
- Tell me about a time you pushed back on the commercial team for non-financial reasons. What happened?
- How do you make accountability work in a research-first culture without imposing a sales-org mindset?
- An ops decision will create a worse user experience for a small high-value segment but better for the broad base. Decide.

## 14. Closing / Reverse Questions to Ask the Interviewer

- What's the metric the CEO is asking your team about, that you don't have a great answer for yet?
- What's the operating cadence on this team — and what would you change if you could?
- What's the hardest cross-functional relationship for this role, and why?
- What does the first 90 days look like for someone who is "off to a great start" vs. "off to a slow start"?
- What's the ratio of strategy work to ops execution work in this role today vs. 12 months from now?
- Tell me about an S&O hire that didn't work out here. What signal would have helped you catch it earlier?

---

## How to Use This Bank

- For Stripe / Anthropic / OpenAI loops: weight categories 1, 7, 9, 13, and 14.
- For Uber / DoorDash / Airbnb loops: weight categories 2, 4, 5, 7, and 10 (the "city ops" pattern).
- For Ramp / Brex / Mercury loops: weight categories 6, 7, 8, and 11 (pace + analytical).
- For Notion / Figma / Linear loops: weight categories 1, 6, 8, and 12 (PLG ICP focus).
- For internal Chief-of-Staff-style roles: weight categories 9, 10, 11, and 13.

If you can answer 80 of these 125 cleanly with a story or a structured framework, you're ready for a senior loop. If you can only answer 50, the gap is almost always categories 1, 7, and 11 — the actual senior-level signal.
