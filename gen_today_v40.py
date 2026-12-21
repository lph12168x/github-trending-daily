#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-18.

Direct egress to github.com is blocked in the sandbox (SSL WRONG_VERSION_NUMBER
on every proxy host), and WebFetch truncates github.com/trending at ~11 repos
and reorders them. The 11 repositories below were extracted from three
consistent WebFetch passes (names, descriptions, languages and star counts
agree across passes). "Stars today" values are taken from WebFetch; the report
re-sorts by them. Reuses the polished light/dark HTML + MD + index generation
engine from gen_today_v26 by overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-18"
TODAY_FMT = "2026年08月18日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("harry0703/MoneyPrinterTurbo", "https://github.com/harry0703/MoneyPrinterTurbo", "Python", 106045, 1189,
     "利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频，是 AI 视频创作方向持续走热的代表项目。"),
    ("cordiverse/cordis", "https://github.com/cordiverse/cordis", "TypeScript", 5587, 957,
     "时空可组合的元框架（Meta-Framework of Spatiotemporal Composability）：面向插件与模块在时空维度上的可组合与扩展。"),
    ("usestrix/strix", "https://github.com/usestrix/strix", "Python", 54184, 598,
     "开源 AI 渗透测试工具：自动发现并修复应用的安全漏洞，是 AI 安全赛道的热门项目。"),
    ("agalwood/Motrix", "https://github.com/agalwood/Motrix", "TypeScript", 53084, 344,
     "全功能下载管理器：支持 HTTP、FTP、BitTorrent、Magnet 等多种协议，界面美观、跨平台易用。"),
    ("santifer/career-ops", "https://github.com/santifer/career-ops", "JavaScript", 64653, 218,
     "开源 AI 求职工具：扫描招聘网站、用 A-F 结构化评分（1.0–5.0）评估岗位、定制简历并跟踪投递，可本地运行于 Claude Code / Codex / OpenCode 等 AI 编码 CLI。"),
    ("akitaonrails/ai-memory", "https://github.com/akitaonrails/ai-memory", "Rust", 2064, 207,
     "为 AI 编码 CLI 提供长期记忆方案，并实现不同智能体厂商之间的上下文交接（handoff）。"),
    ("mukul975/Anthropic-Cybersecurity-Skills", "https://github.com/mukul975/Anthropic-Cybersecurity-Skills", "Python", 28440, 198,
     "817 个面向 AI 智能体的结构化网络安全技能，映射到 MITRE ATT&CK、NIST CSF 2.0 等 6 大框架，兼容 Claude Code、Copilot、Codex、Cursor、Gemini CLI 等 20+ 平台。"),
    ("AlexsJones/llmfit", "https://github.com/AlexsJones/llmfit", "Rust", 32278, 198,
     "一行命令测出你的硬件能跑哪些大模型：汇聚数百个模型与供应商，按本机配置推荐可运行方案。"),
    ("immich-app/immich", "https://github.com/immich-app/immich", "TypeScript", 111163, 175,
     "高性能自托管照片与视频管理方案，可自部署、注重隐私，是 Google Photos 的开源替代品。"),
    ("nautechsystems/nautilus_trader", "https://github.com/nautechsystems/nautilus_trader", "Rust", 25919, 120,
     "生产级、Rust 原生的高性能量化交易引擎，采用确定性的事件驱动架构。"),
    ("jundot/omlx", "https://github.com/jundot/omlx", "Python", 18991, 78,
     "面向 Apple Silicon 的 LLM 推理服务器，支持连续批处理与 SSD 缓存，通过 macOS 菜单栏管理。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 短视频生成": ["ai 大模型", "短视频", "video", "money printer", "自动化工作流"],
    "时空可组合元框架": ["meta-framework", "spatiotemporal", "composability", "cordis", "元框架", "可组合"],
    "AI 渗透测试": ["penetration", "vulnerab", "渗透", "pentest", "strix"],
    "全功能下载管理器": ["download manager", "下载"],
    "AI 求职工具": ["job search", "求职", "cv", "简历", "career"],
    "智能体长期记忆": ["memory", "agent coding", "记忆", "handoff", "ai-memory"],
    "AI 网络安全技能库": ["cybersecurity skills", "网络安全", "mitre", "skill", "anthropic"],
    "大模型硬件适配": ["llm", "models & providers", "hardware", "大模型", "硬件", "llmfit"],
    "高性能自托管照片管理": ["self-hosted photo", "照片", "自托管", "immich"],
    "高性能量化交易引擎": ["trading engine", "量化", "trading", "nautilus"],
    "LLM 推理服务": ["llm inference", "inference server", "推理", "apple silicon", "omlx"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "rag", "chat"]
_CJK_KW = ["智能体", "大模型", "模型", "视觉", "智能", "情报", "监测"]


def _ai_match(r):
    hay = (r[5] or "").lower() + " " + r[0].lower()
    if any(k in hay for k in _CJK_KW):
        return True
    return any(re.search(r"(?<![a-z])" + re.escape(k) + r"(?![a-z])", hay)
               for k in _LATIN_KW)


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    max_cnt = max(lang_stats.values())
    top_langs = sorted([l for l, c in lang_stats.items() if c == max_cnt])
    top = repos[0]
    ins = [f'<li><b>{top[0]} 领跑今日榜单</b>：单日新增 <b>+{top[4]:,}</b> Stars，以「{top[2]}」项目强势登顶今天的热度榜。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:8])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:8])} 等）。</li>')

    ai = sorted([r for r in repos if _ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        themes = "、".join(list(CATS.keys())[:6])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖{themes}等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 18)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace

    print(f"Generating GitHub Trending report for {TODAY_FMT}...")
    html = base.gen_html(REPOS)
    md = base.gen_md(REPOS)
    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md)
    print(f"Generated: {html_path}")
    print(f"Generated: {md_path}")

    days = []
    for fname in sorted(glob.glob("github-trending-*.html"), reverse=True):
        ds = fname.replace("github-trending-", "").replace(".html", "")
        if ds == "index" or "-" not in ds:
            continue
        repos = base.parse_generic_for_index(open(fname, encoding="utf-8").read())
        if repos:
            days.append((ds, repos))
    days.sort(key=lambda x: x[0], reverse=True)
    index = base.render_index(days)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(index)
    print(f"Updated:  index.html ({len(days)} issues)")

    nav_utils.inject_nav()

    total_stars = sum(r[4] for r in REPOS)
    print(f"\nSummary: {len(REPOS)} repos, +{total_stars:,} stars today")
    print("Top 3 by today stars:")
    for i, r in enumerate(sorted(REPOS, key=lambda x: -x[4])[:3], 1):
        print(f"  #{i} {r[0]} (+{r[4]:,} stars)")

    print("\nPushing to GitHub...")
    base.git_push([html_path, md_path, "index.html"])
    print("\nDone! Published at: https://github.com/lph12168x/GitHub-Trending-Daily")
