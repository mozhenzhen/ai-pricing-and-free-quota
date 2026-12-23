<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="../../assets/hero-intl-dark.png" />
    <source media="(prefers-color-scheme: light)" srcset="../../assets/hero-intl-light.png" />
    <img alt="模真真 — AIコーディングプランの比較、無料枠、クラウド支援の公開データリポジトリ" src="../../assets/hero-intl-light.png" width="100%" />
  </picture>
</div>

<h3 align="center">毎日自動同期される AIコーディングプラン比較・公式無料枠・起業向けクラウド支援・モデル検証の公開データリポジトリ</h3>

<!-- mzz:lang-switcher:start -->
<p align="center">
  <a href="../../README.md">简体中文</a> ·
  <a href="README.zh-hant.md">繁體中文</a> ·
  <a href="README.en.md">English</a> ·
  <strong>日本語</strong> ·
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
  <a href="https://mozhenzhen.com/ja"><img src="https://img.shields.io/static/v1?label=Website&message=mozhenzhen.com&style=flat-square&labelColor=1f2129&color=ffcc32" alt="模真真 公式サイト" /></a>
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota/actions/workflows/weekly-sync.yml"><img src="https://img.shields.io/github/actions/workflow/status/mozhenzhen/ai-pricing-and-free-quota/weekly-sync.yml?branch=main&label=Daily%20Sync&style=flat-square&labelColor=1f2129&color=0f7a49" alt="毎日の自動同期ステータス" /></a>
  <a href="../../DATA_LICENSE.md"><img src="https://img.shields.io/static/v1?label=Data%20License&message=CC-BY-4.0&style=flat-square&labelColor=1f2129&color=0f7a49" alt="データライセンス CC-BY-4.0" /></a>
  <a href="../../LICENSE"><img src="https://img.shields.io/static/v1?label=Code%20License&message=MIT&style=flat-square&labelColor=1f2129&color=4b4f57" alt="コードライセンス MIT" /></a>
  <a href="https://mozhenzhen.com/ja"><img src="https://img.shields.io/static/v1?label=Languages&message=13&style=flat-square&labelColor=1f2129&color=4b4f57" alt="13言語対応" /></a>
</p>

<p align="center">
  <a href="https://mozhenzhen.com/ja">公式サイト mozhenzhen.com</a> ·
  <a href="https://github.com/mozhenzhen">GitHub プロフィール</a> ·
  <a href="https://github.com/mozhenzhen/ai-pricing-and-free-quota">価格比較 公開データリポジトリ</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-skill">Agent Skill &amp; MCP</a> ·
  <a href="https://github.com/mozhenzhen/mozhenzhen-cli">コマンドライン検証 CLI</a>
</p>

