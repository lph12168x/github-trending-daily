#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-07.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Two independent WebFetch passes returned
an identical, consistent set of 18 repos; no politically-sensitive repos present.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-07"
TODAY_FMT = "2026年09月07日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 251385, 1485,
     "智能体 harness 性能优化系统 ECC：为 Claude Code / Codex / Opencode / Cursor 等提供技能、直觉、记忆、安全与研究优先开发范式。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 254617, 2207,
     "真·工程师的技能合集 skills（来自 mattpocock 的 .agents 目录），开箱即用、覆盖日常工程场景。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 32400, 2079,
     "面向 Claude Code / Codex / Pi 的 38 种编辑型图表：自包含 HTML + SVG，无阴影、无 Mermaid 糊弄，干净专业。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 242566, 520,
     "会随你一起成长的智能体 hermes-agent（NousResearch 出品），主打个性化与持续进化。"),
    ("openai/skills", "https://github.com/openai/skills", "Python", 25628, 46,
     "OpenAI 官方为 Codex 推出的技能目录 skills，汇集可复用的智能体技能。"),
    ("anomalyco/opencode", "https://github.com/anomalyco/opencode", "TypeScript", 205276, 551,
     "开源编码智能体 opencode：轻量、可自托管，作为跨平台 AI 编码助手运行。"),
    ("blader/humanizer", "https://github.com/blader/humanizer", "Python", 44276, 748,
     "智能体技能 humanizer：消除文本中 AI 生成的痕迹，让文风更自然、更像人写。"),
    ("llvm/llvm-project", "https://github.com/llvm/llvm-project", "LLVM", 40218, 23,
     "LLVM 编译器与工具链技术的模块化、可复用集合，是众多现代编译器与语言后端的基石。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 129417, 1539,
     "ponytail：让 AI 智能体像最懒的高级工程师一样思考——能不写代码就不写，少做多得。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 70991, 276,
     "ruflo：首创的智能体元 harness（agent meta-harness），可部署多智能体集群、编排自主工作流、构建对话式 AI 系统，内置自适应记忆、自学习智能与 RAG，原生支持 Claude Code / Codex / Hermes。"),
    ("magnitudedev/magnitude", "https://github.com/magnitudedev/magnitude", "TypeScript", 3686, 604,
     "开源推理服务 magnitude：按你的硬件跑最优本地模型，接入你已在用的智能体（支持 Pi、OpenCode、Hermes、OpenClaw、Codex、Claude Code、Cline 等）。"),
    ("BraveOPotato/FckSignups", "https://github.com/BraveOPotato/FckSignups", "TypeScript", 3323, 436,
     "FckSignups：一份开源、纯浏览器、无需注册即可用的工具清单。"),
    ("coreyhaines31/marketingskills", "https://github.com/coreyhaines31/marketingskills", "JavaScript", 47529, 329,
     "面向 Claude Code 与 AI 智能体的营销技能包 marketingskills：覆盖 CRO、文案、SEO、分析与增长工程。"),
    ("aipoch/open-science", "https://github.com/aipoch/open-science", "TypeScript", 3867, 238,
     "AIPOCH 出品的开放科学工作台 open-science：开源、本地优先、模型无关，内置科研智能体、Python/R Notebook、数据连接器与可复现溯源，覆盖 macOS / Windows / Linux。"),
    ("OpenWhispr/openwhispr", "https://github.com/OpenWhispr/openwhispr", "JavaScript", 7387, 931,
     "openwhispr：语音转文字听写应用，支持本地（Nvidia Parakeet / Whisper）与云端（BYOK）模型，隐私优先、跨平台可用。"),
    ("humanlayer/skills", "https://github.com/humanlayer/skills", "TypeScript", 3158, 451,
     "HumanLayer 的 Agent Skills 合集：面向 AI 编码智能体，提供可复用的工程与研究技能。"),
    ("The-Swarm-Corporation/AutoHedge", "https://github.com/The-Swarm-Corporation/AutoHedge", "Python", 4743, 142,
     "AutoHedge：几分钟搭建你的自主对冲基金，借助群体智能与 AI 智能体自动化市场分析、风险管理与交易执行。"),
    ("Stremio/stremio-web", "https://github.com/Stremio/stremio-web", "JavaScript", 13485, 122,
     "Stremio 网页版：自由串流，聚合影视资源的一站式观看与管理平台。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI / 编码 Agent 技能与 harness 生态": ["skill", "skills", "agent", "agents", "harness", "humanizer", "hermes", "ponytail"],
    "开源编码智能体（随处运行）": ["opencode"],
    "多智能体 / 群体智能 swarm": ["swarm", "multi-player", "ruflo", "autohedge"],
    "本地推理服务": ["magnitude", "inference server"],
    "AI 语音听写 / 隐私优先": ["openwhispr", "dictation", "voice"],
    "编辑型图表 / 可视化设计": ["diagram-design", "diagram"],
    "开放科学 / AI 科研工作台": ["open-science", "open science", "scientific agents"],
    "编译器与工具链基石": ["llvm", "compiler", "toolchain"],
    "免注册开源工具清单": ["fcksignups", "no-signups"],
    "自由串流聚合": ["stremio", "freedom to stream"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v53).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "mcp",
             "skill", "skills", "rag", "trading", "foundation"]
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖编码技能框架、开源编码智能体、多智能体 swarm、本地推理接入、语音听写、开放科学工作台等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 7)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.LANG_COLORS["LLVM"] = "#C5C8CE"  # ensure LLVM language chip is colored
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
