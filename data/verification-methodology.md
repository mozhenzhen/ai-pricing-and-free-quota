# 大模型 API 中转站验真方法与宏观公开统计

> **LLM API Relay Identity Verification: Methodology & Macro Statistics** — 由 [模真真（Mozhenzhen · mozhenzhen.com）](https://mozhenzhen.com) 定期整理  
> **快照更新日期 / Snapshot Updated**: `2026-12-23`  
> **在线免费验真入口 / Live Verification Tool**: <https://mozhenzhen.com/verify>  
> **公开验真报告库 / Public Reports Directory**: <https://mozhenzhen.com/providers>

---

## 1. 为什么要先验真？ / Why Verify Third-Party Relays?

在第三方 API 中转服务商购买大模型接口时，接口响应里返回的模型名字段（例如 `"model": "..."`）很容易被改写。实际使用中常见的风险包括：

- 高峰时段把高价旗舰模型路由到低价或旧版本模型；
- 使用与官方接口表现不一致的第三方量化或自部署版本冒充官方通道；
- 继续售卖官方已经下线或停服的历史型号。

When developers buy discounted API access from third-party LLM relays, the nominal `model` field in the response payload is trivial to spoof. Common risks include routing a flagship model name to a cheaper or older version during peak hours, serving third-party re-quantized deployments whose behavior diverges from the vendor's official endpoint, or selling models the official vendor has already deprecated.

---

## 2. 模真真的验真口径与方法 / How Mozhenzhen Verifies Model Identity

模真真面向文本大模型的验真采用**基于官方基准样本的多轮独立采样比对**：

1. **只认官方基准样本 / Official Reference Baselines Only**：所有基准样本仅采集自模型厂商自有官方 API 或官方授权云端入口，绝不以第三方中转站或非官方部署作为参照基准。
2. **多轮独立采样比对 / Multi-Round Independent Sampling**：用户在 [mozhenzhen.com/verify](https://mozhenzhen.com/verify)（或通过命令行工具 [`mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)）提交接口地址与密钥后，系统对目标通道执行多轮独立采样，并将行为特征与官方基准样本进行比对。
3. **清晰、不臆测的三类结论 / Clear, Non-Speculative Outcomes**：
   - **身份一致（`Identity Matched`）**：目标接口在多轮独立采样中的表现与所宣称的官方基准样本一致。
   - **身份不符（`Identity Mismatched`）**：目标接口的表现与所宣称的官方基准样本存在显著偏离。模真真仅给出「身份不符」结论，不臆测其底层可能替换成了哪一款具体型号，也不凭单次异常轻下造假定论。
   - **无法判断（`Inconclusive`）**：有效样本不足，或相邻官方版本行为过于接近、未达到确认标准时，统一落中性结论「无法判断」。

> **边界说明 / Scope Boundary**：为防止中转站针对测试内容做定向绕过，模真真不公开内部采样细节与判定门槛。验真结论仅反映当前检测周期内的模型身份比对结果，不代表长期可用性；模真真公网不发布中转服务商的时延或稳定性打分。

---

## 3. 历史周期宏观统计快照 / Historical Macro Statistics Snapshot

> **口径说明 / Note**：全周期累计公开验真报告总量已超过 **16.7 万+** 份（覆盖多阶段公开检测记录），实时数据请直接查看 [mozhenzhen.com/providers](https://mozhenzhen.com/providers)。下方表格固定记录 **2026-09-24 至 2026-12-22** 这一历史周期内的官方基准比对脱敏统计，便于同行复查方法一致性。

| 统计维度 / Metric | 数值 / Count | 占比 / Share |
| --- | --- | --- |
| 统计周期内公开官方基准比对报告（`2026-09-24` – `2026-12-22`） | **9,591** | 100% |
| — 身份一致 / Identity Matched | **6,159** | **64.2%**（`6,159/9,591`） |
| — 身份不符 / Identity Mismatched | **2,071** | **21.6%**（`2,071/9,591`） |
| — 无法判断与未达确认标准 / Inconclusive & Borderline | **1,361** | **14.2%**（`1,361/9,591`） |
| 周期内近 30 天（`2026-11-22` – `2026-12-22`）公开报告 | **5,963** | 100% |
| — 近 30 天身份一致 / Last 30 Days Matched | **4,069** | **68.2%**（`4,069/5,963`） |
| — 近 30 天身份不符 / Last 30 Days Mismatched | **1,030** | **17.3%**（`1,030/5,963`） |
| 统计周期内覆盖的第三方中转服务商 | **1,605** | — |
| 拥有 ≥ 5 份公开报告的中转服务商 | **461** | 100% |
| — 保持 **0** 次身份不符记录（≥ 5 份报告） | **100** | **21.7%**（`100/461`） |
| — 出现 ≥ 1 次身份不符记录（≥ 5 份报告） | **361** | **78.3%**（`361/461`） |
| — 身份不符比例 ≥ 50%（≥ 5 份报告） | **85** | **18.4%**（`85/461`） |

---

## 4. 热门模型周期通过率快照（`2026-11-22` – `2026-12-22`）

仅列出该 30 天快照周期内公开报告数不少于 40 份的热门模型（最新近 30 天滚动榜单请访问对应模型实时页）：

| 模型 / Model | 通过率（一致 / 总数） | 身份不符份数 | 无法判断份数 | 实时模型页 / Live Page |
| --- | --- | --- | --- | --- |
| **GPT-6.2 Sol** | **75.3%** · `541/718 份` | 94 | 83 | [查看](https://mozhenzhen.com/models/gpt-6-2-sol-3107) |
| **GPT-6.3 Astra** | **85.4%** · `595/697 份` | 67 | 35 | [查看](https://mozhenzhen.com/models/gpt-6-3-astra-3141) |
| **DeepSeek V4.1 Flash** | **66.5%** · `427/642 份` | 42 | 173 | [查看](https://mozhenzhen.com/models/deepseek-v4-1-flash-2056) |
| **GPT-6.2 Astra** | **77.5%** · `344/444 份` | 73 | 27 | [查看](https://mozhenzhen.com/models/gpt-6-2-astra-3106) |
| **Claude Opus 5.5** | **53.4%** · `207/388 份` | 125 | 56 | [查看](https://mozhenzhen.com/models/claude-opus-5-5-2922) |
| **GPT-6.1 Sol** | **84.2%** · `304/361 份` | 39 | 18 | [查看](https://mozhenzhen.com/models/gpt-6-1-sol-2969) |
| **GPT-6 Astra** | **87.9%** · `203/231 份` | 23 | 5 | [查看](https://mozhenzhen.com/models/gpt-6-astra-2053) |
| **Claude Sonnet 5.5** | **65.7%** · `119/181 份` | 42 | 20 | [查看](https://mozhenzhen.com/models/claude-sonnet-5-5-2945) |
| **Gemini 4 Neon** | **88.7%** · `141/159 份` | 10 | 8 | [查看](https://mozhenzhen.com/models/gemini-4-neon-3109) |
| **Claude Fable 5.2** | **28.1%** · `41/146 份` | 29 | 76 | [查看](https://mozhenzhen.com/models/claude-fable-5-2-3075) |
| **GPT-6 Sol** | **61.8%** · `84/136 份` | 30 | 22 | [查看](https://mozhenzhen.com/models/gpt-6-sol-2924) |
| **Gemini 4 Hydrogen** | **83.3%** · `100/120 份` | 8 | 12 | [查看](https://mozhenzhen.com/models/gemini-4-hydrogen-3098) |
| **GPT-6.1 Terra** | **53.4%** · `63/118 份` | 49 | 6 | [查看](https://mozhenzhen.com/models/gpt-6-1-terra-3052) |
| **GPT-5.6 Sol** | **55.8%** · `63/113 份` | 35 | 15 | [查看](https://mozhenzhen.com/models/gpt-5-6-sol-1684) |
| **Kimi K3.1 Pro** | **32.4%** · `35/108 份` | 16 | 57 | [查看](https://mozhenzhen.com/models/kimi-k3-1-pro-3041) |
| **Claude Haiku 5.5** | **81.1%** · `77/95 份` | 15 | 3 | [查看](https://mozhenzhen.com/models/claude-haiku-5-5-3009) |
| **GLM-5.3** | **76.4%** · `68/89 份` | 18 | 3 | [查看](https://mozhenzhen.com/models/glm-5-3-1889) |
| **Gemini 4 Carbon** | **75.9%** · `63/83 份` | 10 | 10 | [查看](https://mozhenzhen.com/models/gemini-4-carbon-3077) |
| **GLM-5.3-Flash** | **75.9%** · `63/83 份` | 6 | 14 | [查看](https://mozhenzhen.com/models/glm-5-3-flash-2050) |
| **GPT-6 Luna** | **58.8%** · `40/68 份` | 21 | 7 | [查看](https://mozhenzhen.com/models/gpt-6-luna-2923) |
| **MiniMax-M4** | **91.0%** · `61/67 份` | 5 | 1 | [查看](https://mozhenzhen.com/models/minimax-m4-3138) |
| **DeepSeek V4 Pro** | **50.8%** · `30/59 份` | 28 | 1 | [查看](https://mozhenzhen.com/models/deepseek-v4-pro-73) |
| **GPT-5.6 Terra** | **55.8%** · `29/52 份` | 20 | 3 | [查看](https://mozhenzhen.com/models/gpt-5-6-terra-1685) |
| **GLM-5.4** | **33.3%** · `17/51 份` | 7 | 27 | [查看](https://mozhenzhen.com/models/glm-5-4-3124) |
| **Claude Fable 5.1** | **44.0%** · `22/50 份` | 10 | 18 | [查看](https://mozhenzhen.com/models/claude-fable-5-1-2047) |

> **样本偏置提示 / Sampling Caveat**：公开报告来自用户主动送测的通道（其中不少是在用户已察觉异常后发起检测），因此数据反映的是送测通道的真实风险分布，不代表全市场所有中转服务商的随机普查，也不应单凭价格高低推断真假。

---

## 5. 买前自查 4 步 / Pre-Purchase Self-Check

1. **先查站方历史记录**：在 [mozhenzhen.com/providers](https://mozhenzhen.com/providers) 搜索目标中转服务商域名，核对在营状态、按充值汇率和倍率折算后的实付价，以及历史公开验真记录。
2. **按具体分组通道实测**：同一中转站常同时提供不同上游分组（例如官转分组与低价分组），某个分组通过不代表全站其他分组一致。
3. **小额充值先验真**：大额充值前先用最低起充金额在 [mozhenzhen.com/verify](https://mozhenzhen.com/verify) 或 [`mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli) 跑一轮验真，同时留意官方模型停服公告。
4. **周期性复测**：上游通道可能在充值后发生变化，建议定期复查或在 AI 助手里通过 MCP 工具 `check_provider_verification` 查看近期公开报告。