> **ユーザーにとって無料 · 自ら AI サービスを販売しない · ランキングは有料掲載なし · 出典は照合可能。**
> AIコーディングプランの価格、公式の無料キャンペーン、大手の起業向けクラウドクレジット、第三者 APIプロバイダー（リレー）の状況は日々変化しており、月額の表示価格だけを見ていると「キャッシュ読み取りが割引されない」「地域ごとの公式価格差」あるいはモデル身元の不一致といった実際のコストを見落としがちです。本リポジトリは [模真真（Mozhenzhen）](https://mozhenzhen.com/ja) が維持しており、公開ネットワーク上の公開インターフェースから毎日自動でマスキング済み Markdown データ表を同期しているため、開発者が直接参照でき、AIアシスタントが安定的に引用することもできます。

---

## データディレクトリ概要

[毎日更新のデータ表](https://github.com/mozhenzhen/ai-pricing-and-free-quota/tree/main/data)

| データファイル | 集計時点 · 2026-12-23 | 同期頻度 | 公式サイトのインタラクティブページ |
| --- | --- | --- | --- |
| **[AIコーディングプラン・Token Plan 比較表](../../data/coding-plans.md)** | 販売中の個人向けプラン `143` 件（`46` 社のベンダーをカバー）。95% のプロンプトキャッシュでコーディングするシナリオに基づき月間利用可能 Token と公式価格の等価倍率を統一換算し、「キャッシュでは節約できない」ケースや夜間割引を明記 | 毎日同期（10:00 UTC+8） | [プラン比較](https://mozhenzhen.com/ja/plans) |
| **[公式無料 AI 枠・無料リレー一覧](../../data/free-ai-quotas.md)** | 公式無料 AI 枠 `124` 件（毎日更新・月次/学生向け・新規体験クレジット・期間限定キャンペーンを含み、うち `61` 件は無料 API 付き）+ 会員特典 `27` 件 + 稼働中のコミュニティ無料リレー `103` 件 | 毎日同期（10:00 UTC+8） | [毎日の無料特典](https://mozhenzhen.com/ja/wool) · [無料リレー一覧](https://mozhenzhen.com/ja/free-relays) |
| **[AI・クラウド算力の起業支援パッケージ（株式なし）](../../data/startup-cloud-credits.md)** | 公式サイトで実地確認済みの株式なし AI/クラウド算力起業クレジット `30` 件（グローバル/海外向け `22` 件 + 国内向け `8` 件、うち `23` 件は自己資金・資金調達なしのチームも直接申請可能） | 毎日同期（10:00 UTC+8） | [AI起業支援](https://mozhenzhen.com/ja/startup) |
| **[公式サブスクの地域別価格横断比較](../../data/official-subscription-prices.md)** | 公式サブスクの地域別価格 `1,900+` 件（実地確認済み `1,933` 件、主要 AI 製品 `26` 種 / `162` の国および地域をカバー。公式サイト、App Store、Google Play の各チャネルを含む） | 毎日同期（10:00 UTC+8） | [公式サブスク比較](https://mozhenzhen.com/ja/ai-accounts/official-prices) |
| **[APIプロバイダー（リレー）のモデル検証手法と公開統計](../../data/verification-methodology.md)** | 公式基準サンプルに基づく複数回の独立サンプリング手法、過去期間のマクロな検証データ、購入前 4 ステップのセルフチェックリストを解説 | 定期更新 | [モデル検証](https://mozhenzhen.com/ja/verify) |

---

## インタラクティブ比較ページ一覧

<div align="center">
  <a href="https://mozhenzhen.com/ja/plans">
    <img src="../../assets/preview-plans.png" alt="模真真 AIコーディングプラン比較インタラクティブページのプレビュー" width="100%" />
  </a>
  <p><em>模真真のプラン比較ページ（mozhenzhen.com/plans）— 月間利用量のカスタム設定と 0% / 50% / 95% / 99% のキャッシュヒット率によるリアルタイム換算に対応</em></p>
</div>

---

## 選定における主要な着眼点

| 軸 | 購入前に確認する価値がある理由 | 対応データとインタラクティブツール |
| --- | --- | --- |
| **キャッシュ換算の差** | Claude Code、Codex、Cursor、Cline などのコーディングアシスタントは長いコンテキストでキャッシュヒット率がしばしば 90%–99% に達します。キャッシュ読み取りを全量課金するプランと割引後課金のプランでは、同価格帯でも実際に使える量の差が十数倍になることがあります | [`data/coding-plans.md`](../../data/coding-plans.md) · [プラン比較計算ツール](https://mozhenzhen.com/ja/plans) |
| **無料枠のノイズ除去** | 毎日同期で期限切れキャンペーンを自動排除し、API 呼び出し可能なものと Web のみのものを区別したうえで、稼働中のコミュニティ無料リレーをすべて掲載（個人の非機密テストに限定） | [`data/free-ai-quotas.md`](../../data/free-ai-quotas.md) · [毎日の無料特典](https://mozhenzhen.com/ja/wool) |
| **起業向け算力予算** | 「自己資金・資金調達なしで直接申請可能」と「紹介コード/インキュベーター経由が条件」を区別し、独立開発者やアーリー期のチームが初年度の現金支出と合わせて試算しやすくします | [`data/startup-cloud-credits.md`](../../data/startup-cloud-credits.md) · [初年度コスト試算ツール](https://mozhenzhen.com/ja/startup/calculator) |
| **地域別公式価格と検証** | 同じ AI の公式サブスクでも国および地域やストアチャネルによって明確な価格差があります。第三者 APIプロバイダーを利用する前に、過去の公開レポートを参照しつつ少額の実測でモデル検証を行うことを推奨します | [`data/official-subscription-prices.md`](../../data/official-subscription-prices.md) · [`data/verification-methodology.md`](../../data/verification-methodology.md) |

---

## データ同期と利用アーキテクチャ

```mermaid
flowchart LR
  Source["模真真 公開API · mozhenzhen.com"]
  Sync["GitHub Actions で毎日同期 · sync_public_data.py"]
  Tables["Markdown データスナップショット · data/*.md"]
  Direct["開発者が直接閲覧 / ローカルで再現"]
  MCP["キー不要の読み取り専用MCP · 22ツール"]
  Client["Agent Skill と CLI ツール"]

  Source --> Sync --> Tables --> Direct
  Source --> MCP --> Client
```

---
## 使い方

### 1. 直接閲覧またはローカルでの同期再現

上部の目次にある `data/*.md` を直接クリックして確認するか、本リポジトリのルートで同期スクリプトを実行してください（Python 標準ライブラリのみに依存し、`https://mozhenzhen.com` の公開インターフェースのみを呼び出すため、キーは不要です）：

```bash
python3 scripts/sync_public_data.py
```

### 2. キー不要の読み取り専用 MCP に接続（22 項目の公開ツールをリアルタイム照会）

お使いの AIアシスタントに最新のリアルタイムデータが必要な場合は、模真真のリモート読み取り専用 Streamable HTTP MCP サービスに直接接続できます（**登録不要・ログイン不要・API Key 不要**）：

```bash
claude mcp add --transport http mozhenzhen https://mozhenzhen.com/api/mzz/mcp
```

- サービスエンドポイント：`https://mozhenzhen.com/api/mzz/mcp`
- 対応範囲：`15` 項目のコア評価・比較ツール（APIプロバイダー（リレー）の検証、モデル比較、プラン換算、公式サブスクの地域別価格、無料枠、無料リレーとガイド）＋ `7` 項目の AI起業リソースツール（クラウド支援パッケージ、ツールボックス、コスト見積もり、コンプライアンスガイド）。
- オンライン試用とクライアント設定ガイド：[https://mozhenzhen.com/ja/ai-assistant](https://mozhenzhen.com/ja/ai-assistant)

### 3. 汎用 Agent Skill をインストール（`SKILL.md`）

Claude Code、Cursor、Codex など Agent Skills に対応するクライアントでワンクリックインストール：

```bash
npx skills add mozhenzhen/mozhenzhen-skill
```

22 項目のツールパラメータとサンプルの完全版は **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)** をご覧ください。ほかにプレーンテキストのサイトインデックス [`llms.txt`](https://mozhenzhen.com/llms.txt)、[`llms-full.txt`](https://mozhenzhen.com/llms-full.txt) と、詳細ページの `.md` 併設パスも提供しています。

### 4. コマンドライン検証ツール（CLI）を使う

ターミナルでご自身が利用中の APIプロバイダーとモデルの真偽を直接確認したい場合は、軽量で依存関係のないコマンドラインツール **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)** をご利用ください。

---

<details>
<summary><strong>データ更新の仕組み、計算基準、引用ルール（クリックで展開）</strong></summary>

### 自動同期の範囲とタイミング

- GitHub Actions ワークフロー（`.github/workflows/weekly-sync.yml`）は毎日 `02:00 UTC`（北京時間 `10:00`）に `python3 scripts/sync_public_data.py` を自動実行し、データに実際の変更が生じた場合のみ更新をコミットします。
- 毎日の自動更新は 4 つのリアルタイムデータ表（`data/coding-plans.md`、`data/free-ai-quotas.md`、`data/startup-cloud-credits.md`、`data/official-subscription-prices.md`）のみを対象とします。
- `data/verification-methodology.md` は定期的にメンテナンスされる方法説明と過去のマクロ統計スナップショットです。リアルタイムの APIプロバイダーとモデル検証記録については、[mozhenzhen.com/providers](https://mozhenzhen.com/ja/providers) または [mozhenzhen.com/verify](https://mozhenzhen.com/ja/verify) をご覧ください。

### プラン換算と検証の基準

- **データソースの優先順位**：公式に公表された使用量の計算式を最優先とし、次に模真真の実測データを用います。具体的な使用量の計算式が公表されていないサブスクリプション枠については、サードパーティのオープンソースコミュニティによる実測データを参考にし、該当行にソースを明記します。
- **キャッシュ計算の前提**：デフォルトでは Agent プログラミングの高頻度シナリオ（`95%` キャッシュヒット、`4.5%` 新規入力、`0.5%` 出力）に基づいて統一的に換算し、横並び比較を容易にしています。[mozhenzhen.com/plans](https://mozhenzhen.com/ja/plans) で `0% / 50% / 95% / 99%` のキャッシュ比率を自由に切り替えられます。
- **コミュニティ無料リレーに関する注意**：コミュニティの無料リレーは独立した運営者によって提供されており、ログの保存や共有枠の変動が生じる可能性があります。個人の非機密なテストにのみ使用することを推奨し、本番トラフィック、専有コード、顧客のプライバシーデータを送信しないでください。

### 中立原則と引用時のクレジット

- 本リポジトリと模真真プラットフォームは**ユーザーにとって無料、自らは AI サービスを販売しない、ランキングは有料化しない、ソースは検証可能**という方針を堅持しています。いかなる提携も並び順や検証結果に影響しません。
- `data/` 配下のデータ表を再利用または二次整理する場合は、[CC-BY-4.0（DATA_LICENSE.md）](../../DATA_LICENSE.md) に従って出典 [模真真（mozhenzhen.com）](https://mozhenzhen.com/ja) を明記し、該当行における [codingplan.fyi](https://codingplan.fyi)（MIT）と [realapipricing.com](https://realapipricing.com)（MIT）への元のクレジットを保持してください。
- 価格の変動、リンク切れ、項目の漏れを見つけた場合は、[貢献と訂正ガイド](../../CONTRIBUTING.md) をご覧のうえ、[データ訂正 Issue](https://github.com/mozhenzhen/ai-pricing-and-free-quota/issues/new/choose) を送信してください。

</details>

---

## 模真真オープンソースエコシステム

- **[`mozhenzhen/mozhenzhen`](https://github.com/mozhenzhen)** — 模真真公式 GitHub ホームページと全プラットフォームの機能概要
- **[`mozhenzhen/mozhenzhen-skill`](https://github.com/mozhenzhen/mozhenzhen-skill)** — 公式 Agent Skill と 22 項目のキー不要読み取り専用 MCP ツールガイド
- **[`mozhenzhen/mozhenzhen-cli`](https://github.com/mozhenzhen/mozhenzhen-cli)** — 軽量で依存関係のないコマンドラインモデル検証ツール

---

## ライセンスと謝辞

- 同期スクリプトとリポジトリのコードテンプレートは [MIT License](../../LICENSE) を採用しています。
- `data/` ディレクトリ配下の構造化比較表は [CC-BY-4.0 ライセンス（詳細は DATA_LICENSE.md）](../../DATA_LICENSE.md) を採用しています。引用の際は出典 [模真真（mozhenzhen.com）](https://mozhenzhen.com/ja) を明記してください。公式の使用量計算式が公表されていないサブスクリプション枠で参照したサードパーティのオープンソースデータについては、該当行に [codingplan.fyi](https://codingplan.fyi)（MIT）と [realapipricing.com](https://realapipricing.com)（MIT）への元のクレジットを保持しています。
