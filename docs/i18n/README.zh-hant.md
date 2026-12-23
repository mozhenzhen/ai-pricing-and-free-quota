<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/hero-zh-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="../../assets/hero-zh-light.png" />
    <img alt="模真真 — AI 程式設計方案比價、免費額度與雲端扶持公開資料庫" src="../../assets/hero-zh-light.png" width="100%" />
  </picture>
</div>

<h3 align="center">每日自動同步的 AI 程式設計方案比價、官方免費額度、創業雲扶持與模型驗真公開資料庫</h3>

<!-- mzz:lang-switcher:start -->
<p align="center">
  <a href="../../README.md">简体中文</a> ·
  <strong>繁體中文</strong> ·
  <a href="README.en.md">English</a> ·
  <a href="README.ja.md">日本語</a> ·
  <a href="README.ko.md">한국어</a> ·
  <a href="README.es.md">Español</a> ·
  <a href="README.fr.md">Français</a> ·
  <a href="README.de.md">Deutsch</a> ·
  <a href="README.pt.md">Português</a> ·
  <a href="README.ru.md">Русский</a> ·
  <a href="README.vi.md">Tiếng Việt</a> ·
  <a href="README.th.md">ไทย</a> ·
  <a href="README.id.md">Bahasa Indonesia</a>
</p>
<!-- mzz:lang-switcher:end -->

<p align="center">
  <a href="https://mozhenzhen.com/zh-hant"><img src="https://img.shields.io/static/v1?label=Website&message=mozhenzhen.com&style=flat-square&labelColor=1f2129&color=ffcc32" alt="模真真官網" /></a>
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota/actions/workflows/weekly-sync.yml"><img src="https://img.shields.io/github/actions/workflow/status/mozhenzhen/ai-pricing-and-free-quota/weekly-sync.yml?branch=main&label=Daily%20Sync&style=flat-square&labelColor=1f2129&color=0f7a49" alt="每日自動同步狀態" /></a>
  <a href="../../DATA_LICENSE.md"><img src="https://img.shields.io/static/v1?label=Data%20License&message=CC-BY-4.0&style=flat-square&labelColor=1f2129&color=0f7a49" alt="資料授權 CC-BY-4.0" /></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/static/v1?label=Code%20License&message=MIT&style=flat-square&labelColor=1f2129&color=4b4f57" alt="程式碼授權 MIT" /></a>
  <a href="https://mozhenzhen.com/zh-hant"><img src="https://img.shields.io/static/v1?label=Languages&message=13&style=flat-square&labelColor=1f2129&color=4b4f57" alt="支援 13 種語言" /></a>
</p>

<p align="center">
  <a href="https://mozhenzhen.com/zh-hant">官網 mozhenzhen.com</a> ·
  <a href="https://github.com/mozhenzhen">GitHub 主頁</a> ·
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota">比價公開資料庫</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-skill">Agent Skill &amp; MCP</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-cli">命令列驗真 CLI</a>
</p>

