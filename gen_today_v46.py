#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-26.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (two independent passes returned identical lists of 16
repositories in the same order, confirming completeness). Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-26"
TODAY_FMT = "2026年08月26日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("freestylefly/awesome-gpt-image-2", "https://github.com/freestylefly/awesome-gpt-image-2", "JavaScript", 17964, 1698,
     "「提示词即代码」：GPT-Image2 工业级提示词引擎与模板库，逆向拆解 530+ 案例、提炼 20+ 套工业级模板，并整理为可复用 Skills，持续更新中。"),
    ("anthropics/claude-plugins-community", "https://github.com/anthropics/claude-plugins-community", "Python", 1771, 351,
     "Claude Cowork 与 Claude Code 的社区插件市场（community plugin marketplace，只读镜像），插件经官方目录提交。"),
    ("MadsLorentzen/ai-job-search", "https://github.com/MadsLorentzen/ai-job-search", "Python", 35323, 1265,
     "在本地运行的 AI 求职框架（基于 Claude Code）：自动评估招聘信息、定制简历、撰写求职信、准备面试，fork 即拥有，数据完全留在自己机器上。"),
    ("apache/maka", "https://github.com/apache/maka", "TypeScript", 3348, 543,
     "Apache 孵化中的本地优先 AI 智能体工作空间（local-first AI agent workspace），将消息、工具调用、权限决策与终止事件记录为仅追加日志（append-only log）。"),
    ("TauricResearch/TradingAgents", "https://github.com/TauricResearch/TradingAgents", "Python", 100273, 218,
     "多智能体 LLM 金融交易框架（Multi-Agents LLM Financial Trading Framework），用多个分工智能体模拟真实交易公司的研究、决策与执行流程。"),
    ("AgriciDaniel/claude-obsidian", "https://github.com/AgriciDaniel/claude-obsidian", "Python", 12747, 813,
     "为 Obsidian + Claude Code 打造的自组织 AI 第二大脑：投入任意素材，Claude 自动读取、链接并归档进一张由纯 Markdown 组成的互联知识图谱（开源 Notion 替代品，基于 Karpathy 的 LLM Wiki 模式）。"),
    ("rohitg00/ai-engineering-from-scratch", "https://github.com/rohitg00/ai-engineering-from-scratch", "Python", 49011, 569,
     "从零学、自己动手、再交付他人（Learn it. Build it. Ship it for others）——一套 AI 工程实践教程 / 代码库。"),
    ("tinyhumansai/openhuman", "https://github.com/tinyhumansai/openhuman", "Rust", 37786, 542,
     "个人 AI 超级智能体（Personal AI super intelligence）：构建本地优先的人生记忆、编排智能体集群与工作流，并具备深度研究能力。"),
    ("basecamp/omarchy", "https://github.com/basecamp/omarchy", "Shell", 31301, 1083,
     "Basecamp 团队推出的现代化、美观且有主见（Opinionated）的 Linux 桌面配置方案，一键搭建个人开发环境。"),
    ("Shubhamsaboo/awesome-llm-apps", "https://github.com/Shubhamsaboo/awesome-llm-apps", "Python", 134242, 161,
     "100+ 个 AI 智能体、Agent Skills 与 RAG 应用合集（免费且开源），涵盖检索增强、智能体工作流等大量可复用示例。"),
    ("multica-ai/andrej-karpathy-skills", "https://github.com/multica-ai/andrej-karpathy-skills", "Unknown", 207224, 830,
     "一份 CLAUDE.md 文件，提炼自 Andrej Karpathy 对 LLM 编程常见误区的观察，用于显著改善 Claude Code 的编码行为。"),
    ("openai/codex", "https://github.com/openai/codex", "Rust", 118131, 1181,
     "OpenAI 官方开源的轻量级终端编码智能体（coding agent），可直接在命令行中完成代码编写、修改与执行，是 Codex 系列在本地终端的代表作。"),
    ("marin-community/marin", "https://github.com/marin-community/marin", "Python", 2118, 231,
     "开源的基础模型研发框架（open-source framework for the research and development of foundation models），面向大模型训练与实验。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 111065, 982,
     "让 AI 智能体像房间里最懒的高级工程师那样思考（the laziest senior dev）：最好的代码是那些你从没写过的代码——倡导最小改动、最高杠杆的编码哲学。"),
    ("anthropics/claude-plugins-official", "https://github.com/anthropics/claude-plugins-official", "Python", 34101, 55,
     "Anthropic 官方维护的高质量 Claude Code 插件目录（official, Anthropic-managed directory of high quality Claude Code Plugins）。"),
    ("asciimoo/hister", "https://github.com/asciimoo/hister", "Go", 2789, 98,
     "你自己的搜索引擎（Your own search engine）——可自托管的个人搜索工具。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "终端编码智能体（Codex / Claude Code 生态）": ["codex", "coding agent", "终端编码", "轻量级终端"],
    "Claude Code 技能与插件生态": ["claude-plugins-community", "claude-plugins-official", "插件市场", "claude.md", "karpathy", "第二大脑", "claude-obsidian", "claude code"],
    "本地优先 AI 智能体工作空间": ["local-first ai agent workspace", "personal ai super intelligence", "人生记忆", "openhuman", "maka", "agent fleets"],
    "AI 求职与求职自动化": ["ai job application", "求职", "简历", "job search", "cover letter"],
    "AI 工程学习与实战": ["ai engineering", "从零", "learn it build it", "教程", "ai-engineering-from-scratch"],
    "多智能体金融交易框架": ["multi-agents llm financial", "trading", "金融交易", "tradingagents"],
    "开源基础模型研发框架": ["foundation models", "基础模型", "marin"],
    "AI 图像与提示词工程（GPT-Image2）": ["gpt-image", "提示词即代码", "prompt as code", "工业级模板"],
    "现代 Linux 桌面配置": ["opinionated linux", "modern & opinionated", "美观且有主见", "beautiful modern"],
    "AI 智能体与 RAG 应用合集": ["100+ ai agents", "rag apps", "rag 应用", "awesome-llm-apps"],
    "自托管个人搜索引擎": ["your own search engine", "搜索引擎", "hister"],
    "AI 编码哲学（最小改动杠杆）": ["laziest senior dev", "最懒", "最好的代码", "ponytail"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v45).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "skills", "rag", "chat", "red team"]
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
    base.TODAY = date(2026, 8, 26)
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
