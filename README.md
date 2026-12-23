<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-zh-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="assets/hero-zh-light.png" />
    <img alt="模真真 — AI 编程套餐比价、免费额度与云扶持公开数据仓" src="assets/hero-zh-light.png" width="100%" />
  </picture>
</div>

<h3 align="center">每日自动同步的 AI 编程套餐比价、官方免费额度、创业云扶持与模型验真公开数据仓</h3>

<!-- mzz:lang-switcher:start -->
<p align="center">
  <strong>简体中文</strong> ·
  <a href="docs/i18n/README.zh-hant.md">繁體中文</a> ·
  <a href="docs/i18n/README.en.md">English</a> ·
  <a href="docs/i18n/README.ja.md">日本語</a> ·
  <a href="docs/i18n/README.ko.md">한국어</a> ·
  <a href="docs/i18n/README.es.md">Español</a> ·
  <a href="docs/i18n/README.fr.md">Français</a> ·
  <a href="docs/i18n/README.de.md">Deutsch</a> ·
  <a href="docs/i18n/README.pt.md">Português</a> ·
  <a href="docs/i18n/README.ru.md">Русский</a> ·
  <a href="docs/i18n/README.vi.md">Tiếng Việt</a> ·
  <a href="docs/i18n/README.th.md">ไทย</a> ·
  <a href="docs/i18n/README.id.md">Bahasa Indonesia</a>
</p>
<!-- mzz:lang-switcher:end -->

<p align="center">
  <a href="https://mozhenzhen.com"><img src="https://img.shields.io/static/v1?label=Website&message=mozhenzhen.com&style=flat-square&labelColor=1f2129&color=ffcc32" alt="模真真官网" /></a>
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota/actions/workflows/weekly-sync.yml"><img src="https://img.shields.io/github/actions/workflow/status/mozhenzhen/ai-pricing-and-free-quota/weekly-sync.yml?branch=main&label=Daily%20Sync&style=flat-square&labelColor=1f2129&color=0f7a49" alt="每日自动同步状态" /></a>
  <a href="DATA_LICENSE.md"><img src="https://img.shields.io/static/v1?label=Data%20License&message=CC-BY-4.0&style=flat-square&labelColor=1f2129&color=0f7a49" alt="数据许可 CC-BY-4.0" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/static/v1?label=Code%20License&message=MIT&style=flat-square&labelColor=1f2129&color=4b4f57" alt="代码许可 MIT" /></a>
  <a href="https://mozhenzhen.com"><img src="https://img.shields.io/static/v1?label=Languages&message=13&style=flat-square&labelColor=1f2129&color=4b4f57" alt="支持 13 种语言" /></a>
</p>

<p align="center">
  <a href="https://mozhenzhen.com">官网 mozhenzhen.com</a> ·
  <a href="https://github.com/mozhenzhen">GitHub 主页</a> ·
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota">比价公开数据仓</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-skill">Agent Skill &amp; MCP</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-cli">命令行验真 CLI</a>
</p>