> **對使用者免費 · 自身不賣 AI 服務 · 排名不收錢 · 來源可核對。**
> AI 程式設計方案定價、官方免費活動、大廠創業雲額度與第三方中轉服務商情況每天都在變動，只看月費標價很容易忽略「讀取快取不打折」「跨區官價差」或模型身分不符等真實成本。本儲存庫由 [模真真（Mozhenzhen）](https://mozhenzhen.com/zh-hant) 維護，每日從公網公開介面自動同步去識別化 Markdown 資料表，方便開發者直接查閱，也方便 AI 助手穩定引用。

---

## 資料目錄總覽

[每日更新的資料表](https://github.com/mozhenzhen/ai-pricing-and-free-quota/tree/main/data)

| 資料檔案 | 資料快照 · 2026-12-23 | 同步頻率 | 官網互動頁 |
| --- | --- | --- | --- |
| **[AI 程式設計方案與 Token Plan 比較表](../../data/coding-plans.md)** | `143` 款在售個人方案（涵蓋 `46` 家廠商），按 95% Prompt 快取撰寫程式碼情境統一換算每月可用 Token 與等值官價倍數，明確標示「快取不省錢」與夜間折扣 | 每日同步（10:00 UTC+8） | [方案比價](https://mozhenzhen.com/zh-hant/plans) |
| **[官方免費 AI 額度與公益站清單](../../data/free-ai-quotas.md)** | `124` 項官方免費 AI 額度（含每日刷新、按月／學生、新人體驗金與限時活動，其中 `61` 項含免費 API）+ `27` 項會員加贈 + `103` 個活躍社群公益站 | 每日同步（10:00 UTC+8） | [每日領羊毛](https://mozhenzhen.com/zh-hant/wool) · [公益站列表](https://mozhenzhen.com/zh-hant/free-relays) |
| **[AI 與雲端算力創業扶持包（無股權）](../../data/startup-cloud-credits.md)** | `30` 項官網實際核實的無股權 AI／雲端算力創業額度（`22` 項全球／出海 + `8` 項國內；`23` 項支援自籌無融資團隊直接申請） | 每日同步（10:00 UTC+8） | [AI 創業扶持](https://mozhenzhen.com/zh-hant/startup) |
| **[全球官方訂閱各地區價格橫向比較](../../data/official-subscription-prices.md)** | `1,900+` 條官方訂閱地區價格（實際核實 `1,933` 條，涵蓋 `26` 款主流 AI 產品／`162` 個國家及地區，含官網、App Store 與 Google Play 管道） | 每日同步（10:00 UTC+8） | [官方訂閱比價](https://mozhenzhen.com/zh-hant/ai-accounts/official-prices) |
| **[中轉站模型驗真方法與公開統計](../../data/verification-methodology.md)** | 說明基於官方基準樣本的多輪獨立取樣口徑、歷史週期宏觀驗真資料與購買前 4 步自我檢查清單 | 定期更新 | [模型驗真](https://mozhenzhen.com/zh-hant/verify) |

---

## 互動比價頁一覽

<div align="center">
  <a href="https://mozhenzhen.com/zh-hant/plans">
    <img src="../../assets/preview-plans.png" alt="模真真 AI 程式設計方案比價互動頁預覽" width="100%" />
  </a>
  <p><em>模真真方案比價頁（mozhenzhen.com/plans）— 支援自訂每月用量與 0% / 50% / 95% / 99% 快取命中率即時換算</em></p>
</div>

---

## 選型核心看點

| 維度 | 為什麼值得先查再買 | 對應資料與互動工具 |
| --- | --- | --- |
| **快取換算差距** | Claude Code、Codex、Cursor、Cline 等程式設計助手在長上下文下快取命中率常達 90%–99%；讀取快取按全量計費與按折扣後計費的方案在同價位下實際可用量差距可達十餘倍 | [`data/coding-plans.md`](../../data/coding-plans.md) · [方案比價計算器](https://mozhenzhen.com/zh-hant/plans) |
| **免費額度去噪** | 每日同步自動剔除已過期活動，區分可呼叫 API 與僅網頁端，並列出全部活躍社群公益站（僅限個人非敏感測試） | [`data/free-ai-quotas.md`](../../data/free-ai-quotas.md) · [每日領羊毛](https://mozhenzhen.com/zh-hant/wool) |
| **創業算力預算** | 區分「支援自籌無融資直接申請」與「需推薦碼／孵化器」條件，方便獨立開發者與早期團隊結合首年現金開銷一起算帳 | [`data/startup-cloud-credits.md`](../../data/startup-cloud-credits.md) · [首年成本算帳器](https://mozhenzhen.com/zh-hant/startup/calculator) |
| **跨區官價與驗真** | 同款 AI 官方訂閱在不同國家及地區與商店管道間存在明顯價差；使用第三方中轉服務商前，建議結合歷史公開報告並小額實測驗真 | [`data/official-subscription-prices.md`](../../data/official-subscription-prices.md) · [`data/verification-methodology.md`](../../data/verification-methodology.md) |

---

## 資料同步與使用架構

```mermaid
flowchart LR
  Source["模真真公開介面 · mozhenzhen.com"]
  Sync["GitHub Actions 每日同步 · sync_public_data.py"]
  Tables["Markdown 資料快照 · data/*.md"]
  Direct["開發者直讀 / 本地重現"]
  MCP["免金鑰唯讀 MCP · 22 項工具"]
  Client["Agent Skill 與 CLI 工具"]

  Source --> Sync --> Tables --> Direct
  Source --> MCP --> Client
```

---
## 如何使用

### 1. 直接瀏覽或在本地重現同步

直接點擊上方目錄中的 `data/*.md` 查閱，或在本儲存庫根目錄執行同步腳本（僅依賴 Python 標準庫，只呼叫 `https://mozhenzhen.com` 公開介面，零金鑰）：

```bash
python3 scripts/sync_public_data.py
```

### 2. 接入免金鑰唯讀 MCP（即時查 22 項公開工具）

如果你的 AI 助手需要最新即時資料，可直接接入模真真遠端唯讀 Streamable HTTP MCP 服務（**免註冊、免登入、免 API Key**）：

```bash
claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
```

- 服務端點：`https://mozhenzhen.com/api/mzz/mcp`
- 涵蓋範圍：`15` 項核心評測與比價工具（中轉站驗真、模型比價、方案折算、官方訂閱地區價、免費額度、公益站與指南）+ `7` 項 AI 創業資源工具（雲扶持包、工具箱、成本估算與合規指引）。
- 線上試跑與用戶端設定指南：[https://mozhenzhen.com/zh-hant/ai-assistant](https://mozhenzhen.com/zh-hant/ai-assistant)

### 3. 安裝通用 Agent Skill（`SKILL.md`）

在 Claude Code、Cursor、Codex 或其他支援 Agent Skills 的用戶端中一鍵安裝：

```bash
npx skills add mozhenzhen/mozhenzhen-skill
```

完整 22 項工具參數與範例見 **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)**；另提供純文字站點索引 [`llms.txt`](https://mozhenzhen.com/llms.txt)、[`llms-full.txt`](https://mozhenzhen.com/llms-full.txt) 與詳情頁 `.md` 伴生路徑。

### 4. 使用命令列驗真工具（CLI）

如果你希望在終端機直接核查自己正在使用的中轉服務商與模型真假，請使用輕量零依賴命令列工具 **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)**。

---

<details>
<summary><strong>資料更新機制、計算口徑與引用規範（點擊展開）</strong></summary>

### 自動同步範圍與節奏

- GitHub Actions 工作流程（`.github/workflows/weekly-sync.yml`）每日 `02:00 UTC`（北京時間 `10:00`）自動執行 `python3 scripts/sync_public_data.py`，僅在資料產生真實變動時提交更新。
- 每日自動更新僅涵蓋 4 份即時資料表：`data/coding-plans.md`、`data/free-ai-quotas.md`、`data/startup-cloud-credits.md` 與 `data/official-subscription-prices.md`。
- `data/verification-methodology.md` 為定期維護的方法說明與歷史宏觀統計快照；即時中轉服務商與模型驗真記錄請造訪 [mozhenzhen.com/providers](https://mozhenzhen.com/zh-hant/providers) 或 [mozhenzhen.com/verify](https://mozhenzhen.com/zh-hant/verify)。

### 方案折算與核實口徑

- **資料來源優先級**：官方公布用量公式優先，其次為模真真實測資料；對未公布具體用量公式的訂閱級別，參考第三方開源社群實測資料，並在對應列清楚標註來源。
- **快取計算前提**：預設按 Agent 程式設計高頻場景（`95%` 快取命中、`4.5%` 新輸入、`0.5%` 輸出）統一換算，方便橫向對齊。可在 [mozhenzhen.com/plans](https://mozhenzhen.com/zh-hant/plans) 自由切換 `0% / 50% / 95% / 99%` 快取比例。
- **社群公益站提醒**：社群公益站由獨立維護者營運，可能存在日誌留存或共享額度波動，僅建議用於個人非敏感測試，切勿傳送正式環境流量、專有程式碼或客戶隱私資料。

### 中立原則與引用署名

- 本儲存庫與模真真平台堅持**對使用者免費、自身不賣 AI 服務、排名不收費、來源可核對**；任何合作不影響排序與驗真結論。
- 重複使用或二次整理 `data/` 下的資料表時，請依 [CC-BY-4.0（DATA_LICENSE.md）](../../DATA_LICENSE.md) 註明來源 [模真真（mozhenzhen.com）](https://mozhenzhen.com/zh-hant)，並保留對應列對 [codingplan.fyi](https://codingplan.fyi)（MIT）與 [realapipricing.com](https://realapipricing.com)（MIT）的原始署名。
- 發現價格變動、連結失效或遺漏項目，歡迎閱讀 [貢獻與糾錯指南](../../CONTRIBUTING.md) 並提交 [資料糾錯 Issue](https://github.com/mozhenzhen/ai-pricing-and-free-quota/issues/new/choose)。

</details>

---

## 模真真開源生態

- **[`mozhenzhen/mozhenzhen`](https://github.com/mozhenzhen)** — 模真真官方 GitHub 主頁與全平台能力總覽
- **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)** — 官方 Agent Skill 與 22 項免金鑰唯讀 MCP 工具指南
- **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)** — 輕量零依賴命令列模型驗真工具

---

## 授權與致謝

- 同步腳本與儲存庫程式碼範本採用 [MIT License](../../LICENSE)。
- `data/` 目錄下的結構化比較表採用 [CC-BY-4.0 授權（詳見 DATA_LICENSE.md）](../../DATA_LICENSE.md)，引用請註明來源 [模真真（mozhenzhen.com）](https://mozhenzhen.com/zh-hant)。未公布官方用量公式的訂閱級別所參考的第三方開源資料，均在對應列保留對 [codingplan.fyi](https://codingplan.fyi)（MIT）與 [realapipricing.com](https://realapipricing.com)（MIT）的原始署名。
