# PM Interview Question Bank — Senior / Staff / Principal

Curated for senior+ PM loops at AI / dev-platform / data-infra companies. Distinct from `senior_pmm_question_bank.md`. ~150 questions across 8 categories. Most are pulled from real loops at Meta, Google, Amazon, Stripe, Anthropic, OpenAI, Apple as reported by candidates on Exponent, IGotAnOffer, Glassdoor, and PM Exercises.

Sources: [Exponent PM questions](https://www.tryexponent.com/blog/top-product-manager-interview-questions), [IGotAnOffer Google PM](https://igotanoffer.com/blogs/product-manager/google-product-manager-interview), [IGotAnOffer Meta PM](https://igotanoffer.com/blogs/product-manager/facebook-product-manager-interview), [Anthropic PM guide](https://interview.norahq.com/interview-guides/anthropic-product-manager-interview-guide-2026), [Aakash AI PM](https://www.news.aakashg.com/p/ai-pm-interview-guide-2026), [PM Exercises](https://www.productmanagementexercises.com/).

---

## 1. Product Sense / Design ("design X for Y")

Classic format; expect at every senior loop. Use CIRCLES or Lenny/Ben's 5-part. See `pm_product_sense_frameworks.md`.

- Design a product for new parents.
- Design a Google product for the visually impaired.
- Design a product for remote-first software teams.
- Design Spotify for kids under 12.
- Design an alarm clock for the deaf.
- Design a feature that helps Claude users discover advanced workflows.
- Design a product to help PhD students manage their literature reviews.
- Design a B2B onboarding product for a CRM.
- Design a feature in Figma for non-designers.
- Design a Stripe product for solo creators (Substack writers, etc.).
- Design a product for restaurant owners to handle inventory.
- Design a "co-pilot" for finance analysts at a Fortune 500.
- Design Instagram Reels for users over 50.
- Design a Notion feature for engineering teams.
- Design a Snowflake product for non-technical business analysts.
- Design something to reduce loneliness for elderly users.
- Design a product to help tourists in a foreign city.
- Design a feature in LinkedIn for laid-off workers.
- Improve YouTube Shorts.
- Improve Google Maps for people who can't drive.
- Improve Slack search.
- Improve the GitHub PR review experience.
- How would you redesign the Anthropic Claude API console for new developers?
- Design a product for AI safety researchers internally at Anthropic.
- Design a feature in Cursor for senior engineers vs. junior engineers.

## 2. Execution & Metrics ("metric is moving, diagnose it")

See `pm_metrics_diagnosis_framework.md` for the structured tree.

- DAU dropped 5% week-over-week. What do you do?
- Facebook Marketplace listings created per user is down 15% over 30 days. Diagnose.
- Stripe checkout conversion rose 12% overnight — investigate.
- Average session length on YouTube Shorts went up 20%. Is that good?
- A/B test shows new onboarding lifts D7 retention 8% but D30 is flat. Ship?
- WhatsApp message-sends-per-DAU dropped only in India. What's going on?
- Snowflake query latency p95 went up 30% on Tuesday. What do you investigate?
- Number of pull requests opened by GitHub Copilot users dropped 6% MoM. Why?
- Anthropic API tokens-per-customer dropped on enterprise tier. Diagnose.
- DAU is up but revenue is flat. What's happening?
- Click-through rate on Google search ads is up but conversion is down.
- Notification opt-out rate jumped after a UX change. What do you do?
- Free-to-paid conversion dropped after a pricing page update.
- A senior eng claims a metric instrumentation bug — how do you validate?
- You inherited a dashboard. How do you decide which metrics matter?
- Your PM peer claims their feature drove +5% DAU. How do you check?
- Pick a metric for a Notion-style doc product. Now defend it against an interviewer poking holes.
- Define success metrics for an LLM coding assistant.
- What guardrail metrics would you set for a recommender system?
- How would you measure quality of an AI assistant?
- Chatbot CSAT is high but retention is bad. What's wrong?
- Trust & safety incidents up 3x after a model upgrade. Roll back?
- Cost per query for a RAG system is up 40%. Investigate.

## 3. Strategy ("should we enter market X")

- Should Google enter the enterprise CRM market?
- Should Anthropic build a consumer product?
- Should Stripe acquire Plaid?
- Should Snowflake build its own LLM?
- Should Figma launch a slides product? (real, did happen)
- Should Slack invest in an AI assistant or partner with one?
- How should a vertical SaaS company think about entering AI?
- Build vs. buy: an OSS observability tool you could acquire vs. build in-house.
- Should a B2B PM tool offer a free tier?
- How would you think about Meta's strategy for a Gen-Z social product?
- Anthropic's GTM in financial services — what's the wedge?
- Should we expand Claude Code from individual devs to team plans?
- Evaluate the case for OpenAI launching a hardware device.
- How do you decide which platform (iOS, Android, web) to launch first?
- What's Apple's strategic moat in AI? Where could it lose?
- 10-year strategy for a developer-platform company facing LLM commoditization.
- A competitor just launched a free version of your paid product. Respond.
- Should Stripe move into B2B accounting software?
- How do you think about open-source as a strategic lever for a dev-tool startup?
- Defensibility: what makes an AI product moat-able?

## 4. Prioritization & Roadmapping

- Walk me through how you'd build a roadmap for [product] over the next year.
- Everything is P0. How do you prioritize?
- You have 3 engineers and 5 priorities. What gets cut?
- A senior exec wants Feature X; your data says Feature Y. Resolve.
- Apply RICE to these 4 initiatives. (Interviewer hands you 4 mini-PRDs.)
- How do you balance technical debt against feature work?
- A platform team wants to do an API rewrite. Your customers want new features. Decide.
- You have a $10M budget for 12 months. Where do you spend it?
- A new compliance requirement just hit. How does it change your roadmap?
- Your CEO says "we need an AI strategy." What do you do in week 1?
- How do you decide between depth (going deeper for power users) vs. breadth (new use cases)?
- B2B vs. PLG segments asking for different things — how do you split investment?
- A bug fix vs. a new feature with the same effort. Always pick the bug fix? Defend.
- You're 3 months into a 6-month project that's going badly. Cancel or push through?
- How do you decide what NOT to build?
- A customer is threatening churn unless you build X. Build it?

## 5. Technical / System Design (technical PMs)

For Stripe, Snowflake, Confluent, Databricks, Anthropic infra-PM roles. See [Aakash system design for PMs](https://www.news.aakashg.com/p/system-design-interview).

- Design a URL shortener (PM angle: API surface, abuse, monetization).
- Design rate limiting for an LLM API (per-user, per-key, per-org).
- Design webhooks for Stripe — failure modes, retry semantics, idempotency.
- Design a notification system for a B2B SaaS — how do you handle preferences, batching, channels?
- Design a feature flag system for a 1000-engineer company.
- Design API pagination for a list-heavy resource (e.g., transactions). Cursor vs. offset?
- Design search for a documentation site with 10k pages.
- Design a permissions model for a multi-tenant data platform.
- Design data retention/deletion for a product subject to GDPR.
- Design billing/metering for a usage-based AI API. Edge cases?
- Design an idempotency strategy for a payments API.
- How would you architect a real-time collaboration feature (à la Figma multiplayer)?
- Design a queue for prioritizing inference requests across customer tiers.
- API versioning: how do you ship a breaking change?
- Design observability for an AI agent product.
- Walk through the trade-offs in choosing a vector DB for production RAG.

## 6. Behavioral

Use STAR or DIGS (Lewis Lin's [DIGS = Dramatize, Indicate alternatives, Galvanize others, Surprise the interviewer](https://www.lewis-lin.com/blog/decode-and-conquer-sketchnote-frameworks-you-need-to-know-before-your-next-pm-interview)).

- Tell me about a time you disagreed with an engineer.
- Tell me about a product you killed. Why?
- Most ambiguous problem you've faced.
- A time you missed a deadline. What happened?
- Most contentious decision you've made and how you handled it.
- A time you had to influence without authority.
- A time you changed your mind based on data.
- A time your data was wrong.
- A peer PM you didn't get along with — how did you work it out?
- Time you took a calculated risk that didn't pan out.
- Most painful feedback you've received.
- A time you had to deliver bad news to a customer.
- Hardest stakeholder you've ever managed.
- A time when "good enough" was the right call.
- Tell me about an outcome you're proud of that no one else noticed.
- A time you advocated for a position your CEO disagreed with.
- A time you had to fire/manage out an underperformer.
- A 0-to-1 product you launched. What went well, what didn't?

## 7. Leadership (Senior/Staff/Principal-specific)

These are the questions that actually differentiate L7+ from L6.

- What does a Principal PM do that a Senior PM doesn't?
- How do you set strategy for a 100-person org?
- A team of 3 PMs reports to you (loosely). How do you raise the bar?
- How do you mentor a Senior PM who's stuck at their level?
- Walk me through a strategy doc you've written. What was the audience?
- How do you align 5 product teams on a single initiative?
- A peer Director is empire-building at your expense. What do you do?
- How do you decide what NOT to do at the org level?
- Tell me about a time you reorganized a team or process.
- A new VP arrives and disagrees with your strategy. Navigate.
- How do you handle a missed quarter at the org level?
- What's your philosophy on running quarterly business reviews?
- How do you create org-level OKRs that don't become theater?
- Walk me through how you'd run your first 30/60/90 days as a Principal PM.
- How would you think about hiring 5 PMs in a year?
- What's the difference between strategy and roadmap?
- How do you build a culture of writing on a product team?
- When have you fired/managed a low performer out? Walk me through it.

## 8. AI / ML PM Specific

See `pm_ai_ml_specific.md` for full treatment. Sample questions:

- How would you measure quality of an AI assistant? (Anthropic, OpenAI, Cursor)
- How do you decide between an LLM, a fine-tuned model, traditional ML, or rules-based approach?
- Walk me through how you'd build an eval suite for a coding agent.
- A model upgrade improved benchmarks but users complained. Diagnose.
- How do you handle hallucinations in a customer-facing product?
- Define a north star metric for an AI-powered support tool.
- A customer's prompt is leaking through to outputs. How do you respond?
- How do you price an AI feature — per-token, per-seat, per-outcome?
- Design a data flywheel for a Claude-powered support agent.
- What's the right human-in-the-loop UX for a high-stakes AI workflow?
- How would you think about safety/RLHF prioritization vs. capabilities?
- An AI product is great in demos but flops in production. What's wrong?
- How do you handle model regression between releases?
- Build vs. buy: foundation model, fine-tuning, prompt engineering — when which?
- Walk me through the lifecycle of an AI feature from idea to launch.
- A regulator is asking for explainability on your model's decisions. Respond.
- How do you measure "agentic" product quality vs. "chat" product quality?
- A red-team finds a jailbreak. What's your response playbook?
- How would you structure an AI PM team's roadmap vs. a traditional product team's?
- How do you set expectations with execs on an AI product where outputs are probabilistic?

---

## How to use this bank

- Don't memorize answers — practice structure. Run 1 question/day under timed conditions (45 min) and record yourself.
- Cross-train: a "metrics" question often becomes a "strategy" question with one follow-up. Be ready to pivot.
- For senior loops, the differentiator is rarely the framework; it's the **specificity of examples** and the **edge cases you anticipate before the interviewer raises them**.
- Reuse 5–7 strong stories across behavioral; map each story to multiple competencies (conflict, ambiguity, strategy, leadership) so you don't run out.
