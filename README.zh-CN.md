# AI 编程套餐比价、免费额度、大厂云扶持包与模型验真公开数据表

**简体中文** | [English](./README.md)

面向开发者与 AI 用户的公开、脱敏、**每日自动同步** Markdown 数据表，汇总 **主流 AI 编程套餐 / Token Plan 95% 缓存实测换算**、**官方免费 AI 额度与全量公益站清单**、**30 项大厂免股权 AI/云算力创业扶持包**、**全球官方订阅各地区比价** 以及 **大模型 API 中转站公开验真统计** —— 由 **[模真真（mozhenzhen.com）](https://mozhenzhen.com)** 维护（*买 AI 前，先查模真真*）。

> **为什么维护这个仓库？**  
> AI 套餐、免费活动与大厂算力扶持几乎每天都在变动，只看月费标价很容易踩坑——比如有些套餐读缓存也按全量扣额度，写代码场景下实际用量比同类差十几倍；而第三方 API 中转站也频繁出现型号替换。本仓库直接从模真真公网公开数据**每日同步**精简 Markdown 表格，方便开发者收藏、对比，也方便 AI 助手直接读取和引用。

---

## 内容目录

| 数据文件 | 包含内容 | 更新方式 | 模真真实时页面 |
| --- | --- | --- | --- |
| **[AI 编程套餐与 Token Plan 对比表](./data/coding-plans.md)** | 覆盖 **45 家**主流云厂商、官方会员与编程工具的 **141 档**个人在售套餐，按 **95% 缓存写代码场景**统一折算月可用 Token 与官方按量等值倍数 | 每日自动同步 | [套餐比价交互页](https://mozhenzhen.com/plans) |
| **[官方免费 AI 额度与公益站清单](./data/free-ai-quotas.md)** | **122 项**在架官方免费 AI 额度（其中 **59 项**含免费 API）+ **25 项**付费会员加赠福利 + **全部 100 家**活跃社区公益站 | 每日自动同步 | [每日领羊毛](https://mozhenzhen.com/wool) |
| **[大厂免股权 AI 与云算力扶持包](./data/startup-cloud-credits.md)** | **30 项**官网正文实核的大厂创业云算力扶持（**22 项**出海/全球通用 + **8 项**国内大厂；**23 项**支持自筹团队无融资直申） | 每日自动同步 | [AI 创业扶持中心](https://mozhenzhen.com/startup) |
| **[主流 AI 官方订阅全球各地区比价](./data/official-subscription-prices.md)** | **1,933 条**官方地区报价、覆盖 **62 档**多地区月付订阅（Gemini、ChatGPT、Claude、Grok、Kimi 等官网与商店渠道） | 每日自动同步 | [官方订阅比价页](https://mozhenzhen.com/ai-accounts/official-prices) |
| **[中转站模型验真方法与宏观统计](./data/verification-methodology.md)** | 基于 **9,591 份**官方基准指纹验真报告（覆盖 **1,605 家**中转站；全周期累计公开 **154,771 份**报告覆盖 **7,847 家**站点）的脱敏统计与自查清单 | 定期更新 | [模型验真入口](https://mozhenzhen.com/verify) |

---

## 核心速览（数据更新时间：2026-12-22）

### 1. 选 AI 编程套餐，先看「缓存省不省钱」
日常用 Claude Code、Codex、Cursor、Cline 等编程助手时，上下文重复命中率通常在 **90%–99%**。套餐读缓存打不打折，直接决定你花同样钱能干多少活：
- **同一家云、同一价格，用量差 16 倍**：百度千帆 ¥39/月 Lite 档里，**Token 制**读缓存也按全量扣，95% 缓存下跑 DeepSeek V4.1 Flash 仅约 **0.42 亿 Token**（按官方按量价只值 ¥7.1）；同价 ¥39/月 的 **积分制** 按官方 API 价扣分，95% 缓存下能用 **6.84 亿 Token**（等值 ¥115，约月费 **2.9 倍**）。
- **国内直买高折算梯队**：智谱 GLM 官网（¥118–¥1,078/月，95% 缓存折算官方按量价 **6.1x–9.4x** 且含夜间折）、阿里·百炼 Token Plan、阶跃星辰 Step Plan、Kimi Code、MiniMax M Plan 中国版，以及轻量桌面端 Cherry Studio Cherry Plus（¥19.9/月）。
- **海外官方会员与 IDE**：Claude Pro（$20/月）、ChatGPT Plus（$20/月）、Google AI Pro（$19.99/月）在官方限流窗口内折算按量倍数较高；Cursor、GitHub Copilot 等更侧重编辑器集成体验。

完整 141 档明细见 [`data/coding-plans.md`](./data/coding-plans.md)，或直接打开 [mozhenzhen.com/plans](https://mozhenzhen.com/plans) 自定义你的每月用量与缓存占比（0% / 50% / 95% / 99%）。

### 2. 官方免费 AI 额度与全量 100 家社区公益站
截至 **2026-12-22**，模真真在架核实 **122 项官方免费 AI 额度**（其中 **59 项可直接调用免费 API**）、**25 项付费会员隐藏加赠福利** 与 **100 家活跃社区公益站**（全部列出不截断）：
- **每日刷新免费 API（37 项）**：Cloudflare Workers AI（每天 1 万算力点）、NVIDIA NIM、OpenRouter、Groq、智谱 GLM Flash 免费系列、硅基流动免费模型、魔搭社区每日魔粒、AMD Token Factory 等。
- **按月刷新与学生福利（27 项）** + **新人首领体验金（44 项）** + **当前有效限时活动（14 项）**。

完整分类清单与官网直达链接见 [`data/free-ai-quotas.md`](./data/free-ai-quotas.md)。

### 3. 30 项大厂免股权 AI 与云算力创业扶持包
[`data/startup-cloud-credits.md`](./data/startup-cloud-credits.md) 汇总 **30 项**官网正文实核的大厂创业云算力扶持包（其中 **23 项**支持自筹/无融资团队直接申请），涵盖 Google Cloud、AWS Activate、微软初创、Cloudflare、NVIDIA Inception、阿里云、腾讯云、华为云、火山方舟、百度智能云、智谱、Modal、Supabase、Datadog、PostHog、GitHub 等，并可搭配 [AI 创业首年成本算账器](https://mozhenzhen.com/startup/calculator) 测算首年现金支出。

### 4. 主流 AI 官方订阅全球各地区价差
[`data/official-subscription-prices.md`](./data/official-subscription-prices.md) 汇总 **1,933 条**官方地区报价，覆盖 **62 档**多地区月付方案：Google AI Pro/Ultra、ChatGPT Go/Plus/Pro、Claude Pro、Grok 等在官方跨区与网页/商店渠道间最高存在 **40%–49%** 价差。

### 5. 中转站模型验真公开数据速览
自 **2026-09-24** 启用严格官方基准指纹比对至 **2026-12-22**，模真真累计公开 **9,591 份**指纹验真报告，涉及 **1,605 家**中转服务商（全周期各版本累计已公开 **154,771 份**验真报告，覆盖 **7,847 家**站点）：
- 指纹验真全周期通过率：**64.2% · 6,159/9,591 份**（身份不符 2,071 份占 21.6%，无法判定/未达确认标准 1,361 份占 14.2%）。
- 近 30 天（`2026-11-22` 至 `2026-12-22`）通过率：**68.2% · 4,069/5,963 份**（身份不符 1,030 份占 17.3%）。
- 在拥有 5 份及以上公开指纹报告的 **461 家**中转站中，保持 0 次不符记录的仅 **100 家**（占比 21.7%）。

详细 25 款热门型号近 30 天通过率与买前自查方法见 [`data/verification-methodology.md`](./data/verification-methodology.md)。

---

## 让你的 AI 助手直接查模真真（Skill + 22 项只读 MCP · 免登录）

除了本仓库的每日快照，你还可以直接让聊天 AI 或编程助手实时查模真真公开数据（**免注册、免登录、绝不索要 API Key**）。一键接入与在线试跑入口：**[mozhenzhen.com/ai-assistant](https://mozhenzhen.com/ai-assistant)**。

1. **通用技能文件（`SKILL.md`）**
   - 官网直链：<https://mozhenzhen.com/SKILL.md>
   - 独立 Skill 仓库：**[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**
   - 编程助手一键安装（Claude Code / Cursor / Codex 等）：
     ```bash
     npx skills add mozhenzhen/mozhenzhen-skill
     ```
2. **公开只读 MCP 服务（Streamable HTTP · 22 项公开工具）**
   - 接入地址：`https://mozhenzhen.com/api/mzz/mcp`
   - Claude Code 一行接入：
     ```bash
     claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
     ```
   - **22 项公开只读能力分 4 大类**：
     - **中转站验真与 API 比价（6 项）**：`search_providers`、`get_provider_detail`、`check_provider_verification`、`compare_model_prices`、`check_price_fairness`、`get_relay_market_prices`
     - **套餐与全球官方订阅比价（4 项）**：`compare_subscription_plans`、`compare_official_subscription_prices`、`compare_gift_card_prices`、`search_account_market`
     - **免费额度、动态避雷与指南（5 项）**：`list_daily_wool`、`list_free_relays`、`get_daily_updates`、`search_account_guides`、`get_account_guide`
     - **AI 创业云扶持、工具箱与 OPC 政策（7 项）**：`search_startup_cloud_credits`、`search_startup_toolbox`、`estimate_startup_plan`、`search_opc_policies`、`search_opc_parks`、`get_compliance_guide`、`search_startup_cases`
   - 完整 22 项工具说明见 **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**。
3. **纯文本 Markdown 伴生页（`.md`）**
   - 站点导航：<https://mozhenzhen.com/llms.txt> 与 <https://mozhenzhen.com/llms-full.txt>
   - 支持直接读取 `.md` 路径获取干净数据（`/models/{slug}.md`、`/providers/{slug}.md`、`/plans/{slug}.md`、`/wool/{slug}.md`、`/guides/{slug}.md`、`/ai-accounts/official-prices/{product}/{plan}.md`）。

---

## 本地一键更新

```bash
python3 scripts/sync_public_data.py
```

脚本仅依赖 Python 标准库，只请求 `https://mozhenzhen.com` 的公网公开接口，不涉及任何密钥或私有数据。

## 许可与致谢

- 同步脚本与仓库模板采用 [MIT License](./LICENSE)。
- `data/` 目录下的结构化对比表采用 CC-BY-4.0 许可，引用请注明来源 [模真真（mozhenzhen.com）](https://mozhenzhen.com)。未公布官方用量公式的订阅档位所参考的第三方开源数据，均在对应行保留对 [codingplan.fyi](https://codingplan.fyi)（MIT）与 [realapipricing.com](https://realapipricing.com)（MIT）的原始署名。
