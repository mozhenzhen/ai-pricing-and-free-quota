#!/usr/bin/env python3
"""
Sync public, anonymized benchmark, free-quota, startup cloud credit & official subscription
Markdown tables from https://mozhenzhen.com.

Security & Scope:
- Reads ONLY publicly accessible, unauthenticated endpoints on https://mozhenzhen.com.
- Uses zero API keys, zero private credentials, and zero internal endpoints.
- Preserves data timestamps, currency units, source attributions, and canonical backlinks.
"""

from __future__ import annotations

import datetime as dt
import gzip
import json
import pathlib
import urllib.request
from collections import defaultdict
from typing import Any

BASE_URL = "https://mozhenzhen.com"
UA = "Mozilla/5.0 (compatible; MozhenzhenOpenDataSync/1.0; +https://mozhenzhen.com)"
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
CST = dt.timezone(dt.timedelta(hours=8))


def fetch_json(path: str) -> Any:
    req = urllib.request.Request(
        f"{BASE_URL}{path}",
        headers={"User-Agent": UA, "Accept-Encoding": "gzip"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read()
        if raw[:2] == b"\x1f\x8b" or "gzip" in (resp.headers.get("Content-Encoding") or "").lower():
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8"))


def esc(text: Any) -> str:
    return str(text or "").replace("|", "\\|").replace("\n", " ").strip()


def fmt_cny(val: float | None) -> str:
    if val is None:
        return "—"
    if val >= 1000:
        return f"¥{val:,.0f}"
    if val >= 100:
        return f"¥{val:.0f}"
    return f"¥{val:.1f}".rstrip("0").rstrip(".")


def fmt_orig_price(currency: str, amount: Any) -> str:
    if amount is None:
        return "—"
    c = str(currency or "").upper()
    v = float(amount)
    num = f"{v:,.0f}" if v == int(v) else f"{v:,.2f}".rstrip("0").rstrip(".")
    if c == "USD":
        return f"${num}"
    if c in ("CNY", "RMB"):
        return f"¥{num}"
    return f"{c} {num}"


def src_label(model: dict[str, Any]) -> str:
    src = model.get("src")
    if src == "official":
        return "官方规则 / Official"
    if src == "measured":
        return "模真真实测 / Measured"
    site = model.get("site") or "community"
    conf = model.get("conf") or ""
    return f"开源社区 ({site}{f'·{conf}' if conf else ''})"


def is_expired(iso_str: str | None, now: dt.datetime) -> bool:
    if not iso_str:
        return False
    try:
        parsed = dt.datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=CST)
        return parsed <= now
    except ValueError:
        return False


def build_coding_plans_md(plans_data: dict[str, Any], now_str: str) -> str:
    observed = str(plans_data.get("observed_at") or now_str)[:16].replace("T", " ")
    usd_cny = float(plans_data.get("usd_cny") or 0.0)
    raw_plans = plans_data.get("plans") or []

    rows_cn = []
    rows_global = []

    for p in raw_plans:
        if p.get("paused") or p.get("team") or not p.get("has_data"):
            continue
        price_cny = p.get("price_cny")
        if not price_cny or float(price_cny) <= 0:
            continue
        ms = [m for m in (p.get("models") or []) if m.get("yis") and len(m["yis"]) >= 3 and m["yis"][2]]
        if not ms:
            continue
        top = sorted(ms, key=lambda x: ((x.get("aa") or 0), (x["yis"][2] or 0)), reverse=True)[0]
        yi95 = float(top["yis"][2])
        apis = top.get("apis") or []
        api_m95 = apis[2] if len(apis) >= 3 and apis[2] else top.get("api_per_m")
        eq_cny = (yi95 * 100.0 * float(api_m95)) if api_m95 else None
        mult = (eq_cny / float(price_cny)) if eq_cny else None

        notes = []
        if p.get("nocache") or top.get("nocache"):
            notes.append("缓存不省钱 / Full-rate cache")
        if p.get("night") or top.get("night"):
            notes.append("夜间折 / Night discount")
        if p.get("promo"):
            notes.append("限时价 / Promo")

        entry = {
            "provider": p.get("provider") or "",
            "tier": p.get("tier") or "",
            "slug": p.get("slug") or "",
            "price_cny": float(price_cny),
            "orig": fmt_orig_price(p.get("currency", ""), p.get("price")),
            "top_model": top.get("name") or "",
            "yi95": yi95,
            "eq_cny": eq_cny,
            "mult": mult,
            "src": src_label(top),
            "notes": "；".join(notes) or "—",
        }
        if p.get("domestic"):
            rows_cn.append(entry)
        else:
            rows_global.append(entry)

    rows_cn.sort(key=lambda x: (x["provider"], x["price_cny"]))
    rows_global.sort(key=lambda x: (x["provider"], x["price_cny"]))

    def render_table(rows: list[dict[str, Any]]) -> list[str]:
        out = [
            "| 渠道与档位 / Provider & Tier | 月费 / Monthly | 主力模型 / Top Model | 95%缓存月可用 / Monthly Quota | 等值官价 / API Value | 折算倍数 / Multiple | 数据来源 / Source | 关键提示 / Notes | 实时页 / Live |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
        for r in rows:
            fee = r["orig"] if r["orig"].startswith("¥") else f"{fmt_cny(r['price_cny'])} ({r['orig']})"
            yi_str = f"{r['yi95']:.2f}亿 ({r['yi95'] * 100:.0f}M)"
            eq_str = fmt_cny(r["eq_cny"]) if r["eq_cny"] is not None else "—"
            mult_str = f"**{r['mult']:.1f}x**" if r["mult"] is not None else "—"
            live_url = f"{BASE_URL}/plans/{r['slug']}"
            md_url = f"{BASE_URL}/plans/{r['slug']}.md"
            out.append(
                f"| **{esc(r['provider'])}** · {esc(r['tier'])} | {esc(fee)} | {esc(r['top_model'])} | {yi_str} | {eq_str} | {mult_str} | {esc(r['src'])} | {esc(r['notes'])} | [详情]({live_url}) · [.md]({md_url}) |"
            )
        return out

    lines = [
        "# 主流 AI 编程套餐与 Token Plan 横向对比表（95% 缓存场景）",
        "",
        f"> **AI Coding Plans & Token Plans Benchmark (95% Cache Scenario)** — 同步自 [模真真（Mozhenzhen）]({BASE_URL}/plans)  ",
        f"> **更新时间 / Updated**: `{observed} (UTC+8)` · **参考汇率 / FX**: `1 USD = {usd_cny:.4f} CNY`  ",
        f"> **交互比价页 / Live Calculator**: <{BASE_URL}/plans>  ",
        "> **计算前提 / Scenario**: 按典型 Agent 编程场景测算（**95% Prompt 缓存命中**、4.5% 新输入、0.5% 输出）。标注 `缓存不省钱` 的套餐读缓存仍按全量扣减额度，在长上下文编程任务中实际可用量会大幅缩水。",
        "> ",
        "> **来源与署名 / Attribution**: 官方公布用量公式优先，其次为模真真实测数据；对未公布官方用量公式的档位，参考 [codingplan.fyi](https://codingplan.fyi)（MIT）与 [realapipricing.com](https://realapipricing.com)（MIT）公开实测并逐行署名。",
        "",
        f"## 1. 国内可直接购买个人套餐 / China Direct-Buy Personal Plans（{len(rows_cn)} 档）",
        "",
        *render_table(rows_cn),
        "",
        f"## 2. 海外个人会员与编程套餐 / Global Personal Subscriptions & IDE Plans（{len(rows_global)} 档）",
        "",
        *render_table(rows_global),
        "",
        "---",
        "",
        "### 如何查询最新实时数据 / Query Live Data",
        "",
        f"- 交互式比价计算器（支持切换 0% / 50% / 95% / 99% 缓存、夜间折与多模型筛选）：<{BASE_URL}/plans>",
        f"- 全部在售套餐总表：<{BASE_URL}/plans/all>",
        f"- AI 助手免密钥实时查询（Skill + 22 项只读 MCP 工具）：<{BASE_URL}/ai-assistant>",
        f"- 通用 Agent Skill：`{BASE_URL}/SKILL.md` · GitHub：<https://github.com/mozhenzhen/mozhenzhen-skill>",
        "- 命令行验真工具（CLI）：<https://github.com/mozhenzhen/mozhenzhen-cli>",
    ]
    return "\n".join(lines) + "\n"


def build_free_quotas_md(wool: dict[str, Any], relays: dict[str, Any], now: dt.datetime) -> str:
    verified = str(wool.get("verified_at") or now.strftime("%Y-%m-%d %H:%M"))[:16].replace("T", " ")
    offers = [o for o in (wool.get("offers") or []) if not is_expired(o.get("ends_at"), now)]
    paid_offers = [o for o in (wool.get("paid_offers") or []) if not is_expired(o.get("ends_at"), now)]
    community = [r for r in (relays.get("community") or []) if not r.get("closed_at")]

    by_cycle: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for o in offers:
        by_cycle[o.get("cycle") or "other"].append(o)

    def fmt_amount(o: dict[str, Any]) -> str:
        if o.get("value_yuan") is not None:
            v = float(o["value_yuan"])
            return f"≈¥{v:.2f}".rstrip("0").rstrip(".")
        amt = f"{o.get('amount') or ''}{o.get('unit') or ''}".strip()
        return amt or "免费额度 / Free tier"

    def render_offer_table(items: list[dict[str, Any]], include_end: bool = False) -> list[str]:
        cols = "| 厂商 / Vendor | 免费额度 / Free Quota | 形态 / API | 说明与条件 / Models & Terms | 官方入口 / Official | 领取指引 / Guide |"
        sep = "| --- | --- | --- | --- | --- | --- |"
        if include_end:
            cols = "| 厂商 / Vendor | 免费额度 / Free Quota | 形态 / API | 截止 / Ends | 说明与条件 / Models & Terms | 官方入口 / Official | 领取指引 / Guide |"
            sep = "| --- | --- | --- | --- | --- | --- | --- |"
        out = [cols, sep]
        for o in items:
            api_flag = "支持 API" if o.get("api") else "网页/客户端"
            models = ", ".join(m.get("name", "") for m in (o.get("models") or [])[:4] if m.get("name"))
            gives = esc(o.get("gives") or "")
            if models:
                gives = f"{gives}（模型：{esc(models)}）"
            claim = o.get("claim_url") or o.get("doc_url") or ""
            claim_md = f"[官网]({claim})" if claim else "—"
            guide_url = f"{BASE_URL}/wool/{o['slug']}"
            md_url = f"{BASE_URL}/wool/{o['slug']}.md"
            guide_md = f"[指引]({guide_url}) · [.md]({md_url})"
            if include_end:
                end_str = str(o.get("ends_at") or "待定")[:10]
                out.append(f"| **{esc(o.get('vendor'))}** | {esc(fmt_amount(o))} | {api_flag} | {end_str} | {gives} | {claim_md} | {guide_md} |")
            else:
                out.append(f"| **{esc(o.get('vendor'))}** | {esc(fmt_amount(o))} | {api_flag} | {gives} | {claim_md} | {guide_md} |")
        return out

    api_count = sum(1 for o in offers if o.get("api"))
    lines = [
        "# 官方免费 AI 额度与社区公益站实核清单",
        "",
        f"> **Verified Official Free AI Quotas & Community Free Relays** — 同步自 [模真真（Mozhenzhen）]({BASE_URL}/wool)  ",
        f"> **更新时间 / Updated**: `{verified} (UTC+8)`  ",
        f"> **在架有效官方免费额度 / Active Official Offers**: `{len(offers)}` 项（其中 `{api_count}` 项支持免费 API）+ `{len(paid_offers)}` 项付费会员加赠福利  ",
        f"> **活跃社区公益站 / Active Community Relays**: `{len(community)}` 家（下方全量列出）  ",
        f"> **实时图文指引页 / Live Tracker**: <{BASE_URL}/wool> · <{BASE_URL}/free-relays>",
        "",
        "> **核实说明 / Verification Policy**: 每项官方条目均直链厂商一手公告或控制台页面；已过期活动会在每日同步中自动剔除。",
        "",
        f"## 1. 每日刷新免费额度 / Daily Refreshing Free Quotas（{len(by_cycle['day'])} 项）",
        "",
        *render_offer_table(by_cycle["day"]),
        "",
        f"## 2. 每月刷新与学生认证额度 / Monthly & Student Grants（{len(by_cycle['month'])} 项）",
        "",
        *render_offer_table(by_cycle["month"]),
        "",
        f"## 3. 新用户与一次性体验额度 / New-User & One-Time Trial Credits（{len(by_cycle['new'])} 项）",
        "",
        *render_offer_table(by_cycle["new"]),
        "",
        f"## 4. 当前有效限时官方活动 / Active Limited-Time Campaigns（{len(by_cycle['limited'])} 项）",
        "",
        *render_offer_table(by_cycle["limited"], include_end=True),
        "",
        f"## 5. 付费会员隐藏加赠福利 / Paid-Member Extra Perks（{len(paid_offers)} 项）",
        "",
        "| 厂商 / Vendor | 额外福利 / Extra Perk | 领取条件 / Eligibility | 详情 / Details |",
        "| --- | --- | --- | --- |",
    ]
    for o in paid_offers:
        lines.append(
            f"| **{esc(o.get('vendor'))}** | {esc(fmt_amount(o))} | {esc(o.get('payment_terms') or '—')} | {esc(o.get('gives') or '')} |"
        )

    lines.extend([
        "",
        f"## 6. 社区公益站全量清单（仅限个人测试 · 共 {len(community)} 家）/ Community Free Relays",
        "",
        "> **隐私提醒 / Privacy Notice**: 社区公益站由独立维护者运营，部分站点可能记录请求或使用共享额度。**请勿向公益站发送专有代码、客户隐私数据或生产业务流量。** 每日核查实时状态见 "
        f"<{BASE_URL}/free-relays>。",
        "",
        "| 站点 / Site | 类型 / Type | 门槛 / Access | 说明 / Summary | 实时页 / Live |",
        "| --- | --- | --- | --- | --- |",
    ])
    for r in community:
        access = " / ".join(r.get("access") or []) or "—"
        lines.append(
            f"| **{esc(r.get('name'))}** | {esc(r.get('use_kind') or 'text')} | {esc(access)} | {esc(r.get('summary') or '')} | [查看]({BASE_URL}/free-relays/{r['id']}) |"
        )

    lines.extend([
        "",
        "---",
        "",
        "### 如何查询最新实时数据 / Query Live Data",
        "",
        f"- 官方免费额度实时追踪页：<{BASE_URL}/wool>",
        f"- 社区公益站实时状态页：<{BASE_URL}/free-relays>",
        f"- AI 助手免密钥实时查询（Skill + 22 项只读 MCP 工具）：<{BASE_URL}/ai-assistant>",
        f"- 通用 Agent Skill：`{BASE_URL}/SKILL.md` · GitHub：<https://github.com/mozhenzhen/mozhenzhen-skill>",
        "- 命令行验真工具（CLI）：<https://github.com/mozhenzhen/mozhenzhen-cli>",
    ])

    return "\n".join(lines) + "\n"


def build_startup_cloud_credits_md(credits_data: dict[str, Any], now_str: str) -> str:
    items = [x for x in (credits_data.get("items") or []) if x.get("status", "active") == "active"]
    global_items = [x for x in items if x.get("region_scope") != "cn_domestic"]
    china_items = [x for x in items if x.get("region_scope") == "cn_domestic"]
    self_funded_count = sum(1 for x in items if x.get("self_funded_eligible"))

    def render_credit_table(rows: list[dict[str, Any]]) -> list[str]:
        out = [
            "| 厂商与扶持计划 / Vendor & Program | 最高额度 / Max Grant | 类别 / Category | 自筹可申 / Self-Funded | 申请方式 / Access | 条件与期限 / Terms & Duration | 入口 / Links |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
        for r in rows:
            sf = "支持自筹" if r.get("self_funded_eligible") else "需融资/孵化器"
            partner = "需推荐码" if r.get("requires_partner_code") else "官网直申"
            summary = esc(r.get("duration_summary") or r.get("summary") or "")
            official = r.get("official_url") or ""
            detail_path = r.get("url") or f"/startup/credits/{r.get('slug', '')}"
            detail_url = f"{BASE_URL}{detail_path}" if detail_path.startswith("/") else detail_path
            link_parts = []
            if official:
                link_parts.append(f"[官网]({official})")
            link_parts.append(f"[指南]({detail_url})")
            out.append(
                f"| **{esc(r.get('vendor_name'))}** · {esc(r.get('program_name'))} | **{esc(r.get('max_credit_display'))}** | {esc(r.get('category_label') or r.get('category'))} | {sf} | {partner} | {summary} | {' · '.join(link_parts)} |"
            )
        return out

    lines = [
        "# 国内外大厂 AI 与云算力创业扶持包实核清单（免股权）",
        "",
        f"> **Verified AI & Cloud Startup Credit Programs (Equity-Free)** — 同步自 [模真真（Mozhenzhen）]({BASE_URL}/startup)  ",
        f"> **更新时间 / Updated**: `{now_str} (UTC+8)`  ",
        f"> **在架实核扶持包 / Active Programs**: `{len(items)}` 项（`{len(global_items)}` 项全球/出海 + `{len(china_items)}` 项国内；`{self_funded_count}` 项支持自筹无融资团队直申）  ",
        f"> **实时目录与首年成本算账器 / Live Directory & Calculator**: <{BASE_URL}/startup> · <{BASE_URL}/startup/calculator>",
        "",
        "> **核实说明 / Verification Policy**: 下方项目均依据厂商官网一手条款核对，已停止申请的计划会直接下线不凑数。云扶持额度以实际审批结果为准，规划预算时请按现金开销留足余量。",
        "",
        f"## 1. 全球与出海大厂扶持 / Global Cloud, AI & Dev-Tool Grants（{len(global_items)} 项）",
        "",
        *render_credit_table(global_items),
        "",
        f"## 2. 国内大厂与大模型算力扶持 / China Domestic Cloud & Model Grants（{len(china_items)} 项）",
        "",
        *render_credit_table(china_items),
        "",
        "---",
        "",
        "### 如何查询最新实时数据 / Query Live Data",
        "",
        f"- 创业云扶持包与 OPC 政策目录：<{BASE_URL}/startup>",
        f"- AI 创业首年成本算账器：<{BASE_URL}/startup/calculator>",
        f"- 通过免密钥 MCP 工具 `search_startup_cloud_credits` 与 `estimate_startup_plan` 实时查询：<{BASE_URL}/ai-assistant>",
        "- 通用 Agent Skill：<https://github.com/mozhenzhen/mozhenzhen-skill> · 命令行验真 CLI：<https://github.com/mozhenzhen/mozhenzhen-cli>",
    ]
    return "\n".join(lines) + "\n"


def build_official_subscriptions_md(subs_data: dict[str, Any], now_str: str) -> str:
    items = subs_data.get("items") or []
    grouped: dict[tuple[str, str, str, str], list[dict[str, Any]]] = defaultdict(list)
    for x in items:
        if x.get("billing_cycle") != "monthly":
            continue
        cny = x.get("cny_reference")
        if cny is None:
            continue
        try:
            if float(cny) <= 0:
                continue
        except (TypeError, ValueError):
            continue
        key = (
            str(x.get("ai_product_code") or ""),
            str(x.get("ai_product_name") or ""),
            str(x.get("plan_code") or ""),
            str(x.get("display_name") or ""),
        )
        grouped[key].append(x)

    summary_rows = []
    for (prod_code, prod_name, plan_code, display_name), rows in grouped.items():
        if len(rows) < 2:
            continue
        rows_sorted = sorted(rows, key=lambda r: float(r["cny_reference"]))
        lowest = rows_sorted[0]
        us_rows = [r for r in rows if r.get("region_code") == "US"]
        us_web = [r for r in us_rows if r.get("price_channel") == "web"]
        global_web = [r for r in rows if r.get("region_code") == "global" and r.get("price_channel") == "web"]
        baseline_pool = us_web or global_web or us_rows
        us_ref = sorted(baseline_pool, key=lambda r: float(r["cny_reference"]))[0] if baseline_pool else None

        min_cny = float(lowest["cny_reference"])
        us_cny = float(us_ref["cny_reference"]) if us_ref else None
        save_pct = ((us_cny - min_cny) / us_cny * 100.0) if us_cny is not None else None

        summary_rows.append({
            "prod_code": prod_code,
            "prod_name": prod_name,
            "plan_code": plan_code,
            "display_name": display_name,
            "region_count": len({(r.get("region_code"), r.get("price_channel")) for r in rows}),
            "lowest": lowest,
            "us_ref": us_ref,
            "min_cny": min_cny,
            "us_cny": us_cny,
            "save_pct": save_pct,
        })

    summary_rows.sort(key=lambda r: (-r["region_count"], r["prod_name"], r["min_cny"]))
    product_count = len({x.get("ai_product_code") for x in items if x.get("ai_product_code")})
    region_total = len({x.get("region_code") for x in items if x.get("region_code") and x["region_code"] != "global"})

    lines = [
        "# 主流 AI 官方订阅全球各地区价格横比表（按月档位）",
        "",
        f"> **Global Official AI Subscription Regional Price Benchmark (Monthly Tiers)** — 同步自 [模真真（Mozhenzhen）]({BASE_URL}/ai-accounts/official-prices)  ",
        f"> **更新时间 / Updated**: `{now_str} (UTC+8)`  ",
        f"> **覆盖范围 / Coverage**: `{len(items)}` 条实核官方地区报价，覆盖 `{product_count}` 款产品 / `{region_total}` 个国家及地区、汇总 `{len(summary_rows)}` 档多地区月付方案（官网、App Store 与 Google Play 渠道）  ",
        f"> **全球官方订阅实时比价页 / Live Explorer**: <{BASE_URL}/ai-accounts/official-prices>",
        "",
        "> **说明 / Note**: 地区官价受官方商店分区、本地支付方式与当地税费规则影响；订阅前请核对网页端与 App Store / Google Play 渠道差价及官方条款。",
        "",
        "| 产品与档位 / Product & Plan | 覆盖地区渠道 / Regions | 最低官价地区 / Lowest Official | 美区或全球基准价 / US or Global Baseline | 差价 / Diff | 实时明细 / Live |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for r in summary_rows:
        ch = r["lowest"]
        ch_orig = fmt_orig_price(ch.get("currency", ""), ch.get("price_amount"))
        ch_str = f"**{fmt_cny(r['min_cny'])}** ({esc(ch.get('region_code'))} · {esc(ch_orig)} · {esc(ch.get('price_channel'))})"
        if r["us_ref"] is not None:
            u = r["us_ref"]
            u_orig = fmt_orig_price(u.get("currency", ""), u.get("price_amount"))
            u_str = f"{fmt_cny(r['us_cny'])} ({esc(u.get('region_code'))} · {esc(u_orig)} · {esc(u.get('price_channel'))})"
        else:
            u_str = "—"
        savings = r["save_pct"]
        if savings is None:
            diff_str = "—"
        elif savings == 0:
            diff_str = "同价"
        elif savings < 0.1:
            diff_str = "<0.1%"
        else:
            diff_str = "-" + f"{savings:.1f}".removesuffix(".0") + "%"
        detail_url = f"{BASE_URL}/ai-accounts/official-prices/{r['prod_code']}/{r['plan_code']}"
        md_url = f"{detail_url}.md"
        lines.append(
            f"| **{esc(r['prod_name'])}** · {esc(r['display_name'])} | {r['region_count']} | {ch_str} | {u_str} | {diff_str} | [全地区]({detail_url}) · [.md]({md_url}) |"
        )

    lines.extend([
        "",
        "---",
        "",
        "### 如何查询最新实时数据 / Query Live Data",
        "",
        f"- 全球官方订阅交互比价页：<{BASE_URL}/ai-accounts/official-prices>",
        f"- 通过免密钥 MCP 工具 `compare_official_subscription_prices` 按国家及地区实时查询：<{BASE_URL}/ai-assistant>",
        "- 通用 Agent Skill：<https://github.com/mozhenzhen/mozhenzhen-skill> · 命令行验真 CLI：<https://github.com/mozhenzhen/mozhenzhen-cli>",
    ])
    return "\n".join(lines) + "\n"


def main() -> None:
    now = dt.datetime.now(CST)
    now_str = now.strftime("%Y-%m-%d %H:%M")
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    plans_data = fetch_json("/plans/data")
    wool = fetch_json("/api/mzz/wool")
    relays = fetch_json("/api/mzz/free-relays")
    credits_data = fetch_json("/api/mzz/startup/credits")
    subs_data = fetch_json("/api/mzz/official-subscriptions")

    coding_md = build_coding_plans_md(plans_data, now_str)
    free_md = build_free_quotas_md(wool, relays, now)
    credits_md = build_startup_cloud_credits_md(credits_data, now_str)
    subs_md = build_official_subscriptions_md(subs_data, now_str)

    (DATA_DIR / "coding-plans.md").write_text(coding_md, encoding="utf-8")
    (DATA_DIR / "free-ai-quotas.md").write_text(free_md, encoding="utf-8")
    (DATA_DIR / "startup-cloud-credits.md").write_text(credits_md, encoding="utf-8")
    (DATA_DIR / "official-subscription-prices.md").write_text(subs_md, encoding="utf-8")

    print(
        f"Synced coding-plans.md ({len(coding_md):,} chars), "
        f"free-ai-quotas.md ({len(free_md):,} chars), "
        f"startup-cloud-credits.md ({len(credits_md):,} chars), "
        f"official-subscription-prices.md ({len(subs_md):,} chars) at {now_str} UTC+8"
    )


if __name__ == "__main__":
    main()
