# AI / LLM / Agent Product Marketing Landscape (2025–2026)

A senior PMM's working map of the AI product marketing landscape circa 2025–2026: how the market stack is structured, how to position at each layer, the pricing models that have actually stuck, the terminology you must use fluently in interviews, and 3 example cases interviewers commonly run.

This is reference / intel — not a framework. If they ask "how do you think about AI products?" you should be able to draw the stack on a whiteboard and explain who pays whom.

---

## The AI Product Stack (and where companies sit)

Five layers, top to bottom. Different positioning, pricing, and buyers at each.

- **Applications** — end-user AI products. ChatGPT, Claude.ai, Cursor, Perplexity, Harvey, Glean, Cognition (Devin), Hebbia, Decagon, Sierra. Sell outcomes; consumer or workflow buyers. Pricing: per-seat, per-resolution, hybrid.
- **Agent platforms / orchestration** — frameworks and runtime for building agents. LangChain, CrewAI, AutoGen, Vercel AI SDK, n8n, Parloa (vertical), Decagon (vertical CX). Sell speed-to-build and reliability. Buyer: developer + platform engineering.
- **Foundation models** — Anthropic Claude, OpenAI GPT family, Google Gemini, Meta Llama, Mistral, xAI Grok. Sell capability + safety + cost-per-quality. Buyers: developers, enterprise platform teams.
- **AI infrastructure / dev-tools** — observability (LangSmith, Helicone, Braintrust, Arize), evals (Patronus, Snorkel, Scale), vector DBs (Pinecone, Weaviate), inference (Together, Fireworks, Modal, Baseten), RAG infra (LlamaIndex). Sell reliability, speed, savings. Buyers: ML platform / AI eng.
- **Compute** — GPUs and clouds: NVIDIA, CoreWeave, Lambda, AWS / GCP / Azure. Sell capacity and economics. Buyers: infra leaders, CFO-adjacent.

