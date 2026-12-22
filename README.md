# AI Pricing, Coding Plans, Free Quotas & Startup Cloud Credits Benchmarks

[简体中文](./README.zh-CN.md) | **English**

Open, **daily-synced** Markdown reference tables for **AI Coding Plans / Token Plans** (95% prompt-cache benchmark), **verified official free AI quotas & all active community free relays**, **30 equity-free AI/cloud startup credit grants**, **global regional official subscription prices**, and **LLM API relay identity verification statistics** — maintained by **[MoZhenZhen (模真真)](https://mozhenzhen.com/en)** (*Before you buy AI, check MoZhenZhen*).

> **Why this repo exists**: AI pricing, free tiers, and startup credits change constantly, and headline monthly fees hide major traps (such as plans that charge cached tokens at 100% rate or unofficial API relays substituting cheaper models). This repository publishes clean, verifiable, zero-hype Markdown snapshots synced **every day** directly from live public data so both developers and AI coding assistants can inspect real numbers fast.

---

## Quick Navigation

| Dataset | What's Inside | Sync Frequency | Live Interactive Page |
| --- | --- | --- | --- |
| **[AI Coding Plans & Token Plans](./data/coding-plans.md)** | **141** personal plans across **45** providers (Alibaba Cloud, ByteDance Volcengine, Baidu Qianfan, Tencent Cloud, GLM, MiniMax, Kimi, StepFun, Cherry Studio, Claude, ChatGPT, Gemini, Cursor, GitHub Copilot, TRAE, etc.) under a **95% cache coding workload** | Daily (02:00 UTC) | [mozhenzhen.com/plans](https://mozhenzhen.com/plans) |
| **[Official Free AI Quotas & Free Relays](./data/free-ai-quotas.md)** | **122** verified official free AI quotas (**59** with free API access) + **25** paid-member perks + **all 100** active community free relays | Daily (02:00 UTC) | [mozhenzhen.com/wool](https://mozhenzhen.com/wool) |
| **[AI & Cloud Startup Credit Grants](./data/startup-cloud-credits.md)** | **30** verified equity-free AI/cloud startup credit programs (**22** global + **8** China domestic; **23** eligible for bootstrapped / self-funded teams without VC backing) | Daily (02:00 UTC) | [mozhenzhen.com/startup](https://mozhenzhen.com/startup) |
| **[Global Official Subscription Prices](./data/official-subscription-prices.md)** | **1,933** verified regional official price points across **62** multi-region monthly plans (Gemini, ChatGPT, Claude, Grok, Kimi, etc. across Web, App Store & Google Play) | Daily (02:00 UTC) | [mozhenzhen.com/ai-accounts/official-prices](https://mozhenzhen.com/ai-accounts/official-prices) |
| **[LLM Relay Identity Verification Report](./data/verification-methodology.md)** | Anonymized macro statistics from **9,591** official-benchmark fingerprint checks across **1,605** third-party API relays (**154,771** total public reports across **7,847** relays), plus how to self-check | Periodic snapshot | [mozhenzhen.com/verify](https://mozhenzhen.com/verify) |

---

## Key Takeaways (Snapshot: 2026-12-22)

### 1. The Hidden "No-Cache-Savings" Trap in Coding Plans
Agentic coding tools (Claude Code, Codex, Cursor, Cline, etc.) routinely hit **90%–99% prompt cache rates**. Whether a Token Plan discounts cached reads makes a massive difference:
- **Same vendor, same price, 16x difference**: On Baidu Qianfan's ¥39/mo Lite tier, the **Token-quota mode** counts cached tokens at full rate (`0.42 亿 / 42M` tokens on DeepSeek V4.1 Flash at 95% cache, equivalent to only ¥7.1 of official pay-as-you-go API); the **Points-quota mode** at the exact same ¥39/mo reflects cache savings (`6.84 亿 / 684M` tokens, equivalent to ¥115 — **2.9x** the monthly fee).
- **High-leverage China direct-buy plans**: Zhipu GLM Plans (¥118–¥1,078/mo, **6.1x–9.4x** official API value at 95% cache plus night discounts), Alibaba Cloud Bailian Token Plan, StepFun Step Plan, Kimi Code, MiniMax M Plan CN, and Cherry Studio Cherry Plus (¥19.9/mo).
- **Global subscriptions**: Claude Pro ($20/mo), ChatGPT Plus ($20/mo), and Google AI Pro ($19.99/mo) deliver strong effective token multiples within official rate windows, while IDE plans like Cursor and GitHub Copilot trade raw token volume for integrated editor workflows.

See all 141 tiers in [`data/coding-plans.md`](./data/coding-plans.md) or test your own monthly volume and cache ratio (0% / 50% / 95% / 99%) at [mozhenzhen.com/plans](https://mozhenzhen.com/plans).

### 2. Verified Free AI Quotas & All 100 Active Community Free Relays
As of **2026-12-22**, MoZhenZhen tracks **122 active official free AI offers** (**59 with direct API access**), **25 paid-member extra perks**, and **100 active community free relays**:
- **Daily refreshing free APIs (`37` offers)**: Cloudflare Workers AI (`10,000` neurons/day), NVIDIA NIM (free developer API across leading open models), OpenRouter (`50` req/day free, `1,000`/day after $10 lifetime balance), Groq, Zhipu GLM Flash free models, SiliconFlow free tier, ModelScope daily credits, AMD Token Factory.
- **Monthly & student grants (`27` offers)** + **New-user trial credits (`44` offers)** + **Limited-time campaigns (`14` offers)**.

See every active item with direct official links and step-by-step guides in [`data/free-ai-quotas.md`](./data/free-ai-quotas.md).

### 3. Equity-Free AI & Cloud Startup Credits (30 Verified Programs)
For indie developers and early-stage AI teams, [`data/startup-cloud-credits.md`](./data/startup-cloud-credits.md) tracks **30 verified official startup credit programs** (**23 open to bootstrapped / self-funded teams** without VC backing), including Google Cloud for Startups (up to $350k), AWS Activate, Microsoft for Startups, Cloudflare for Startups, NVIDIA Inception, Alibaba Cloud AI Catalyst, Tencent Cloud, Huawei Cloud, Volcengine, Modal, Supabase, Datadog, PostHog, Sentry, and GitHub. Pair it with the interactive [First-Year Startup Cost Calculator](https://mozhenzhen.com/startup/calculator).

### 4. Global Official Subscription Regional Price Gaps
[`data/official-subscription-prices.md`](./data/official-subscription-prices.md) summarizes **1,933 verified official regional price points** across **62** multi-region monthly subscriptions — showing up to **40%–49%** official regional spread on Google AI Pro/Ultra, ChatGPT Go/Plus/Pro, Claude Pro, and Grok across Web, App Store, and Google Play.

### 5. Third-Party API Relay Identity Verification Reality Check
Between **2026-09-24** and **2026-12-22**, strict official-benchmark fingerprint checks on MoZhenZhen recorded **9,591 public reports** across **1,605 third-party API relays** (out of **154,771** total published verification reports across **7,847** relays):
- Overall pass rate (`Identity Matched`): **64.2% · 6,159/9,591** (`21.6%` mismatched, `14.2%` inconclusive/borderline).
- Last 30 days (`2026-11-22` – `2026-12-22`): **68.2% · 4,069/5,963** matched (`17.3%` mismatched).
- Among **461** relays with ≥ 5 public fingerprint reports, only **100** (`21.7%`) maintained zero mismatch records.

Full model-by-model breakdown and pre-purchase checklist: [`data/verification-methodology.md`](./data/verification-methodology.md).

---

## AI Assistant: Skill + 22 Read-Only MCP Tools + `.md`

Instead of relying only on daily snapshots, your chat AI or coding agent can query MoZhenZhen's live read-only public data directly — **no login, no API key required**. Interactive setup & live sandbox: **<https://mozhenzhen.com/ai-assistant>**.

1. **Universal Agent Skill (`SKILL.md`)**
   - Canonical skill file: <https://mozhenzhen.com/SKILL.md>
   - Dedicated Skill repo: **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**
   - Install with one command in Claude Code, Cursor, Codex, or any Agent Skills client:
     ```bash
     npx skills add mozhenzhen/mozhenzhen-skill
     ```
2. **Read-Only MCP Server (Streamable HTTP · 22 Public Tools)**
   - Endpoint: `https://mozhenzhen.com/api/mzz/mcp`
   - Claude Code one-liner:
     ```bash
     claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
     ```
   - **22 read-only public tools across 4 categories**:
     - **Relay Verification & API Pricing (6)**: `search_providers`, `get_provider_detail`, `check_provider_verification`, `compare_model_prices`, `check_price_fairness`, `get_relay_market_prices`
     - **Coding Plans & Official Subscriptions (4)**: `compare_subscription_plans`, `compare_official_subscription_prices`, `compare_gift_card_prices`, `search_account_market`
     - **Free Quotas, Updates & Guides (5)**: `list_daily_wool`, `list_free_relays`, `get_daily_updates`, `search_account_guides`, `get_account_guide`
     - **AI Startup Credits, Toolbox & OPC Policies (7)**: `search_startup_cloud_credits`, `search_startup_toolbox`, `estimate_startup_plan`, `search_opc_policies`, `search_opc_parks`, `get_compliance_guide`, `search_startup_cases`
   - Full tool table & parameters: **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**
3. **Clean Markdown Companion Pages (`.md`)**
   - Site overview for LLMs: <https://mozhenzhen.com/llms.txt> and <https://mozhenzhen.com/llms-full.txt>
   - Append `.md` to supported detail pages for zero-HTML Markdown output (`/models/{slug}.md`, `/providers/{slug}.md`, `/plans/{slug}.md`, `/wool/{slug}.md`, `/guides/{slug}.md`, `/ai-accounts/official-prices/{product}/{plan}.md`).

---

## Reproducing Locally

```bash
python3 scripts/sync_public_data.py
```

The sync script uses Python's standard library only, calls only public `https://mozhenzhen.com` endpoints, and requires zero secrets.

## License & Attribution

- Sync scripts and repository templates: [MIT License](./LICENSE).
- Markdown benchmark tables in `data/`: CC-BY-4.0 with attribution to [MoZhenZhen](https://mozhenzhen.com). Where third-party open-source quota observations are used for subscriptions without published official caps, attribution to [codingplan.fyi](https://codingplan.fyi) (MIT) and [realapipricing.com](https://realapipricing.com) (MIT) is preserved row by row.
