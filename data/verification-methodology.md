# LLM API Relay Identity Verification: Methodology & Macro Statistics
# 大模型 API 中转站真假验真：方法说明与宏观公开统计

> **Snapshot Updated / 更新时间**: `2026-12-22`  
> **Live Verification Tool / 在线免费验真入口**: <https://mozhenzhen.com/verify>  
> **Public Reports Directory / 公开验真报告库**: <https://mozhenzhen.com/providers> · English portal: <https://mozhenzhen.com/en>

---

## 1. Why Third-Party Relays Need Identity Checks / 为什么要验真？

When developers buy discounted API access from third-party LLM relays, the nominal model name in the response payload (`model: "claude-opus-5.5"`) is trivial to spoof. Common real-world anomalies include:
- Routing a flagship model name to a cheaper sibling or older version during peak hours;
- Serving a self-hosted or third-party re-quantized deployment of an open-weights model whose behavior diverges from the vendor's official endpoint;
- Continuing to sell a model that the official vendor has already deprecated or retired.

在第三方 API 中转站购买大模型接口时，接口返回的模型名字段可以被任意改写。常见风险包括：把高价旗舰模型路由到低价或旧版模型、用与官方表现不一致的第三方量化/自部署版本冒充官方接口，或者继续售卖官方已经停服的模型。

---

## 2. How MoZhenZhen Verifies Model Identity / 模真真的官方基准比对方法

Since **2026-09-24**, MoZhenZhen's primary text-model verification uses **multi-round independent sampling against official vendor reference baselines**:

