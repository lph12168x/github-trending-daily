#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-20.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (three independent passes returned identical lists of 13
repositories in the same order, confirming completeness). Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-20"
TODAY_FMT = "2026年08月20日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("harry0703/MoneyPrinterTurbo", "https://github.com/harry0703/MoneyPrinterTurbo", "Python", 110666, 2221,
     "利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频，是 AI 视频创作方向的持续热门项目。"),
    ("volcengine/OpenViking", "https://github.com/volcengine/OpenViking", "Python", 30188, 804,
     "面向 AI 智能体的自演化上下文数据库（火山引擎开源）：统一管理智能体记忆、知识 RAG 与技能。"),
    ("chaitanyagiri/munder-difflin", "https://github.com/chaitanyagiri/munder-difflin", "TypeScript", 2693, 795,
     "本地多智能体编排框架（local multi-agent harness），在本地运行多个 AI 智能体协作完成任务。"),
    ("mukul975/Anthropic-Cybersecurity-Skills", "https://github.com/mukul975/Anthropic-Cybersecurity-Skills", "Python", 29841, 766,
     "817 个面向 AI 智能体的结构化网络安全技能，映射到 MITRE ATT&CK、NIST CSF 2.0 等 6 大框架，兼容 Claude Code、Copilot、Codex、Cursor、Gemini CLI 等 20+ 平台。"),
    ("nautechsystems/nautilus_trader", "https://github.com/nautechsystems/nautilus_trader", "Rust", 26444, 80,
     "生产级、Rust 原生、确定性强事件驱动架构的高性能量化交易引擎。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 223808, 1894,
     "面向真实工程师的技能集合（Skills for Real Engineers），内容直接取自作者的 .agents 目录，是 Claude Code 技能生态的代表作之一。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 274272, 557,
     "一套可落地的智能体技能框架与软件开发方法论（agentic skills framework & software development methodology）。"),
    ("jundot/omlx", "https://github.com/jundot/omlx", "Python", 19839, 472,
     "面向 Apple Silicon 的 LLM 推理服务器，支持连续批处理与 SSD 缓存，通过 macOS 菜单栏管理。"),
    ("santifer/career-ops", "https://github.com/santifer/career-ops", "JavaScript", 65793, 198,
     "开源 AI 求职工具：扫描招聘网站、用结构化 A-F 评分（1.0-5.0）评估岗位、定制简历、跟踪投递，可本地运行于 Claude Code、Codex、OpenCode 等 AI 编码 CLI。"),
    ("immich-app/immich", "https://github.com/immich-app/immich", "TypeScript", 111876, 128,
     "高性能自托管照片与视频管理方案（self-hosted photo and video management）。"),
    ("amadeusprotocol/node", "https://github.com/amadeusprotocol/node", "Rust", 4549, 1397,
     "Amadeus Protocol 的去中心化协议节点客户端（按仓库名归类，页面暂未提供简介）。"),
    ("marceloprates/prettymaps", "https://github.com/marceloprates/prettymaps", "Python", 13121, 63,
     "基于 OpenStreetMap 数据绘制精美地图，底层使用 osmnx + matplotlib + shapely。"),
    ("genlayerlabs/genlayer-project-boilerplate", "https://github.com/genlayerlabs/genlayer-project-boilerplate", "TypeScript", 16225, 430,
     "GenLayer 意图驱动区块链（intent-driven blockchain）项目脚手架（按仓库名归类，页面暂未提供简介）。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 短视频生成": ["ai 大模型", "短视频", "money printer", "money printer turbo", "自动化工作流"],
    "智能体记忆与知识库": ["agent memory", "knowledge rag", "openviking", "rag", "self-evolving context", "智能体记忆", "上下文数据库"],
    "本地多智能体框架": ["multi-agent", "agent harness", "munder", "多智能体"],
    "AI 网络安全技能库": ["cybersecurity skills", "security skill", "网络安全", "mitre", "anthropic-cybersecurity"],
    "Claude Code 技能生态": ["skills for real engineers", "agentic skills framework", "superpowers", "skills", "智能体技能框架", "agent 技能框架"],
    "LLM 推理服务": ["llm inference", "inference server", "apple silicon", "omlx", "llm"],
    "AI 求职工具": ["ai job search", "ai 求职", "求职", "career", "tailor your cv", "cv", "定制简历"],
    "自托管照片管理": ["self-hosted photo", "immich", "照片与视频管理"],
    "高性能量化交易引擎": ["trading engine", "quant", "nautilus", "量化交易"],
    "精美地图绘制": ["maps", "openstreetmap", "prettymaps", "地图"],
    "Web3 意图区块链脚手架": ["genlayer", "boilerplate", "blockchain", "intent", "意图驱动"],
    "去中心化协议节点": ["amadeus", "protocol node", "node", "去中心化协议"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39/v40/v41).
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
    base.TODAY = date(2026, 8, 20)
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
