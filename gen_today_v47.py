#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-27.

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

TODAY_STR = "2026-08-27"
TODAY_FMT = "2026年08月27日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("tt-a1i/archify", "https://github.com/tt-a1i/archify", "HTML", 17966, 1035,
     "一个 Agent 技能：用自包含、带动效且可高清导出的 HTML 生成美观、可验证的架构图、工作流图、时序图、数据流图与生命周期图。"),
    ("freestylefly/awesome-gpt-image-2", "https://github.com/freestylefly/awesome-gpt-image-2", "JavaScript", 21346, 4050,
     "「提示词即代码」：GPT-Image2 工业级提示词引擎与模板库，逆向拆解 530+ 案例、提炼 20+ 套工业级模板，并整理为可复用 Skills，持续更新中。"),
    ("anthropics/claude-plugins-official", "https://github.com/anthropics/claude-plugins-official", "Python", 34362, 308,
     "Anthropic 官方维护的高质量 Claude Code 插件目录（official, Anthropic-managed directory of high quality Claude Code Plugins）。"),
    ("Alishahryar1/free-claude-code", "https://github.com/Alishahryar1/free-claude-code", "Python", 50388, 536,
     "免费使用 Claude Code、Codex、Pi 与 OpenCode（13 亿+ 免费额度），支持终端、App、IDE 或手机（类 OpenClaw，支持语音且符合服务条款）。"),
    ("MadsLorentzen/ai-job-search", "https://github.com/MadsLorentzen/ai-job-search", "Python", 36484, 1300,
     "在本地运行的 AI 求职框架（基于 Claude Code）：自动评估招聘信息、定制简历、撰写求职信、准备面试，fork 即拥有，数据完全留在自己机器上。"),
    ("AgriciDaniel/claude-obsidian", "https://github.com/AgriciDaniel/claude-obsidian", "Python", 13440, 810,
     "为 Obsidian + Claude Code 打造的自组织 AI 第二大脑：投入任意素材，Claude 自动读取、链接并归档进一张由纯 Markdown 组成的互联知识图谱（开源 Notion 替代品，基于 Karpathy 的 LLM Wiki 模式）。"),
    ("basecamp/omarchy", "https://github.com/basecamp/omarchy", "Shell", 32028, 1024,
     "Basecamp 团队推出的现代化、美观且有主见（Opinionated）的 Linux 桌面配置方案，一键搭建个人开发环境。"),
    ("rohitg00/ai-engineering-from-scratch", "https://github.com/rohitg00/ai-engineering-from-scratch", "Python", 49584, 838,
     "从零学、自己动手、再交付他人（Learn it. Build it. Ship it for others）——一套 AI 工程实践教程 / 代码库。"),
    ("tinyhumansai/openhuman", "https://github.com/tinyhumansai/openhuman", "Rust", 38221, 525,
     "个人 AI 超级智能体（Personal AI super intelligence）：构建本地优先的人生记忆、编排智能体集群与工作流，并具备深度研究能力。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 112578, 1598,
     "让 AI 智能体像房间里最懒的高级工程师那样思考（the laziest senior dev）：最好的代码是那些你从没写过的代码——倡导最小改动、最高杠杆的编码哲学。"),
    ("anthropics/claude-plugins-community", "https://github.com/anthropics/claude-plugins-community", "Python", 2199, 538,
     "Claude Cowork 与 Claude Code 的社区插件市场（community plugin marketplace，只读镜像），插件经官方目录提交。"),
    ("ConardLi/garden-skills", "https://github.com/ConardLi/garden-skills", "CSS", 10928, 113,
     "ConardLi 开源的 Skills 合集，涵盖网页设计、知识检索、图像生成等方向（含 Claude Code / Codex 兼容技能）。"),
    ("browser-use/browser-use", "https://github.com/browser-use/browser-use", "Python", 110987, 149,
     "让网站对 AI 智能体来说更易用，轻松实现在线任务自动化（Make websites accessible for AI agents）。"),
    ("K-Dense-AI/scientific-agent-skills", "https://github.com/K-Dense-AI/scientific-agent-skills", "Python", 34736, 138,
     "把任意 AI 智能体变成 AI 科学家：面向科学的头号 Agent Skills 库，已被全球 17.5 万+ 科学家使用；含 163 个即用技能 + 100+ 科学数据库（生物 / 化学 / 医药 / 药物发现），兼容 Cursor、Claude Code、Codex 等。"),
    ("marin-community/marin", "https://github.com/marin-community/marin", "Python", 2464, 441,
     "开源的基础模型研发框架（open-source framework for the research and development of foundation models），面向大模型训练与实验。"),
    ("VoltAgent/awesome-agent-skills", "https://github.com/VoltAgent/awesome-agent-skills", "Unknown", 32645, 242,
     "精选 1000+ 个 Agent 技能合集，来自官方团队与社区，兼容 Claude Code、Codex、Gemini CLI、Cursor 等。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "Agent 技能生态（架构 / 科学 / 通用 Skills 库）": ["agent 技能", "skills", "agent-skills", "第二大脑", "agent skills"],
    "Claude Code 与插件生态": ["claude code", "claude-plugins", "插件目录", "插件市场", "插件"],
    "AI 求职与本地求职自动化": ["job search", "求职", "简历", "cover letter"],
    "本地优先 AI 智能体工作空间": ["personal ai super intelligence", "人生记忆", "openhuman", "agent fleets"],
    "AI 工程学习与实战": ["ai 工程", "教程", "ai-engineering"],
    "AI 图像与提示词工程（GPT-Image2）": ["gpt-image", "提示词即代码", "prompt as code", "工业级模板"],
    "现代 Linux 桌面配置": ["opinionated", "beautiful modern", "美观", "linux"],
    "浏览器智能体自动化": ["make websites accessible", "ai 智能体", "在线任务自动化", "browser-use"],
    "开源基础模型研发框架": ["foundation models", "基础模型", "marin"],
    "AI 编码哲学（最小改动杠杆）": ["laziest senior dev", "最懒", "最好的代码", "ponytail"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v46).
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
    base.TODAY = date(2026, 8, 27)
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