1. **Official Baselines Only / 只认官方基准**：Reference baselines are collected exclusively from the model vendor's own official API or vendor-authorized cloud endpoints. Third-party relays and unofficial hosts are never used as ground truth.
2. **Multi-Round Independent Sampling / 多轮独立采样**：When a user submits an API base URL and key at [mozhenzhen.com/verify](https://mozhenzhen.com/verify), the test runs multiple independent rounds against the target endpoint and compares behavioral distributions against the official reference bank.
3. **Clear, Non-Speculative Outcomes / 清晰、不臆测的结论**：
   - **身份一致 (`Identity Matched`)**：Behavior aligns with the claimed official model within verified thresholds.
   - **身份不符 (`Identity Mismatched`)**：Behavior diverges significantly from the claimed official model. Note: we report only that it does not match the claimed official model — we do not speculate which other model it might be.
   - **无法判定 / 高度相似未达确认标准 (`Inconclusive`)**：Two official sibling models are too close in behavior or boundary conditions prevented a definitive call.

> **Scope Boundary / 边界说明**：To prevent relays from gaming or memorizing verification prompts, prompt formats and sample counts are intentionally not published. Verification checks model identity only — it does not represent long-term uptime or network latency, and MoZhenZhen does not publish latency or stability scores.

---

## 3. Macro Statistics (Official Fingerprint Era: 2026-09-24 – 2026-12-22)

> Note: Across all public verification versions since `2026-06-28`, MoZhenZhen has published **154,771** public verification reports covering **7,847** third-party relays. The macro table below isolates the strict official-fingerprint standard (`2026-09-24.v1`) so methodology stays apples-to-apples.

| Metric / 统计维度 | Count / 数值 | Share / 占比 |
| --- | --- | --- |
| Total public official-fingerprint reports (`2026-09-24` – `2026-12-22`) | **9,591** | 100% |
| — Identity Matched / 身份一致 | **6,159** | **64.2%** (`6,159/9,591`) |
| — Identity Mismatched / 身份不符 | **2,071** | **21.6%** (`2,071/9,591`) |
| — Inconclusive & Borderline / 无法判定与未达确认标准 | **1,361** | **14.2%** (`1,361/9,591`) |
| Last 30 days (`2026-11-22` – `2026-12-22`) total public reports | **5,963** | 100% |
| — Last 30 days Identity Matched / 近 30 天身份一致 | **4,069** | **68.2%** (`4,069/5,963`) |
| — Last 30 days Identity Mismatched / 近 30 天身份不符 | **1,030** | **17.3%** (`1,030/5,963`) |
| Unique third-party relays covered by fingerprint checks | **1,605** | — |
| Relays with ≥ 5 public fingerprint reports | **461** | 100% |
| — Relays with **0** mismatch records (≥ 5 reports) | **100** | **21.7%** (`100/461`) |
| — Relays with ≥ 1 mismatch record (≥ 5 reports) | **361** | **78.3%** (`361/461`) |
| — Relays with ≥ 50% mismatch rate (≥ 5 reports) | **85** | **18.4%** (`85/461`) |

---

## 4. Last 30 Days Pass Rate by Popular Models (`2026-11-22` – `2026-12-22`)

Only models with at least 40 public official-fingerprint reports in the past 30 days are listed below:

| Model / 模型 | Pass Rate (Matched / Total) / 通过率 | Mismatched / 不符份数 | Inconclusive / 未判定 | Live Model Page / 模真真实时页 |
| --- | --- | --- | --- | --- |
| **GPT-6.2 Sol** | **75.3%** · `541/718 份` | 94 | 83 | [View](https://mozhenzhen.com/models/gpt-6-2-sol-3107) |
| **GPT-6.3 Astra** | **85.4%** · `595/697 份` | 67 | 35 | [View](https://mozhenzhen.com/models/gpt-6-3-astra-3141) |
| **DeepSeek V4.1 Flash** | **66.5%** · `427/642 份` | 42 | 173 | [View](https://mozhenzhen.com/models/deepseek-v4-1-flash-2056) |
| **GPT-6.2 Astra** | **77.5%** · `344/444 份` | 73 | 27 | [View](https://mozhenzhen.com/models/gpt-6-2-astra-3106) |
| **Claude Opus 5.5** | **53.4%** · `207/388 份` | 125 | 56 | [View](https://mozhenzhen.com/models/claude-opus-5-5-2922) |
| **GPT-6.1 Sol** | **84.2%** · `304/361 份` | 39 | 18 | [View](https://mozhenzhen.com/models/gpt-6-1-sol-2969) |
| **GPT-6 Astra** | **87.9%** · `203/231 份` | 23 | 5 | [View](https://mozhenzhen.com/models/gpt-6-astra-2053) |
| **Claude Sonnet 5.5** | **65.7%** · `119/181 份` | 42 | 20 | [View](https://mozhenzhen.com/models/claude-sonnet-5-5-2945) |
| **Gemini 4 Neon** | **88.7%** · `141/159 份` | 10 | 8 | [View](https://mozhenzhen.com/models/gemini-4-neon-3109) |
| **Claude Fable 5.2** | **28.1%** · `41/146 份` | 29 | 76 | [View](https://mozhenzhen.com/models/claude-fable-5-2-3075) |
| **GPT-6 Sol** | **61.8%** · `84/136 份` | 30 | 22 | [View](https://mozhenzhen.com/models/gpt-6-sol-2924) |
| **Gemini 4 Hydrogen** | **83.3%** · `100/120 份` | 8 | 12 | [View](https://mozhenzhen.com/models/gemini-4-hydrogen-3098) |
| **GPT-6.1 Terra** | **53.4%** · `63/118 份` | 49 | 6 | [View](https://mozhenzhen.com/models/gpt-6-1-terra-3052) |
| **GPT-5.6 Sol** | **55.8%** · `63/113 份` | 35 | 15 | [View](https://mozhenzhen.com/models/gpt-5-6-sol-1684) |
| **Kimi K3.1 Pro** | **32.4%** · `35/108 份` | 16 | 57 | [View](https://mozhenzhen.com/models/kimi-k3-1-pro-3041) |
| **Claude Haiku 5.5** | **81.1%** · `77/95 份` | 15 | 3 | [View](https://mozhenzhen.com/models/claude-haiku-5-5-3009) |
| **GLM-5.3** | **76.4%** · `68/89 份` | 18 | 3 | [View](https://mozhenzhen.com/models/glm-5-3-1889) |
| **Gemini 4 Carbon** | **75.9%** · `63/83 份` | 10 | 10 | [View](https://mozhenzhen.com/models/gemini-4-carbon-3077) |
| **GLM-5.3-Flash** | **75.9%** · `63/83 份` | 6 | 14 | [View](https://mozhenzhen.com/models/glm-5-3-flash-2050) |
| **GPT-6 Luna** | **58.8%** · `40/68 份` | 21 | 7 | [View](https://mozhenzhen.com/models/gpt-6-luna-2923) |
| **MiniMax-M4** | **91.0%** · `61/67 份` | 5 | 1 | [View](https://mozhenzhen.com/models/minimax-m4-3138) |
| **DeepSeek V4 Pro** | **50.8%** · `30/59 份` | 28 | 1 | [View](https://mozhenzhen.com/models/deepseek-v4-pro-73) |
| **GPT-5.6 Terra** | **55.8%** · `29/52 份` | 20 | 3 | [View](https://mozhenzhen.com/models/gpt-5-6-terra-1685) |
| **GLM-5.4** | **33.3%** · `17/51 份` | 7 | 27 | [View](https://mozhenzhen.com/models/glm-5-4-3124) |
| **Claude Fable 5.1** | **44.0%** · `22/50 份` | 10 | 18 | [View](https://mozhenzhen.com/models/claude-fable-5-1-2047) |

> **Important Caution / 重要说明**：Public reports reflect endpoints that users actively chose to test (often because they already suspected an anomaly). Therefore, these numbers illustrate real-world risk across tested endpoints — they do not represent a random census of all relays, nor should price alone be used to infer authenticity.

---

## 5. Pre-Purchase Self-Check Checklist / 买前自查 4 步

1. **Check the provider's history first / 先查站方历史记录**：Search the relay domain on [mozhenzhen.com/providers](https://mozhenzhen.com/providers) to see whether it is actively operating, its actual-paid price (after recharge exchange rate & multiplier), and past public verification reports.
2. **Test the exact group/channel you plan to use / 按具体分组实测**：Many relays sell multiple groups (e.g., official enterprise channel vs. discounted reverse channel) under the same domain; a pass on one group does not guarantee another group.
3. **Top up small and verify before scaling / 小额充值先验真**：Run a verification check at [mozhenzhen.com/verify](https://mozhenzhen.com/verify) on a minimal deposit before committing larger balance, and watch for official model deprecation notices.
4. **Re-check periodically / 定期复测**：Relays can switch upstream routing after you recharge; schedule periodic re-checks or inspect recent public reports for your model.
