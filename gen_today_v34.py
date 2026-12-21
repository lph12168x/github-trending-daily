#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-10.

Direct egress to github.com is blocked in the sandbox (SSL UNEXPECTED_EOF),
so data was fetched via four independent WebFetch calls that returned an
identical, consistent set of 12 repos (the WebFetch extractor hard-truncates
its output around the 12th item regardless of prompt tuning). Reuses the
polished light/dark HTML + MD + index generation engine from gen_today_v26
by overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-10"
TODAY_FMT = "2026年08月10日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("PrimeIntellect-ai/prime-agent", "https://github.com/PrimeIntellect-ai/prime-agent", "TypeScript", 11090, 2356,
     "Prime Intellect 出品的自我进化 RLM（推理语言模型）智能体：面向编码工作流与长时自主任务，能在运行中持续自我改进。"),
    ("msitarzewski/agency-agents", "https://github.com/msitarzewski/agency-agents", "Shell", 140677, 858,
     "触手可及的「完整 AI 代理公司」：从前端能手到社区运营，每个智能体都是具备个性、流程与成熟交付物的专家。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 85139, 680,
     "addyosmani 出品、面向 AI 编码智能体的生产级工程技能库。"),
    ("google/skills", "https://github.com/google/skills", "Python", 17223, 528,
     "Google 官方发布的 Agent Skills：面向 Google 产品与技术栈的智能体技能集合。"),
    ("Comfy-Org/ComfyUI", "https://github.com/Comfy-Org/ComfyUI", "Python", 125520, 365,
     "功能最强大、模块化程度最高的扩散模型图形化界面（GUI）/API/后端，基于节点图（graph/nodes）工作流。"),
    ("goauthentik/authentik", "https://github.com/goauthentik/authentik", "Python", 24274, 310,
     "你需要那块「认证胶水」：开源的身份认证与 SSO 统一门户。"),
    ("ZhuLinsen/daily_stock_analysis", "https://github.com/ZhuLinsen/daily_stock_analysis", "Python", 61191, 306,
     "由 LLM 驱动的多市场股票智能分析系统：聚合多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行（中国项目）。"),
    ("pranshuparmar/witr", "https://github.com/pranshuparmar/witr", "Go", 20659, 210,
     "「为什么它在运行？」——把任意进程、端口、容器或文件回溯到它的启动源头，提供 CLI + TUI 排查工具。"),
    ("pingdotgg/t3code", "https://github.com/pingdotgg/t3code", "TypeScript", 17659, 163,
     "T3 团队（Theo）打造的开源 AI 编码环境 / 全栈应用脚手架（TypeScript）。"),
    ("vitali87/code-graph-rag", "https://github.com/vitali87/code-graph-rag", "Python", 2984, 96,
     "面向单体仓库（monorepo）的终极 RAG：借助 AI 与知识图谱查询、理解并编辑多语言代码库。"),
    ("google-deepmind/weathernext", "https://github.com/google-deepmind/weathernext", "Python", 7087, 86,
     "Google DeepMind 出品的次季节到两周尺度天气预报基础模型。"),
    ("harveyai/harvey-labs", "https://github.com/harveyai/harvey-labs", "Python", 827, 47,
     "Harvey 推出的基准测试：用于评估并提升智能体在支持法律工作方面的能力。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "自我进化推理智能体（RLM）": ["rlm", "推理语言模型", "自我进化"],
    "AI 代理机构生态": ["agency", "代理公司"],
    "AI 编码智能体技能库": ["skills", "agent-skills"],
    "扩散模型与 AI 创意工作流": ["扩散模型", "diffusion"],
    "开源身份认证与 SSO": ["认证", "sso"],
    "LLM 驱动的股票分析": ["股票", "多市场", "llm"],
    "进程溯源与运维排查": ["进程", "端口"],
    "代码图谱 RAG": ["rag", "知识图谱", "monorepo"],
    "天气预报基础模型": ["天气", "weather"],
    "法律智能体能力基准": ["法律", "基准"],
}


# Stricter AI matcher: the base version uses bare substring matching, so latin
# keywords like "ai" leak into unrelated names (e.g. "harveyai" contains "ai",
# "authentik" contains "ai"). Latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (no word boundaries in Chinese).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "rag", "chat"]
_CJK_KW = ["智能体", "大模型", "模型", "视觉", "情报", "监测"]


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
    base.TODAY = date(2026, 8, 10)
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