> **对用户免费 · 自身不卖 AI 服务 · 排名不收钱 · 来源可核对。**
> AI 编程套餐定价、官方免费活动、大厂创业云额度与第三方中转服务商情况每天都在变动，只看月费标价很容易忽略「读缓存不打折」「跨区官价差」或模型身份不符等真实成本。本仓库由 [模真真（Mozhenzhen）](https://mozhenzhen.com) 维护，每日从公网公开接口自动同步脱敏 Markdown 数据表，方便开发者直接查阅，也方便 AI 助手稳定引用。

---

## 数据目录总览

[每日更新的数据表](https://github.com/mozhenzhen/ai-pricing-and-free-quota/tree/main/data)

| 数据文件 | 数据快照 · 2026-12-23 | 同步频率 | 官网交互页 |
| --- | --- | --- | --- |
| **[AI 编程套餐与 Token Plan 对比表](data/coding-plans.md)** | `143` 款在售个人套餐（覆盖 `46` 家厂商），按 95% Prompt 缓存写代码场景统一折算月可用 Token 与等值官价倍数，明标「缓存不省钱」与夜间折 | 每日同步（10:00 UTC+8） | [套餐比价](https://mozhenzhen.com/plans) |
| **[官方免费 AI 额度与公益站清单](data/free-ai-quotas.md)** | `124` 项官方免费 AI 额度（含每日刷新、按月/学生、新人体验金与限时活动，其中 `61` 项含免费 API）+ `27` 项会员加赠 + `103` 个活跃社区公益站 | 每日同步（10:00 UTC+8） | [每日领羊毛](https://mozhenzhen.com/wool) · [公益站列表](https://mozhenzhen.com/free-relays) |
| **[AI 与云算力创业扶持包（无股权）](data/startup-cloud-credits.md)** | `30` 项官网实核的无股权 AI/云算力创业额度（`22` 项全球/出海 + `8` 项国内；`23` 项支持自筹无融资团队直申） | 每日同步（10:00 UTC+8） | [AI 创业扶持](https://mozhenzhen.com/startup) |
| **[全球官方订阅各地区价格横比](data/official-subscription-prices.md)** | `1,900+` 条官方订阅地区价（实核 `1,933` 条，覆盖 `26` 款主流 AI 产品 / `162` 个国家及地区，含官网、App Store 与 Google Play 渠道） | 每日同步（10:00 UTC+8） | [官方订阅比价](https://mozhenzhen.com/ai-accounts/official-prices) |
| **[中转站模型验真方法与公开统计](data/verification-methodology.md)** | 说明基于官方基准样本的多轮独立采样口径、历史周期宏观验真数据与买前 4 步自查清单 | 定期更新 | [模型验真](https://mozhenzhen.com/verify) |

---

## 交互比价页一览

<div align="center">
  <a href="https://mozhenzhen.com/plans">
    <img src="assets/preview-plans.png" alt="模真真 AI 编程套餐比价交互页预览" width="100%" />
  </a>
  <p><em>模真真套餐比价页（mozhenzhen.com/plans）— 支持自定义每月用量与 0% / 50% / 95% / 99% 缓存命中率实时换算</em></p>
</div>

---

## 选型核心看点

| 维度 | 为什么值得先查再买 | 对应数据与交互工具 |
| --- | --- | --- |
| **缓存折算差距** | Claude Code、Codex、Cursor、Cline 等编程助手在长上下文下缓存命中率常达 90%–99%；读缓存按全量扣费与按折后计费的套餐在同价位下实际可用量差距可达十余倍 | [`data/coding-plans.md`](data/coding-plans.md) · [套餐比价计算器](https://mozhenzhen.com/plans) |
| **免费额度去噪** | 每日同步自动剔除已过期活动，区分可调 API 与仅网页端，并列出全部活跃社区公益站（仅限个人非敏感测试） | [`data/free-ai-quotas.md`](data/free-ai-quotas.md) · [每日领羊毛](https://mozhenzhen.com/wool) |
| **创业算力预算** | 区分「支持自筹无融资直申」与「需推荐码/孵化器」条件，方便独立开发者与早期团队结合首年现金开销一起算账 | [`data/startup-cloud-credits.md`](data/startup-cloud-credits.md) · [首年成本算账器](https://mozhenzhen.com/startup/calculator) |
| **跨区官价与验真** | 同款 AI 官方订阅在不同国家及地区与商店渠道间存在明显价差；使用第三方中转服务商前，建议结合历史公开报告并小额实测验真 | [`data/official-subscription-prices.md`](data/official-subscription-prices.md) · [`data/verification-methodology.md`](data/verification-methodology.md) |

---

## 数据同步与使用架构

```mermaid
flowchart LR
  Source["模真真公开接口 · mozhenzhen.com"]
  Sync["GitHub Actions 每日同步 · sync_public_data.py"]
  Tables["Markdown 数据快照 · data/*.md"]
  Direct["开发者直读 / 本地复现"]
  MCP["免密钥只读 MCP · 22 项工具"]
  Client["Agent Skill 与 CLI 工具"]

  Source --> Sync --> Tables --> Direct
  Source --> MCP --> Client
```

---

## 如何使用

### 1. 直接浏览或本地复现同步

直接点击上方目录中的 `data/*.md` 查阅，或在本仓库根目录运行同步脚本（仅依赖 Python 标准库，只调用 `https://mozhenzhen.com` 公开接口，零密钥）：

```bash
python3 scripts/sync_public_data.py
```

### 2. 接入免密钥只读 MCP（实时查 22 项公开工具）

如果你的 AI 助手需要最新实时数据，可直接接入模真真远程只读 Streamable HTTP MCP 服务（**免注册、免登录、免 API Key**）：

```bash
claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
```

- 服务端点：`https://mozhenzhen.com/api/mzz/mcp`
- 覆盖范围：`15` 项核心评测与比价工具（中转站验真、模型比价、套餐折算、官方订阅地区价、免费额度、公益站与指南）+ `7` 项 AI 创业资源工具（云扶持包、工具箱、成本估算与合规指引）。
- 在线试跑与客户端配置指南：[https://mozhenzhen.com/ai-assistant](https://mozhenzhen.com/ai-assistant)

### 3. 安装通用 Agent Skill（`SKILL.md`）

在 Claude Code、Cursor、Codex 或其他支持 Agent Skills 的客户端中一键安装：

```bash
npx skills add mozhenzhen/mozhenzhen-skill
```

完整 22 项工具参数与示例见 **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**；另提供纯文本站点索引 [`llms.txt`](https://mozhenzhen.com/llms.txt)、[`llms-full.txt`](https://mozhenzhen.com/llms-full.txt) 与详情页 `.md` 伴生路径。

### 4. 使用命令行验真工具（CLI）

如果你希望在终端直接核查自己正在使用的中转服务商与模型真假，请使用轻量零依赖命令行工具 **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)**。

---

<details>
<summary><strong>数据更新机制、计算口径与引用规范（点击展开）</strong></summary>

### 自动同步范围与节奏

- GitHub Actions 工作流（`.github/workflows/weekly-sync.yml`）每日 `02:00 UTC`（北京时间 `10:00`）自动运行 `python3 scripts/sync_public_data.py`，仅在数据产生真实变动时提交更新。
- 每日自动更新仅覆盖 4 份实时数据表：`data/coding-plans.md`、`data/free-ai-quotas.md`、`data/startup-cloud-credits.md` 与 `data/official-subscription-prices.md`。
- `data/verification-methodology.md` 为定期维护的方法说明与历史宏观统计快照；实时中转服务商与模型验真记录请访问 [mozhenzhen.com/providers](https://mozhenzhen.com/providers) 或 [mozhenzhen.com/verify](https://mozhenzhen.com/verify)。

### 套餐折算与核实口径

- **数据源优先级**：官方公布用量公式优先，其次为模真真实测数据；对未公布具体用量公式的订阅档位，参考第三方开源社区实测数据，并在对应行清晰标注来源。
- **缓存计算前提**：默认按 Agent 编程高频场景（`95%` 缓存命中、`4.5%` 新输入、`0.5%` 输出）统一换算，方便横向对齐。可在 [mozhenzhen.com/plans](https://mozhenzhen.com/plans) 自由切换 `0% / 50% / 95% / 99%` 缓存比例。
- **社区公益站提醒**：社区公益站由独立维护者运营，可能存在日志留存或共享额度波动，仅建议用于个人非敏感测试，切勿发送生产流量、专有代码或客户隐私数据。

### 中立原则与引用署名

- 本仓库与模真真平台坚持**对用户免费、自身不卖 AI 服务、排名不收钱、来源可核对**；任何合作不影响排序与验真结论。
- 复用或二次整理 `data/` 下的数据表时，请按 [CC-BY-4.0（DATA_LICENSE.md）](DATA_LICENSE.md) 注明来源 [模真真（mozhenzhen.com）](https://mozhenzhen.com)，并保留对应行对 [codingplan.fyi](https://codingplan.fyi)（MIT）与 [realapipricing.com](https://realapipricing.com)（MIT）的原始署名。
- 发现价格变动、链接失效或遗漏项目，欢迎阅读 [贡献与纠错指南](CONTRIBUTING.md) 并提交 [数据纠错 Issue](https://github.com/mozhenzhen/ai-pricing-and-free-quota/issues/new/choose)。

</details>

---

## 模真真开源生态

- **[`mozhenzhen/mozhenzhen`](https://github.com/mozhenzhen)** — 模真真官方 GitHub 主页与全平台能力总览
- **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)** — 官方 Agent Skill 与 22 项免密钥只读 MCP 工具指南
- **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)** — 轻量零依赖命令行模型验真工具

---

## 许可与致谢

- 同步脚本与仓库代码模板采用 [MIT License](LICENSE)。
- `data/` 目录下的结构化对比表采用 [CC-BY-4.0 许可（详见 DATA_LICENSE.md）](DATA_LICENSE.md)，引用请注明来源 [模真真（mozhenzhen.com）](https://mozhenzhen.com)。未公布官方用量公式的订阅档位所参考的第三方开源数据，均在对应行保留对 [codingplan.fyi](https://codingplan.fyi)（MIT）与 [realapipricing.com](https://realapipricing.com)（MIT）的原始署名。
