#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-10.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Three independent WebFetch passes returned
an identical, consistent set of 13 repos (markdown stage truncates at
affaan-m/ECC, a known WebFetch limit). No politically-sensitive repos present.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-10"
TODAY_FMT = "2026年09月10日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("ayghri/i-have-adhd", "https://github.com/ayghri/i-have-adhd", "Python", 34695, 4650,
     "一个阻止编码智能体把答案埋没在长篇输出里的技能，输出对 ADHD 友好、重点突出。"),
    ("Tencent/teamai-cli", "https://github.com/Tencent/teamai-cli", "TypeScript", 3003, 556,
     "腾讯开源的团队 AI 原生 CLI：让每一个团队都快速 AI Native 化。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 284040, 688,
     "superpowers：一套真正可用的智能体技能框架与软件开发方法论。"),
    ("pascalorg/editor", "https://github.com/pascalorg/editor", "TypeScript", 22940, 107,
     "开源 3D 建筑编辑器：本地 CLI + MCP 工具，兼顾人类与 AI 智能体的实用工作流。"),
    ("earthtojake/text-to-cad", "https://github.com/earthtojake/text-to-cad", "Python", 15040, 124,
     "面向 CAD / CAE / CAM 的智能体技能库。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 36621, 2249,
     "为 Claude Code、Codex 与 Pi 准备的 38 种编辑型图表类型，纯 HTML + SVG 实现，无阴影、拒绝 Mermaid 式套话。"),
    ("TauricResearch/TradingAgents", "https://github.com/TauricResearch/TradingAgents", "Python", 103973, 367,
     "TradingAgents：基于多智能体 LLM 的金融交易框架。"),
    ("liquidslr/system-design-notes", "https://github.com/liquidslr/system-design-notes", "—", 18018, 1397,
     "《System Design Interview》一书的学习笔记（整理与导读）。"),
    ("openai/plugins", "https://github.com/openai/plugins", "JavaScript", 6205, 498,
     "OpenAI 官方插件（Plugins）集合。"),
    ("freestylefly/awesome-gpt-image-2", "https://github.com/freestylefly/awesome-gpt-image-2", "JavaScript", 30077, 705,
     "Prompt as Code｜GPT-Image-2 工业级提示词引擎与模板库，530+ 案例逆向、20+ 套工业级模板，并提炼出 Skills。"),
    ("rohitg00/ai-engineering-from-scratch", "https://github.com/rohitg00/ai-engineering-from-scratch", "Python", 53711, 343,
     "ai-engineering-from-scratch：从零学习、构建并交付 AI 工程实践。"),
    ("vastsa/PI-Desktop", "https://github.com/vastsa/PI-Desktop", "TypeScript", 1677, 417,
     "本地优先的 AI 编码智能体桌面端：Electron + Rust 宿主机核心 + pi Agent Harness + 可安装插件。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 255192, 1133,
     "智能体 harness 性能优化系统 ECC：为 Claude Code / Codex / Opencode / Cursor 等提供技能、直觉、记忆、安全与研究优先开发范式。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "腾讯团队 AI 原生 CLI": ["teamai", "team ai native", "ai native"],
    "OpenAI 官方插件生态": ["openai/plugins", "openai"],
    "AI 编码智能体技能框架与方法论": ["superpowers", "agentic skills framework", "skills framework",
                              "i-have-adhd", "adhd", "burying the answer", "方法论"],
    "AI 驱动 3D / CAD 设计工具": ["editor", "3d architectural", "text-to-cad", "cad", "cae", "cam"],
    "Claude 编辑型图表规范": ["diagram-design", "diagram", "图表", "mermaid"],
    "多智能体金融交易框架": ["tradingagents", "trading", "金融交易", "multi-agents"],
    "系统设计面试笔记": ["system-design-notes", "system design", "系统设计"],
    "GPT-Image-2 提示词工程": ["gpt-image", "提示词引擎", "prompt as code"],
    "AI 工程从零实践": ["ai-engineering-from-scratch", "ai engineering", "从零"],
    "本地优先 AI 智能体桌面端": ["pi-desktop", "local-first", "agent desktop", "本地优先"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v56).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "mcp",
             "skill", "skills", "rag", "trading", "foundation", "harness"]
_CJK_KW = ["智能体", "大模型", "模型", "视觉", "智能", "情报", "监测", "强化学习"]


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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖腾讯团队 AI 原生 CLI、OpenAI 官方插件、智能体技能框架、AI 驱动 3D/CAD 设计、多智能体金融交易、GPT-Image-2 提示词工程、本地优先 AI 智能体桌面等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 10)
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

    import glob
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
