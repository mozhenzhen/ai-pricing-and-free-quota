# 贡献与数据纠错指南 / Contributing Guide

感谢你参与维护模真真（Mozhenzhen）公开数据仓。本仓库坚持**来源可核对、口径中立、数据透明**，欢迎提交数据纠错、补充官方条目或改进同步脚本。

## 提交前须知

1. **4 份实时数据表由每日任务自动生成**：
   - `data/coding-plans.md`
   - `data/free-ai-quotas.md`
   - `data/startup-cloud-credits.md`
   - `data/official-subscription-prices.md`

   这 4 个文件每天 `02:00 UTC` 由 `.github/workflows/weekly-sync.yml` 运行 `scripts/sync_public_data.py` 从 `https://mozhenzhen.com` 公开接口自动刷新。若你发现其中某条价格、额度、截止日期或链接有误，**请直接提交 [数据纠错 Issue](https://github.com/mozhenzhen/ai-pricing-and-free-quota/issues/new/choose)**（而非直接手改这 4 份快照），我们会从上游数据源修正并在次日同步生效。

2. **可直接提 Pull Request 的改动**：
   - 改进 `scripts/sync_public_data.py` 的格式、容错或字段展示（保持仅使用 Python 标准库、零密钥原则）。
   - 修正文档错别字、补充 `README.md` 或 `docs/i18n/` 翻译质量。
   - 改进 `data/verification-methodology.md` 的清晰度与可读性。

## 核实与中立标准

- 所有价格、免费额度与创业扶持包条目必须附带**官网一手链接**（官方定价页、公告、文档或控制台页面），不收录无法核对来源的传言。
- 不接受带推广返佣参数的链接、站外联系方式、虚拟币或违规内容。
- 涉及中国香港、中国澳门、中国台湾的地区价格，请统一按「地区」口径标注。

## 本地验证同步脚本

```bash
python3 -B -m unittest
python3 scripts/sync_public_data.py
```

脚本仅调用 `https://mozhenzhen.com` 公开接口，无需任何 API Key 或本地配置。

---

## English Quick Note

- The four live tables under `data/` (`coding-plans.md`, `free-ai-quotas.md`, `startup-cloud-credits.md`, `official-subscription-prices.md`) are regenerated daily by `scripts/sync_public_data.py`. To report outdated prices, expired offers, or missing official programs, please open a **Data Correction Issue** with the official primary source URL.
- Pull requests are welcome for `scripts/sync_public_data.py` (stdlib-only, zero secrets) and documentation improvements.
