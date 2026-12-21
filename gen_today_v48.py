#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-28.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (two independent passes returned identical lists of 19
repositories in the same order, confirming completeness). Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-28"
TODAY_FMT = "2026年08月28日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("bilawalsidhu/gods-eye-view", "https://github.com/bilawalsidhu/gods-eye-view", "JavaScript", 8080, 1984,
     "浏览器里的「间谍卫星」模拟器：数据真实可查，在照片级真实的 3D 地球上实时呈现开源空间情报（spatial intelligence）。"),
    ("zedeus/nitter", "https://github.com/zedeus/nitter", "Nim", 13878, 71,
     "Twitter 的轻量开源替代前端，注重隐私、无算法追踪。"),
    ("freestylefly/awesome-gpt-image-2", "https://github.com/freestylefly/awesome-gpt-image-2", "JavaScript", 23011, 2096,
     "提示词即代码（Prompt as Code）：GPT-Image2 工业级提示词引擎与模板库，逆向拆解 530+ 案例、提炼 20+ 套工业级模板，并整理为可复用的 Skills，持续更新中。"),
    ("tt-a1i/archify", "https://github.com/tt-a1i/archify", "JavaScript", 23269, 4239,
     "一个 Agent 技能：用自包含、带动效且可高清导出的 HTML 生成美观、可验证的架构图、工作流图、时序图、数据流图与生命周期图。"),
    ("JetBrains/go-modern-guidelines", "https://github.com/JetBrains/go-modern-guidelines", "Go", 2096, 300,
     "帮助 AI 编码智能体（coding agents）写出现代化、符合最佳实践的 Go 代码指南。"),
    ("anthropics/claude-plugins-official", "https://github.com/anthropics/claude-plugins-official", "Python", 34691, 292,
     "Anthropic 官方维护的高质量 Claude Code 插件目录（official, Anthropic-managed directory of high quality Claude Code Plugins）。"),
    ("K-Dense-AI/scientific-agent-skills", "https://github.com/K-Dense-AI/scientific-agent-skills", "Python", 35316, 498,
     "把任意 AI 智能体变成 AI 科学家：面向科学的头号 Agent Skills 库，已被全球 17.5 万+ 科学家使用；含 163 个即用技能 + 100+ 科学数据库（生物 / 化学 / 医药 / 药物发现），兼容 Cursor、Claude Code、Codex 等。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 114054, 1613,
     "让 AI 智能体像房间里最懒的高级工程师那样思考：最好的代码是那些你从没写过的代码——倡导最小改动、最高杠杆的编码哲学。"),
    ("calesthio/OpenMontage", "https://github.com/calesthio/OpenMontage", "Python", 52371, 1292,
     "全球首个开源智能体视频生产系统：12 条生产流水线、100+ 工具、700+ 智能体技能与生产知识文件，把你的 AI 编码助手变成完整的视频制作工作室。"),
    ("rohitg00/ai-engineering-from-scratch", "https://github.com/rohitg00/ai-engineering-from-scratch", "Python", 50171, 552,
     "从零学、自己动手、再交付他人（Learn it. Build it. Ship it for others）——一套 AI 工程实践教程 / 代码库。"),
    ("ConardLi/garden-skills", "https://github.com/ConardLi/garden-skills", "CSS", 11328, 415,
     "ConardLi 开源的 Skills 合集，涵盖网页设计、知识检索、图像生成等方向（含 Claude Code / Codex 兼容技能）。"),
    ("thedotmack/claude-mem", "https://github.com/thedotmack/claude-mem", "JavaScript", 92279, 143,
     "跨会话的持久上下文：捕获智能体在每个会话里的全部行为，用 AI 压缩后把相关上下文注入未来会话；兼容 Claude Code、OpenClaw、Codex、Gemini、Hermes、Copilot、OpenCode 等。"),
    ("google/googletest", "https://github.com/google/googletest", "C++", 39046, 9,
     "GoogleTest：Google 的 C++ 测试与 Mock 框架。"),
    ("AgriciDaniel/claude-obsidian", "https://github.com/AgriciDaniel/claude-obsidian", "Python", 14008, 634,
     "为 Obsidian + Claude Code 打造的自组织 AI 第二大脑：投入任意素材，Claude 自动读取、链接并归档进一张由纯 Markdown 组成的互联知识图谱（开源 Notion 替代品，基于 Karpathy 的 LLM Wiki 模式）。"),
    ("marin-community/marin", "https://github.com/marin-community/marin", "Python", 2697, 255,
     "开源的基础模型研发框架（open-source framework for the research and development of foundation models），面向大模型训练与实验。"),
    ("ComposioHQ/awesome-claude-skills", "https://github.com/ComposioHQ/awesome-claude-skills", "Python", 73611, 130,
     "精选的 Claude Skills、资源与工具合集，用于自定义 Claude AI 工作流。"),
    ("actions/checkout", "https://github.com/actions/checkout", "TypeScript", 8728, 8,
     "GitHub Actions 官方动作：在 CI 中检出代码仓库。"),
    ("OpenCut-app/OpenCut", "https://github.com/OpenCut-app/OpenCut", "TypeScript", 87432, 478,
     "开源剪映（CapCut）替代工具，面向视频创作者的免费视频剪辑方案。"),
    ("TauricResearch/TradingAgents", "https://github.com/TauricResearch/TradingAgents", "Python", 101230, 229,
     "TradingAgents：多智能体 LLM 金融交易框架（Multi-Agents LLM Financial Trading Framework）。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "Agent 技能生态（架构 / 科学 / 通用 Skills 库）": ["agent skill", "agent skills", "skills", "第二大脑", "second brain"],
    "Claude Code 与插件生态": ["claude", "plugin", "插件"],
    "AI 视频生产系统": ["agentic video", "video production", "视频生产", "openmontage"],
    "AI 工程学习与实战": ["ai-engineering", "教程", "learn it"],
    "空间智能与实时地球情报": ["spatial intelligence", "间谍卫星", "spy satellite", "gods-eye"],
    "AI 编码智能体指南": ["ai coding agents", "modern go", "go-modern"],
    "开源基础模型研发框架": ["foundation models", "基础模型", "marin"],
    "多智能体金融交易框架": ["tradingagents", "multi-agents", "llm financial", "金融交易"],
    "开源视频剪辑（剪映替代）": ["capcut", "剪映", "opencut"],
    "隐私优先替代前端": ["twitter front-end", "alternative twitter", "nitter"],
    "经典基础设施回归": ["testing and mocking", "checkout", "action for", "测试"],
    "AI 编码哲学（最小改动杠杆）": ["laziest senior dev", "最懒", "最好的代码", "ponytail"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v47).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "skills", "rag", "trading", "foundation"]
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖 Agent 技能、Claude 插件、AI 视频生产、基础模型研发、金融交易智能体等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 28)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace
    # Add Nim language color (first appearance in Trending digest).
    base.LANG_COLORS = {**base.LANG_COLORS, "Nim": "#FFC200"}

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
    import glob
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
