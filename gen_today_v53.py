#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-04.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Two independent WebFetch passes returned
an identical, consistent set of 19 repos; one politically-sensitive repo
(bannedbook/fanqiang) is intentionally omitted per content policy, leaving 18.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-04"
TODAY_FMT = "2026年09月04日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("fmtlib/fmt", "https://github.com/fmtlib/fmt", "C++", 25080, 963,
     "现代 C++ 格式化库，std::format 的灵感来源，类型安全、速度快、编译期检查。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 247401, 1601,
     "真·工程师的技能合集 skills（来自 mattpocock 的 .agents 目录），开箱即用、覆盖日常工程场景。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 240840, 774,
     "会随你一起成长的智能体 hermes-agent（NousResearch 出品），主打个性化与持续进化。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 123427, 2128,
     "ponytail：让 AI 智能体像最懒的高级工程师一样思考——能不写代码就不写，少做多得。"),
    ("anthropics/skills", "https://github.com/anthropics/skills", "Python", 173651, 281,
     "Anthropic 官方 Agent Skills 公开仓库，汇集可复用的智能体技能。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 247194, 751,
     "智能体 harness 性能优化系统 ECC：为 Claude Code / Codex / Opencode / Cursor 等提供技能、直觉、记忆、安全与研究优先开发范式。"),
    ("JuliusBrussee/caveman", "https://github.com/JuliusBrussee/caveman", "Go", 103102, 543,
     "Claude Code 技能 caveman：用「穴居人」式极简表达削减 65% 的 token 消耗，省钱又高效。"),
    ("blader/humanizer", "https://github.com/blader/humanizer", "Python", 41478, 1208,
     "智能体技能 humanizer：消除文本中 AI 生成的痕迹，让文风更自然、更像人写。"),
    ("google-research/timesfm", "https://github.com/google-research/timesfm", "Python", 30700, 1618,
     "Google Research 出品的时间序列基础模型 TimesFM，预训练后开箱即用，专注时间序列预测。"),
    ("averygan/reclip", "https://github.com/averygan/reclip", "HTML", 8368, 88,
     "reclip：轻量、可自托管的媒体下载器，带清爽 Web UI，几乎可从任意网站下载视频。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 92032, 264,
     "面向 AI 编码智能体的生产级工程技能合集 agent-skills（addyosmani 出品）。"),
    ("ByteByteGoHq/system-design-101", "https://github.com/ByteByteGoHq/system-design-101", "Unknown", 88340, 171,
     "用可视化与通俗语言讲解复杂系统，助你准备系统设计面试（system-design-101）。"),
    ("magnitudedev/magnitude", "https://github.com/magnitudedev/magnitude", "TypeScript", 1950, 161,
     "开源推理服务 magnitude：按你的硬件跑最优本地模型，接入你已在用的智能体（支持 Pi、OpenCode、Hermes、Codex、Claude Code 等）。"),
    ("Imbad0202/academic-research-skills", "https://github.com/Imbad0202/academic-research-skills", "Python", 45991, 496,
     "面向 Claude Code 的学术研究技能包 academic-research-skills：覆盖 research → write → review → revise → finalize 全流程。"),
    ("Gitlawb/openclaude", "https://github.com/Gitlawb/openclaude", "TypeScript", 32344, 451,
     "开源 Claude 客户端 openclaude：随处可运行，调用任意模型与工具，是跨平台的 Claude Code 替代方案。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 16274, 1672,
     "开源、完全本地的 ElevenLabs 替代品 VoiceStudio：支持 646 种语言的语音克隆、声音设计、视频配音、听写、转写与有声书生成。"),
    ("f/prompts.chat", "https://github.com/f/prompts.chat", "HTML", 168994, 168,
     "prompts.chat（前 Awesome ChatGPT Prompts）：社区共享、发现与收藏提示词，免费开源，可自托管以保护隐私。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 281339, 462,
     "superpowers：一套行之有效的智能体技能框架与软件开发方法论。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI / 编码 Agent 技能与框架生态": ["skill", "skills", "agent", "agents", "harness", "humanizer", "ponytail", "caveman", "hermes", "superpowers", "framework"],
    "多智能体 / 推理服务接入": ["magnitude", "inference server", "agent you already use"],
    "开源 Claude / 编码客户端（随处运行）": ["openclaude"],
    "时间序列基础模型": ["timesfm", "time series", "foundation model"],
    "社区提示词与对话": ["prompts.chat", "chatgpt prompts", "chat"],
    "本地语音生成": ["voice", "voicestudio", "voice cloning"],
    "现代 C++ 格式化库": ["fmt", "formatting library"],
    "系统设计面试": ["system design", "设计面试"],
    "轻量媒体下载器": ["reclip", "media downloader"],
}


# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v52).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "skills", "rag", "trading", "foundation"]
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖编码技能框架、多智能体推理接入、时间序列基础模型、本地语音生成、提示词社区等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 4)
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
