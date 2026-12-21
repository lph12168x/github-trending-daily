#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-24.

Direct egress to github.com is blocked in the sandbox, so Trending data is
fetched via WebFetch (two independent passes returned identical lists of 18
repositories in the same order, confirming completeness). Reuses the polished
light/dark HTML + MD + index generation engine from gen_today_v26 by
overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-24"
TODAY_FMT = "2026年08月24日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("openai/codex", "https://github.com/openai/codex", "Rust", 115190, 2715,
     "OpenAI 官方开源的轻量级终端编码智能体（coding agent），可直接在命令行中完成代码编写、修改与执行，是 Codex 系列在本地终端的代表作。"),
    ("freestylefly/awesome-gpt-image-2", "https://github.com/freestylefly/awesome-gpt-image-2", "JavaScript", 12723, 401,
     "「提示词即代码」：GPT-Image2 工业级提示词引擎与模板库，逆向拆解 470+ 案例、提炼 20+ 套工业级模板，并整理为可复用 Skills，持续更新。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 233860, 2447,
     "面向真实工程师的技能集合（Skills for Real Engineers），内容直接取自作者的 .agents 目录，是 Claude Code 技能生态中最具代表性的合集之一。"),
    ("basecamp/omarchy", "https://github.com/basecamp/omarchy", "Shell", 29139, 750,
     "Basecamp 团队推出的现代化、美观且有主见（Opinionated）的 Linux 桌面配置方案，一键搭建个人开发环境。"),
    ("AprilNEA/OpenLogi", "https://github.com/AprilNEA/OpenLogi", "Rust", 14951, 1009,
     "用 Rust 编写的本地优先罗技鼠标配置替代工具（Logitech Options+ 开源平替），经 HID++ 重映射按键、DPI 与 SmartShift，无账号、无遥测。"),
    ("block/buzz", "https://github.com/block/buzz", "Rust", 30111, 410,
     "蜂群思维（hive mind）通信协作平台，支持去中心化的实时团队沟通与信息同步。"),
    ("apache/maka", "https://github.com/apache/maka", "TypeScript", 2357, 51,
     "Apache 孵化中的本地优先 AI 智能体工作空间（local-first AI agent workspace），将消息、工具调用、权限决策与终止事件记录为仅追加日志（append-only log）。"),
    ("Alishahryar1/free-claude-code", "https://github.com/Alishahryar1/free-claude-code", "Python", 47970, 1081,
     "在终端、App、IDE 或手机上免费使用 Claude Code、Codex、Pi、OpenCode 等（1.3B+ 免费 token，支持语音，对服务条款友好）。"),
    ("tinyhumansai/openhuman", "https://github.com/tinyhumansai/openhuman", "Rust", 36749, 39,
     "个人 AI 超级智能体（Personal AI super intelligence）：构建本地优先的人生记忆、编排智能体集群与工作流，并具备深度研究能力。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 242558, 427,
     "智能体运行框架性能优化系统（agent harness performance optimization）：为 Claude Code、Codex、Opencode、Cursor 等提供技能、本能、记忆、安全与研究优先的开发能力。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 69073, 131,
     "原创智能体元框架（agent meta-harness）：部署多智能体集群、协调自主工作流、构建对话式 AI 系统，集成自适应记忆、自学习智能与 RAG。"),
    ("VoltAgent/awesome-agent-skills", "https://github.com/VoltAgent/awesome-agent-skills", "Unknown", 31296, 156,
     "收录 1000+ 智能体技能的精选合集（awesome-agent-skills），来自官方团队与社区，兼容 Claude Code、Codex、Gemini CLI、Cursor 等主流智能体平台。"),
    ("virgiliojr94/book-to-skill", "https://github.com/virgiliojr94/book-to-skill", "Python", 24666, 417,
     "将任意技术书籍 PDF 转化为 Claude Code 技能（book-to-skill），开箱即用，方便边工作边学习、查阅与调用。"),
    ("dani-garcia/vaultwarden", "https://github.com/dani-garcia/vaultwarden", "Rust", 65962, 78,
     "用 Rust 编写的非官方 Bitwarden 兼容服务端（原 bitwarden_rs），轻量级自托管密码管理器。"),
    ("anthropics/claude-plugins-community", "https://github.com/anthropics/claude-plugins-community", "Python", 957, 225,
     "Claude Cowork 与 Claude Code 的社区插件市场（community plugin marketplace，只读镜像），插件经官方目录提交。"),
    ("ripienaar/free-for-dev", "https://github.com/ripienaar/free-for-dev", "HTML", 134430, 615,
     "面向 DevOps 与运维开发者的免费 SaaS / PaaS / IaaS 资源清单（free-for-dev），汇总各类含免费层级的云服务。"),
    ("Comfy-Org/ComfyUI", "https://github.com/Comfy-Org/ComfyUI", "Python", 129389, 201,
     "最强大、模块化的扩散模型图形化界面（GUI/API/后端），以节点图方式搭建与运行 AI 图像/视频生成工作流。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 234994, 454,
     "NousResearch 出品的智能体（The agent that grows with you），随使用不断进化的个人 AI 助手。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "终端编码智能体（Codex / Claude Code 生态）": ["codex", "claude code", "coding agent", "free-claude-code", "轻量级终端"],
    "Claude Code 技能与插件生态": ["skills for real engineers", "技能集合", "agent skills", "awesome-agent-skills", "book-to-skill", "claude-plugins", "插件市场", "社区插件"],
    "本地优先 AI 智能体工作空间": ["local-first ai agent workspace", "local-first memory", "personal ai super intelligence", "人生记忆", "openhuman", "maka", "本地优先"],
    "AI 智能体运行框架与编排": ["agent harness", "agent meta-harness", "multi-player swarms", "agent fleets", "orchestrator", "ecc", "ruflo", "智能体运行", "自主工作流", "性能优化系统"],
    "AI 图像与视频生成（扩散模型）": ["diffusion model", "gpt-image", "扩散模型", "图像", "视频生成", "提示词引擎"],
    "现代 Linux 桌面配置": ["opinionated linux", "modern & opinionated", "modern linux", "美观且有主见"],
    "本地优先外设替代工具": ["logitech", "罗技", "hid++", "外设", "鼠标", "logitech options"],
    "蜂群通信协作平台": ["hive mind", "communication platform", "蜂群"],
    "自托管密码管理": ["bitwarden", "密码", "兼容服务端"],
    "免费开发资源清单": ["free tiers", "saas", "free-for-dev", "免费层级", "免费 saas"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v43).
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
    base.TODAY = date(2026, 8, 24)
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