[Bessemer's AI roadmap](https://www.bvp.com/atlas) and [a16z's AI canon](https://a16z.com/ai-canon/) are the cleanest public maps of this stack.

## Positioning by Layer — the senior-PMM lens

- **Foundation models**: position on a 3-axis trade-off — capability (frontier benchmarks, agentic SWE, long-context), safety/reliability (eval scores, refusal patterns, RSP commitments), and cost-per-task. Avoid raw IQ wars. Anthropic positions Claude on "best at coding + safety + harder enterprise tasks." OpenAI positions on "most general capability + ecosystem." Google on "multimodal + Google data integration." See [Claude Opus 4.7 launch](https://www.anthropic.com/news/claude-opus-4-7) for the canonical axis-set.
- **Agent platforms / vertical agents**: position on time-to-deployed-agent and outcome reliability, NOT model quality. Buyers don't care what model is under the hood; they care that the AR agent answers correctly 95% of the time.
- **AI infra / dev-tools**: position on "what breaks at scale that we fix" — eval coverage, hallucination detection, latency, cost. Bottom-up developer adoption, top-down enterprise sale.
- **Applications**: position on the unit of work delivered. "Closes a ticket," "drafts a memo," "passes a code review." Don't sell the AI; sell the outcome.

## Pricing Models for AI Products — what has actually stuck

Per [Bessemer's AI Pricing Playbook](https://www.bvp.com/atlas/the-ai-pricing-and-monetization-playbook) and [Stripe's AI pricing guide](https://stripe.com/resources/more/ai-saas-pricing-models):

- **Token / API call pricing** (foundation models, LLM gateways): cost-aligned, technical-buyer-friendly, opaque to economic buyers. Anthropic, OpenAI, Together — all token-based with input/output split.
- **Per-seat** (apps, copilots): familiar to procurement, breaks down when usage is asymmetric. Cursor still per-seat with usage caps. ChatGPT Enterprise per-seat.
- **Per-resolution / per-outcome** (agents, support, sales): Intercom Fin at $0.99/resolution, EvenUp per-letter, Decagon per-conversation. Highest value alignment, highest forecast variance.
- **Hybrid: platform fee + usage** (most enterprise AI): predictable base + expansion upside. Most common 2026 enterprise pattern.
- **Compute-credits** (foundation model / cloud inference): prepaid pools, FinOps-friendly. AWS Bedrock, Azure OpenAI use this.
- **Free tier as marketing** (dev tools, chat apps): the free tier IS the demand-gen channel. Claude.ai, ChatGPT, Cursor, GitHub Copilot all use generous free tiers.

The 2026 consensus pattern: **base subscription + metered AI consumption (tokens or outcomes) + tiered enterprise SKU**. See [PYMNTS analysis](https://www.pymnts.com/news/artificial-intelligence/2026/ai-moves-saas-subscriptions-consumption/) on the SaaS-to-consumption shift.

## Common Interviewer Probes (and what they're looking for)

- **"How would you position a foundation model vs. an app built on it?"** — they want to hear that you understand the buyer is different (developer/platform vs. end-user/business buyer), the unit of value is different (capability vs. outcome), and the moat is different (cost+safety+capability vs. workflow+data+distribution).
- **"How do you think about evals as a GTM lever?"** — best answer: evals aren't just QA, they're proof points for sales conversations and trust-building with safety/risk teams. Public benchmarks (SWE-bench, MMLU, GPQA) are top-of-funnel. Customer-specific evals close enterprise deals. Eval-driven case studies are the #1 conversion asset for AI infra products.
- **"What's the GTM motion for a developer AI product?"** — bottom-up: free tier → docs/community → individual dev signs up → team adoption → procurement conversation. Don't lead with sales. See [Bessemer's PLG playbook](https://www.bvp.com/atlas/how-developer-platforms-scale-with-product-led-growth-strategies).
- **"How do you avoid AI-hype messaging?"** — name the real workflow. Don't say "AI-powered." Say "drafts the first version of your SOC 2 narrative in 90 seconds." Anchor on the unit of saved work.
- **"How do you compete with OpenAI / a hyperscaler?"** — pick the wedge: vertical depth, safety/compliance, cost/latency, or workflow ownership. Don't try to out-frontier them.

## Required Terminology (fluency check)

Be able to define these crisply, in one line, without hedging:

- **RAG (retrieval-augmented generation)** — pulls relevant docs into the model's context at inference time so it answers from your data, not just training data
- **Eval / eval suite** — a standardized test for model outputs; can be golden-dataset, LLM-as-judge, or human-rubric. Public ones: SWE-bench, MMLU, GPQA, HumanEval. Custom ones are the differentiator.
- **MCP (Model Context Protocol)** — open standard for connecting AI assistants to external tools and data; introduced by Anthropic Nov 2024, OpenAI adopted Mar 2025, donated to Linux Foundation Dec 2025. 97M+ installs in 16 months per [Anthropic and ecosystem reporting](https://beingguru.com/anthropic-mcp-hits-97-million-installs/).
- **Function / tool calling** — LLM emits structured calls to functions you've registered; the basis of all agent behavior
- **Agent / agentic workflow** — multi-step LLM execution with tools, memory, and a goal — vs. single-turn chat
- **Post-training** — supervised fine-tuning + RLHF/RLAIF + constitutional AI on top of a pre-trained base; where personality and safety behaviors come from
- **Distillation** — training a smaller, cheaper model to mimic a larger one (Haiku from Sonnet, etc.)
- **Constitutional AI** — Anthropic's method of using AI feedback against a written principle set instead of human ranking. See [Anthropic research](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback).
- **Inference vs. training** — running the model (per-query cost) vs. building it (one-time, capex-heavy)
- **Context window** — how many tokens the model can attend to at once; 200K standard, 1M frontier in 2026
- **Latency / TTFT (time to first token)** — UX-critical for chat; below 1s feels real-time
- **Hallucination** — confident wrong answer; mitigated by RAG, evals, citations, refusal training
- **AI Safety Levels (ASL)** — Anthropic's RSP capability tiers (1–4); controls release and deployment based on demonstrated risk. See [RSP v3](https://www.anthropic.com/news/responsible-scaling-policy-v3).
- **Computer use** — a model interacting with a screen/OS like a human; Anthropic launched in Oct 2024
- **Agent SWE** — autonomous coding agent; benchmarked on SWE-bench Verified
- **Foundation model** — large general-purpose pre-trained model (Claude, GPT, Gemini, Llama, Mistral)
- **Frontier model** — state-of-the-art capability tier (current frontier ~Opus 4.7, GPT-5-class, Gemini 2.5 Ultra)

## Three Worked Mini-Cases

### Case 1 — "Position Claude Opus 4.7 to a CIO at a Fortune 500 bank"

The buyer cares about: regulatory risk, data sovereignty, cost predictability, safety/audit. NOT raw benchmarks.

- Lead with **safety + governance** (RSP, ASL framework, no training on customer data, deployment options on AWS Bedrock / Azure / GCP) — not benchmarks
- Anchor capability through **a workflow they recognize** — "drafts a credit memo from a 200-page rate filing in under 2 minutes" beats "70% on CursorBench"
- Pricing message: predictable token rates ($5/$25 per M, [unchanged from 4.6](https://www.anthropic.com/news/claude-opus-4-7)) + enterprise contracts; offer prepaid commit
- Risk-frame: vendor diversification — Claude alongside their existing OpenAI Azure deployment, not as replacement
- Proof: case studies in financial services, SOC 2 / ISO / HIPAA, data residency commitments

### Case 2 — "GTM for a vertical AI agent for insurance claims"

- ICP: claims operations leaders at mid-market P&C insurers (not CTOs)
- Wedge: per-claim settled cost goes from $X to $Y; agent handles first-notice-of-loss intake end-to-end
- Pricing: per-claim resolution OR base platform fee + claim-volume tier (hybrid)
- GTM: top-down at first — direct sales, claims-conference presence, big logo lighthouse (Allstate, Progressive). PLG comes after.
- Eval story: reasoned outputs auditable, % of claims fully automated vs. human-in-loop, error rate vs. human baseline
- Moat over horizontal AI (Claude/ChatGPT direct): regulatory artifacts, claims data, integration with Guidewire/Duck Creek, vertical eval suite

### Case 3 — "Competitor (OpenAI) drops a free model that matches your paid tier"

- Stop reflex of cutting price first
- Re-articulate the wedge: safety, enterprise controls, data handling, refusal behavior, support SLAs, model governance — what an OpenAI freebie cannot match
- Reframe pricing: hybrid plan with usage commit + enterprise SKU; emphasize TCO not list
- Update sales narrative within 72 hours; battlecard refresh; analyst briefing in week 1
- Customer-success outreach to top 50 accounts before they ask; pre-empt the churn conversation
- Build a public response — measured, technical, not defensive (Anthropic's typical playbook)

## Reference Sources

- [Anthropic news / launches](https://www.anthropic.com/news) — primary source for Claude releases, MCP, Computer Use, RSP
- [Bessemer Atlas](https://www.bvp.com/atlas) — pricing, GTM, AI roadmap
- [a16z AI Canon](https://a16z.com/ai-canon/) — foundational reading
- [Lenny's Newsletter](https://www.lennysnewsletter.com/) — operator-level GTM and PMM playbooks
- [LangChain / LangSmith blog](https://blog.langchain.dev/) — agent ecosystem and observability
- [OpenAI blog](https://openai.com/blog) — competitor positioning, current frontier
