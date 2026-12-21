#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-25.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (two independent passes returned identical lists of 19
repositories in the same order, confirming completeness). Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-25"
TODAY_FMT = "2026年08月25日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("Alishahryar1/free-claude-code", "https://github.com/Alishahryar1/free-claude-code", "Python", 49008, 891,
     "在终端、App、IDE 或手机上免费使用 Claude Code、Codex、Pi、OpenCode 等（1.3B+ 免费 token，支持语音，对服务条款友好），对标 OpenClaw 的免费入口。"),
    ("openai/codex", "https://github.com/openai/codex", "Rust", 117092, 1994,
     "OpenAI 官方开源的轻量级终端编码智能体（coding agent），可直接在命令行中完成代码编写、修改与执行，是 Codex 系列在本地终端的代表作。"),
    ("MadsLorentzen/ai-job-search", "https://github.com/MadsLorentzen/ai-job-search", "Python", 34098, 434,
     "在本地运行的 AI 求职框架（基于 Claude Code）：自动评估招聘信息、定制简历、撰写求职信、准备面试，fork 即拥有，数据完全留在自己机器上。"),
    ("multica-ai/andrej-karpathy-skills", "https://github.com/multica-ai/andrej-karpathy-skills", "Unknown", 206534, 588,
     "一份 CLAUDE.md 文件，提炼自 Andrej Karpathy 对 LLM 编程常见误区的观察，用于显著改善 Claude Code 的编码行为。"),
    ("makeplane/plane", "https://github.com/makeplane/plane", "TypeScript", 57947, 243,
     "开源的项目管理平台（Jira / Linear / Monday / ClickUp 替代品），用于管理任务、迭代冲刺、文档与需求分诊，现代团队协作首选。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 235827, 896,
     "NousResearch 出品的智能体（The agent that grows with you），随使用不断进化的个人 AI 助手。"),
    ("anthropics/claude-plugins-community", "https://github.com/anthropics/claude-plugins-community", "Python", 1363, 489,
     "Claude Cowork 与 Claude Code 的社区插件市场（community plugin marketplace，只读镜像），插件经官方目录提交。"),
    ("AprilNEA/OpenLogi", "https://github.com/AprilNEA/OpenLogi", "Rust", 15889, 1097,
     "用 Rust 编写的本地优先罗技鼠标配置替代工具（Logitech Options+ 开源平替），经 HID++ 重映射按键、DPI 与 SmartShift，无账号、无遥测。"),
    ("apache/maka", "https://github.com/apache/maka", "TypeScript", 2922, 411,
     "Apache 孵化中的本地优先 AI 智能体工作空间（local-first AI agent workspace），将消息、工具调用、权限决策与终止事件记录为仅追加日志（append-only log）。"),
    ("PostHog/posthog", "https://github.com/PostHog/posthog", "Python", 39006, 83,
     "领先的自驱动产品平台（self-driving products）：AI 可观测性、分析、会话回放、功能开关、实验、错误追踪、日志等开发者工具，可从 Slack / Web / 桌面 / MCP 驱动。"),
    ("openclaw/openclaw", "https://github.com/openclaw/openclaw", "TypeScript", 387441, 173,
     "你自己的个人 AI 助手（the lobster way），跨任意操作系统与平台运行，主打本地优先、随时可触达。"),
    ("AgriciDaniel/claude-obsidian", "https://github.com/AgriciDaniel/claude-obsidian", "Python", 11929, 310,
     "为 Obsidian + Claude Code 打造的自组织 AI 第二大脑：投入任意素材，Claude 自动读取、链接并归档进一张由纯 Markdown 组成的互联知识图谱（开源 Notion 替代品，基于 Karpathy 的 LLM Wiki 模式）。"),
    ("rohitg00/ai-engineering-from-scratch", "https://github.com/rohitg00/ai-engineering-from-scratch", "Python", 48306, 349,
     "从零学、自己动手、再交付他人（Learn it. Build it. Ship it for others）——一套 AI 工程实践教程 / 代码库。"),
    ("basecamp/omarchy", "https://github.com/basecamp/omarchy", "Shell", 30171, 1056,
     "Basecamp 团队推出的现代化、美观且有主见（Opinionated）的 Linux 桌面配置方案，一键搭建个人开发环境。"),
    ("tashfeenahmed/freellmapi", "https://github.com/tashfeenahmed/freellmapi", "TypeScript", 19795, 174,
     "统一的免费 LLM 网关：月 74 亿 token、34 家免费供应商、635 个免费模型端点，全部收敛到单一 /v1 接口，支持智能路由、自动故障转移与密钥加密。"),
    ("dani-garcia/vaultwarden", "https://github.com/dani-garcia/vaultwarden", "Rust", 66130, 175,
     "用 Rust 编写的非官方 Bitwarden 兼容服务端（原 bitwarden_rs），轻量级自托管密码管理器。"),
    ("freestylefly/awesome-gpt-image-2", "https://github.com/freestylefly/awesome-gpt-image-2", "JavaScript", 15591, 2449,
     "「提示词即代码」：GPT-Image2 工业级提示词引擎与模板库，逆向拆解 530+ 案例、提炼 20+ 套工业级模板，并整理为可复用 Skills，持续更新。"),
    ("VoltAgent/awesome-agent-skills", "https://github.com/VoltAgent/awesome-agent-skills", "Unknown", 31898, 602,
     "收录 1000+ 智能体技能的精选合集（awesome-agent-skills），来自官方团队与社区，兼容 Claude Code、Codex、Gemini CLI、Cursor 等主流智能体平台。"),
    ("tinyhumansai/openhuman", "https://github.com/tinyhumansai/openhuman", "Rust", 37286, 515,
     "个人 AI 超级智能体（Personal AI super intelligence）：构建本地优先的人生记忆、编排智能体集群与工作流，并具备深度研究能力。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "终端编码智能体（Codex / Claude Code 生态）": ["codex", "claude code", "coding agent", "free-claude-code", "轻量级终端"],
    "Claude Code 技能与插件生态": ["claude-plugins-community", "插件市场", "社区插件", "awesome-agent-skills", "agent skills", "claude-obsidian", "第二大脑", "知识图谱", "claude.md", "karpathy"],
    "本地优先 AI 智能体工作空间": ["local-first ai agent workspace", "local-first memory", "personal ai super intelligence", "人生记忆", "openhuman", "maka", "agent fleets"],
    "AI 求职与求职自动化": ["ai job application", "求职", "简历", "job search", "cover letter"],
    "AI 工程学习与实战": ["ai engineering", "从零", "learn it build it", "教程", "ai-engineering-from-scratch"],
    "现代 Linux 桌面配置": ["opinionated linux", "modern & opinionated", "modern linux", "美观且有主见", "beautiful modern"],
    "本地优先免费 LLM 网关": ["free llm", "免费 llm", "免费供应商", "llmapi", "免费模型", "free providers", "free model endpoints", "/v1 endpoint"],
    "开源项目管理平台": ["jira", "开源 jira", "项目管理", "project management", "linear alternative"],
    "自驱动产品平台": ["self-driving products", "自驱动", "posthog"],
    "自托管密码管理": ["bitwarden", "密码", "兼容服务端"],
    "AI 图像与视频生成（扩散模型 / 提示词工程）": ["gpt-image", "提示词引擎", "提示词即代码", "prompt as code", "工业级模板"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v44).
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
    base.TODAY = date(2026, 8, 25)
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
