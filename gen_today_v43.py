#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-21.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (two independent passes returned identical lists of 17
repositories in the same order, confirming completeness). Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-21"
TODAY_FMT = "2026年08月21日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("modular/modular", "https://github.com/modular/modular", "Mojo", 27947, 268,
     "Modular 平台（包含 MAX 推理引擎与 Mojo 编程语言），面向高性能 AI 基础设施与异构计算，致力于统一训练与推理的编程体验。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 226514, 2192,
     "面向真实工程师的技能集合（Skills for Real Engineers），内容直接取自作者的 .agents 目录，是 Claude Code 技能生态的代表作之一。"),
    ("AprilNEA/OpenLogi", "https://github.com/AprilNEA/OpenLogi", "Rust", 11887, 1545,
     "用 Rust 编写的本地优先罗技鼠标配置替代工具（Logitech Options+ 的开源平替），通过 HID++ 重映射按键、DPI 与 SmartShift，无需账号、无遥测。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 274948, 727,
     "一套可落地的智能体技能框架与软件开发方法论（agentic skills framework & software development methodology）。"),
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 4085, 449,
     "Cursor 编辑器插件规范与官方插件集合（plugin specification and official plugins）。"),
    ("santifer/career-ops", "https://github.com/santifer/career-ops", "JavaScript", 66687, 816,
     "开源 AI 求职工具：扫描招聘网站、用结构化 A-F 评分（1.0-5.0）评估岗位、定制简历、跟踪投递，可本地运行于 Claude Code、Codex、OpenCode 等 AI 编码 CLI。"),
    ("akitaonrails/ai-memory", "https://github.com/akitaonrails/ai-memory", "Rust", 3609, 332,
     "面向智能体编码 CLI 的长期记忆方案，并便于在不同智能体厂商之间交接上下文（long term memory for agent coding CLIs）。"),
    ("harry0703/MoneyPrinterTurbo", "https://github.com/harry0703/MoneyPrinterTurbo", "Python", 112950, 2761,
     "利用 AI 大模型和自动化工作流，根据主题或关键词一键生成高清短视频，是 AI 视频创作方向的持续热门项目。"),
    ("agent-substrate/substrate", "https://github.com/agent-substrate/substrate", "Go", 1396, 22,
     "Agent Substrate 的核心系统（the core system），智能体运行基础设施（按仓库名归类，页面暂未提供更详细简介）。"),
    ("chaitanyagiri/munder-difflin", "https://github.com/chaitanyagiri/munder-difflin", "TypeScript", 3132, 507,
     "本地多智能体编排框架（local multi-agent harness），在本地运行多个 AI 智能体协作完成任务。"),
    ("PostHog/posthog", "https://github.com/PostHog/posthog", "Python", 38004, 60,
     "🦔 PostHog 是领先的自驱动产品平台：AI 可观测性、分析、会话回放、特性开关、实验、错误追踪、日志等开发工具，覆盖 Slack、Web、桌面与 MCP。"),
    ("mahlernim/google-timeline-visualizer", "https://github.com/mahlernim/google-timeline-visualizer", "Kotlin", 1560, 657,
     "利用 Google 位置历史（Timeline）数据，可视化你一整年的旅行轨迹。"),
    ("volcengine/OpenViking", "https://github.com/volcengine/OpenViking", "Python", 31027, 950,
     "面向 AI 智能体的自演化上下文数据库（火山引擎开源）：统一管理智能体记忆、知识 RAG 与技能。"),
    ("JuliusBrussee/caveman", "https://github.com/JuliusBrussee/caveman", "Go", 99638, 258,
     "Claude Code 技能：像原始人一样说话，减少 65% 的 token 消耗（why use many token when few token do trick）。"),
    ("makeplane/plane", "https://github.com/makeplane/plane", "TypeScript", 56503, 98,
     "🔥 开源的 Jira / Linear / Monday / ClickUp 替代方案，现代化项目管理平台，管理任务、冲刺、文档与分诊。"),
    ("Tencent/AI-Infra-Guard", "https://github.com/Tencent/AI-Infra-Guard", "Python", 4967, 50,
     "腾讯开源的全栈 AI 红队平台：通过 Agent 扫描、技能扫描、MCP 扫描、AI 基础设施扫描与 LLM 越狱评估，保障 AI 生态安全。"),
    ("RyanCodrai/turbovec", "https://github.com/RyanCodrai/turbovec", "Rust", 15947, 230,
     "基于 TurboQuant 构建的向量索引，使用 Rust 编写并提供 Python 绑定，面向高性能向量检索场景。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 短视频生成": ["ai 大模型", "短视频", "money printer", "automated ai workflow", "高清短视频"],
    "智能体记忆与知识库": ["ai memory", "long term memory", "openviking", "self-evolving context", "agent memory", "knowledge rag", "智能体记忆", "上下文数据库"],
    "Claude Code 技能生态": ["skills for real engineers", "agentic skills framework", "caveman", "claude code", "plugin", "智能体技能框架", "agent 技能"],
    "本地多智能体框架": ["multi-agent", "agent harness", "munder", "多智能体"],
    "智能体核心系统": ["agent substrate", "substrate", "core system", "智能体运行"],
    "AI 求职工具": ["ai job search", "ai 求职", "求职", "career", "tailor your cv", "定制简历"],
    "自驱动产品平台": ["self-driving product", "product platform", "自驱动产品", "会话回放", "特性开关"],
    "AI 红队安全平台": ["red team", "red teaming", "ai infra", "ai 安全", "jailbreak", "mcp scan", "红队", "安全"],
    "高性能 AI 基础设施（Mojo/向量）": ["mojo", "modular", "max", "vector index", "turboquant", "向量索引", "ai 基础设施"],
    "本地优先外设工具": ["logitech", "hid++", "本地优先", "外设", "鼠标"],
    "位置数据可视化": ["timeline", "location history", "可视化", "旅行轨迹", "位置历史"],
    "开源项目管理平台": ["project management", "jira alternative", "项目管理", "linear"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v42).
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
    base.TODAY = date(2026, 8, 21)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    # Mojo is newly appeared today; extend language color map for the engine.
    if "Mojo" not in base.LANG_COLORS:
        base.LANG_COLORS = dict(base.LANG_COLORS)
        base.LANG_COLORS["Mojo"] = "#FF4F19"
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
