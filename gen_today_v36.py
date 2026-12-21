#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-12.

Direct egress to github.com is blocked in the sandbox (SSL UNEXPECTED_EOF),
so data was fetched via two independent WebFetch calls that returned an
identical, consistent set of 17 repos. Reuses the polished light/dark HTML +
MD + index generation engine from gen_today_v26 by overriding its module
globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-12"
TODAY_FMT = "2026年08月12日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("PrimeIntellect-ai/prime-agent", "https://github.com/PrimeIntellect-ai/prime-agent", "TypeScript", 14105, 1138,
     "Prime Intellect 出品的自我进化 RLM（推理语言模型）智能体：面向编码工作流与长时自主任务。"),
    ("msitarzewski/agency-agents", "https://github.com/msitarzewski/agency-agents", "Shell", 143227, 958,
     "触手可及的「完整 AI 代理公司」：从前端能手到社区运营，每个智能体都是具备个性、流程与成熟交付物的专家。"),
    ("semantica-agi/semantica", "https://github.com/semantica-agi/semantica", "Python", 4892, 893,
     "面向上下文与可问责 AI 系统的图原生（Graph-Native）基础设施。"),
    ("stablyai/orca", "https://github.com/stablyai/orca", "TypeScript", 42781, 875,
     "Orca 是面向并行智能体集群的 ADE（智能体开发环境）：用自有订阅运行任意编码智能体，覆盖桌面、移动端与 VPS。"),
    ("HKUDS/DeepTutor", "https://github.com/HKUDS/DeepTutor", "Python", 34719, 812,
     "DeepTutor：面向终身个性化辅导的开源智能导师系统。"),
    ("paperclipai/paperclip", "https://github.com/paperclipai/paperclip", "TypeScript", 77166, 748,
     "职场中人人都在使用的开源智能体（Agent）管理应用。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 86223, 578,
     "addyosmani 出品、面向 AI 编码智能体的生产级工程技能库。"),
    ("anthropics/skills", "https://github.com/anthropics/skills", "Python", 168131, 485,
     "Anthropic 官方出品的 Agent Skills 公开仓库，集中维护可复用的智能体技能集合。"),
    ("calesthio/OpenMontage", "https://github.com/calesthio/OpenMontage", "Python", 47342, 458,
     "全球首个开源「智能体式」视频生产系统：12 条生产流水线、100+ 工具、700+ 智能体技能与生产知识文件，把 AI 编码助手变成完整视频工作室。"),
    ("practical-tutorials/project-based-learning", "https://github.com/practical-tutorials/project-based-learning", "Python", 278448, 401,
     "精选的「项目驱动」学习教程清单，覆盖各技术领域，边做边学。"),
    ("ZhuLinsen/daily_stock_analysis", "https://github.com/ZhuLinsen/daily_stock_analysis", "Python", 62131, 243,
     "LLM 驱动的多市场股票智能分析系统：多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行（中国项目）。"),
    ("jaywcjlove/awesome-mac", "https://github.com/jaywcjlove/awesome-mac", "Swift", 110471, 298,
     "精心收集并系统分类的高质量 macOS 软件合集，方便检索与使用（中国开发者项目）。"),
    ("vitali87/code-graph-rag", "https://github.com/vitali87/code-graph-rag", "Python", 3817, 341,
     "面向单体仓库（monorepo）的终极 RAG：借助 AI 与知识图谱查询、理解并编辑多语言代码库。"),
    ("3b1b/manim", "https://github.com/3b1b/manim", "Python", 90175, 197,
     "3Blue1Brown 出品、用于制作数学科普讲解视频的动画引擎。"),
    ("huggingface/transformers", "https://github.com/huggingface/transformers", "Python", 163808, 80,
     "Hugging Face Transformers：面向文本、视觉、音频与多模态前沿机器学习模型的框架，支持推理与训练。"),
    ("nvm-sh/nvm", "https://github.com/nvm-sh/nvm", "Shell", 94488, 22,
     "符合 POSIX 标准的 Node 版本管理器（bash 脚本），用于在同一台机器上管理多个 Node.js 版本。"),
    ("harveyai/harvey-labs", "https://github.com/harveyai/harvey-labs", "Python", 1080, 28,
     "Harvey 法律智能体能力评测基准：用于评估并提升智能体在法务工作上的表现。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 代理机构与集群生态": ["agency", "代理公司", "manage agents", "fleet of parallel agents",
                           "agents at work", "agency-agents", "paperclip", "orca"],
    "智能体技能框架": ["agent-skills", "agent skills", "skills", "public repository for agent skills"],
    "自我进化 RLM 推理智能体": ["rlm", "推理语言模型", "自我进化", "self-improving", "prime-agent"],
    "图原生 AI 基础设施": ["graph-native", "图原生", "accountable ai", "context and accountable", "semantica"],
    "代码图谱 RAG": ["rag", "知识图谱", "monorepo", "代码库", "code-graph"],
    "多智能体 LLM 金融分析": ["llm", "股票", "stock analysis", "金融", "daily_stock"],
    "终身个性化 AI 导师": ["tutor", "辅导", "tutoring", "personalized", "deeptutor"],
    "智能体式 AI 视频生产": ["agentic video", "视频生产", "video production", "openmontage"],
    "法律智能体评测基准": ["legal", "法务", "法律", "harvey", "benchmark"],
    "机器学习框架": ["machine learning", "transformers", "模型框架"],
    "Node 版本管理工具": ["node version manager", "nvm", "node.js versions"],
    "macOS 软件精选合集": ["macos software", "mac 软件", "awesome-mac"],
    "数学动画引擎": ["animation engine", "math videos", "动画引擎", "manim"],
    "项目驱动学习清单": ["project-based", "项目驱动", "tutorials", "教程清单"],
}


# Stricter AI matcher: the base version uses bare substring matching, so latin
# keywords like "ai" leak into unrelated names (e.g. "harveyai" contains "ai",
# "authentik" contains "ai"). Latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (no word boundaries in Chinese).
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
    base.TODAY = date(2026, 8, 12)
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
