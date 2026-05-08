# Developer Platform PMM Playbook

What's actually different about marketing to developers, dev-platforms, APIs, and infrastructure — and the interview cases that test whether you've been there. Reference notes for senior PMM interviews at AI infra, dev-tools, and platform companies (Anthropic, OpenAI, Honeycomb, Monte Carlo, Snorkel, Stacklok, Datadog/competitors, n8n, Privy, etc.).

---

## The Core Premise: Developers Hate Being Marketed To

- The buyer evaluates by trying, not by reading. Free tier, docs, and time-to-first-success matter more than messaging.
- Trust is technical. A misleading benchmark, sloppy docs, or a broken `curl` example destroys credibility you can't get back with a campaign.
- The customer self-serves through your docs to a working integration in 10 minutes — or they leave. Time-to-Hello-World is the most important PMM metric you don't own.
- Per [Bessemer's developer-platform PLG playbook](https://www.bvp.com/atlas/how-developer-platforms-scale-with-product-led-growth-strategies), bottoms-up adoption — followed by methodical expansion to enterprise — is the canonical motion. SendGrid did this to 136% NRR by month 12.

## Bottom-Up vs. Top-Down — when each works

- **Bottom-up (PLG)** wins when: individual dev can get value alone, free tier doesn't cannibalize paid (usage caps + enterprise features), the product spreads inside accounts, and procurement can be deferred until ARR is significant. Examples: Stripe, Twilio, MongoDB Atlas, Vercel, Cursor, Anthropic API.
- **Top-down (sales-led)** wins when: the use case requires platform decisions (data residency, security review, multi-team rollout), or the buyer (CIO, CISO, head of platform) doesn't want their developers picking. Examples: Snowflake's enterprise motion, Confluent for big logo, Databricks early days.
- **Hybrid (most modern infra)** — both at once. PLG to capture the dev signal, sales to convert it to enterprise contracts. The PMM job is making both motions work without contradicting each other.

## The Dev-Led Growth Funnel (and what PMM owns at each stage)

- **Awareness**: HN, Twitter/X, LinkedIn, Reddit, technical blogs, conference talks, podcast tours. PMM owns: launch strategy, narrative, post-launch comms.
- **Trial / activation**: Docs, quickstarts, tutorials, free tier, examples repo. PMM owns: messaging in docs intros, persona-targeted quickstarts, comparison pages.
- **Habit / paid conversion**: Usage milestones, in-product upgrade prompts, success emails. PMM owns: pricing page, packaging, conversion narrative.
- **Team adoption**: Workspace/org features, admin controls, SSO. PMM owns: team-tier positioning, expansion playbook for sales.
- **Enterprise**: Security review materials, contract terms, MSA, references. PMM owns: enterprise positioning, analyst story, customer references program, RFP responses.

## Docs as Marketing — why senior PMM cares

- Docs are the highest-traffic owned channel for any dev product. More devs land on `/docs/quickstart` than on `/blog`.
- Conversion rate from "started a quickstart" to "successful first call" is a top-3 funnel metric. Owned by docs+DX, but PMM is on the hook if the messaging in docs intros is off.
- Comparison pages ("X vs. Y") drive massive bottom-of-funnel traffic and are PMM's competitive showcase. Honeycomb's [vs Datadog page](https://www.honeycomb.io/why-honeycomb/comparisons/datadog) is the canonical example.
- API reference quality + SDK quality = trust signal that no marketing site copy can fake.
- Docs need a content strategy — categorized by persona (backend dev, ML eng, platform eng, security) and stage (evaluating, integrating, operating).

## PMM <> DevRel Relationship — where it works and where it breaks

- **DevRel owns**: dev community trust, technical content, conference presence, dev advocacy, dogfooding the product.
- **PMM owns**: strategy, positioning, launch narrative, pricing, competitive intel, sales enablement, analyst relations.
- **Conflict zones**: launch messaging (DevRel says "developers will see through that"; PMM says "the press headline matters"), tone (DevRel: technical, neutral; PMM: differentiated, sometimes punchier), pricing communication (DevRel: hates surprises; PMM: timing is strategic).
- **Healthy pattern**: PMM brings strategy and message frame; DevRel pressure-tests authenticity and writes the technical proof. Co-author launch posts. Joint on-call for dev community fires.
- **Unhealthy pattern**: PMM treats DevRel as a content factory. DevRel treats PMM as marketing-fluff cops. Both signs of weak senior PMM leadership.

## Pricing for APIs and Developer Platforms

- **Free tier**: not a charity, it's the demand-gen line item. Generous enough to ship a prototype, capped enough to force upgrade for production. (Anthropic's $5 trial credit, OpenAI's free credits at signup, Vercel's hobby tier.)
- **Pay-as-you-go (usage)**: per token / call / GB / event. Aligns cost to value, exposes you to inference cost spikes, easy procurement-friendly when paired with prepay commits.
- **Tiered packages (Free / Pro / Team / Enterprise)**: standard SaaS template. Differentiate on: usage caps, support SLA, security/compliance features, admin controls, dedicated capacity.
- **Enterprise contract** (annual commit, custom rates, dedicated capacity, MSA): unlocks data residency, BYOC, audit logs, SCIM/SSO, dedicated CSM. PMM owns the enterprise SKU narrative.
- **Capacity commit / reserved compute**: sells like a cloud commit; predictable revenue, customer locks in volume discount. AWS Bedrock + Anthropic both offer this.
- See [Stripe's API pricing guide](https://stripe.com/resources/more/ai-saas-pricing-models) and [Bessemer pricing playbook](https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook).

## Land-and-Expand Mechanics

- **Land**: single dev signs up, builds a prototype on free tier, hits limit, upgrades to Pro. Average 1–4 weeks.
- **Expand within team**: dev shares with 2–5 teammates; team-tier upsell triggered by collaboration features (shared workspaces, audit, SCIM).
- **Expand within company**: a second team in the same domain finds you (often through the first team's dogfooding or internal Slack). Now you have 2–5 teams in the company on Pro.
- **Enterprise conversion**: security review begins. PMM enters the loop. Enterprise SKU sells governance, compliance, data residency, dedicated infra, support SLA.
- **Multi-year commit**: bundle add-ons (premium support, training, partner SI work), migrate from per-call to capacity commit. CFO conversation.
- The "land" is owned by docs+pricing-page+free-tier; "expand" is owned by sales+CS — but PMM scripts both motions.

## Competitive Positioning — Two Canonical Patterns

### Snowflake vs. Databricks — the "two paradigms" pattern

- **Snowflake** positions on simplicity, SQL-native analytics, separation of storage/compute, governance and ease for the data team. ([Snowflake comparison page](https://www.snowflake.com/en/snowflake-vs-databricks/))
- **Databricks** positions on flexibility, ML/AI workloads, the Lakehouse architecture, unified data engineering + data science. ([Databricks comparison page](https://www.databricks.com/databricks-vs-snowflake))
- The pattern: each refuses to compete on the other's strength. Snowflake doesn't fight on ML maturity; Databricks doesn't fight on SQL ergonomics. Both grew to $20B+ ARR by holding their ground.
- PMM lesson: pick the wedge you can hold for 10 years. Don't oscillate.

### Datadog vs. Honeycomb — the "philosophy difference" pattern

- **Datadog** positions as the all-in-one ops platform: metrics-first, hundreds of integrations, single pane of glass for SRE / SecOps / platform. Wins on breadth and brand.
- **Honeycomb** positions on observability for high-cardinality systems: events not metrics, debug-the-unknown, built for distributed systems engineers. ([Honeycomb vs Datadog](https://www.honeycomb.io/why-honeycomb/comparisons/datadog))
- Honeycomb doesn't try to out-integration Datadog. They claim a different problem space ("debugging unknowns in complex distributed systems") that the all-in-one tool genuinely struggles at.
- PMM lesson: when the incumbent owns "everything," the wedge is "the problem they're worst at." Define a category they cannot follow into without breaking their own positioning.

## Common Interview Cases (Developer Platform / Infra)

### Case 1 — "Launch a new SDK in our developer platform"

What they're testing: do you understand the dev funnel, or do you just know SaaS launches?

- **Clarify**: which language, which segment of devs (web, mobile, ML, embedded), what's the existing surface?
- **Pre-launch**: closed beta with 20–50 design partners, public docs in draft, GitHub repo with examples, getting-started video. Beta testimonials.
- **Launch day**: HN post, technical blog post co-authored with eng, Twitter/X thread, dev-newsletter sponsorships, conference talk submission. NOT a press blast.
- **Activation week 1**: monitor signups, time-to-first-call, error rates in onboarding. Fix docs friction live.
- **Month 1 metric**: # successful integrations, % of new signups using the SDK, paid conversion rate from SDK-onboarded users.
- **Risks**: SDK feels half-baked → trust hit. Bad first error message → churn. Comparison content lands before yours → narrative loss.

### Case 2 — "Our free tier is being abused; usage cost is killing margin"

What they're testing: pricing nuance + judgment.

- Diagnose: is it abuse, or is it healthy adoption that's just expensive? Cohort the high-usage free users — are they becoming paying accounts later?
- If healthy: add soft caps + upgrade prompts, don't kill the free tier. Free is your demand gen.
- If abusive: tighter rate limits, identity verification, BYOK for high-usage cases, abuse-detection.
- Communicate as gracefully as possible — devs HATE retroactive limits. Grandfather existing users where possible. Pre-announce.
- Revisit pricing structure — maybe the issue is the free tier is the wrong shape, not too generous.

### Case 3 — "Move us upmarket from $20/mo to $200K enterprise"

What they're testing: do you understand land-and-expand or do you assume "more sales reps" is the answer?

- Audit existing customer base — which accounts have organic team-level usage? Those are your enterprise pipeline.
- Build the enterprise SKU: SSO, audit logs, data residency, BYOC, dedicated support, MSA. Each is a checklist gate for procurement.
- Hire 1–2 enterprise AEs (not a team of 10) — sized to the qualified inbound from existing accounts.
- Build the references program: 5 lighthouse customers, 1 case study each, 2 willing to take reference calls.
- Analyst (Gartner / Forrester) brief if budget allows; not table stakes early.
- Sequence: prove with 5 enterprise wins → case studies → field marketing program → analyst → sales scale-up.

### Case 4 — "A hyperscaler ships our exact product as a free service"

What they're testing: panic management.

- Don't drop price first. Hyperscalers commoditize but often ship 6 months behind on features and 12 months behind on dev-experience.
- Identify the enterprise concerns the hyperscaler can't solve: vendor lock-in, multi-cloud, OSS commitment, dev experience, neutrality, model/feature roadmap velocity.
- Reposition on dev-experience and depth — your fastest moat in the next 12 months.
- Talk to top 50 customers in week 1 to pre-empt churn conversations.
- Long-term: deepen on the 1–2 use cases the hyperscaler treats as table stakes.

## Reference Sources

- [Bessemer dev-platform PLG playbook](https://www.bvp.com/atlas/how-developer-platforms-scale-with-product-led-growth-strategies)
- [Bessemer AI pricing playbook](https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook)
- [a16z dev-tools writing](https://a16z.com/category/enterprise/) — Martin Casado, Sarah Wang, Pranav Singhvi
- [Lenny's Newsletter on PLG and pricing](https://www.lennysnewsletter.com/)
- [Honeycomb's positioning content](https://www.honeycomb.io/why-honeycomb)
- [Snowflake comparison center](https://www.snowflake.com/en/snowflake-vs-databricks/) and [Databricks counterpart](https://www.databricks.com/databricks-vs-snowflake) — read both
