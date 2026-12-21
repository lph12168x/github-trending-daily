#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-14.

Direct egress to github.com is blocked in the sandbox, so data was fetched via
two independent WebFetch calls that returned an identical, consistent set of 17
repos. Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-14"
TODAY_FMT = "2026年08月14日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 14570, 4475,
     "为 Claude Code 准备的 29 种编辑型图表类型，纯 HTML + SVG 实现，无阴影、拒绝 Mermaid 式套话。"),
    ("semantica-agi/semantica", "https://github.com/semantica-agi/semantica", "Python", 6675, 713,
     "面向「有上下文、可问责」AI 系统的图原生（Graph-Native）基础设施。"),
    ("anthropics/skills", "https://github.com/anthropics/skills", "Python", 169028, 312,
     "Anthropic 官方出品的 Agent Skills（智能体技能）公开仓库，集中发布可复用的智能体技能。"),
    ("cactus-compute/needle", "https://github.com/cactus-compute/needle", "Python", 4959, 769,
     "needle：面向微型设备的 14MB 基础模型，可用于手机、可穿戴设备、智能家居与机器人。"),
    ("altic-dev/FluidVoice", "https://github.com/altic-dev/FluidVoice", "Swift", 9856, 76,
     "FluidVoice：速度最快、且唯一的 macOS 原生听写 App，搭载端侧语音识别（STT）与自训练 AI 增强模型，是 Wispr Flow 的本地替代方案（Windows / iOS 候补名单已开放）。"),
    ("unslothai/unsloth", "https://github.com/unslothai/unsloth", "Python", 71063, 328,
     "Unsloth 本地 UI：运行并训练 LLM 与扩散模型，涵盖 Qwen3.8、Kimi K3、MiniMax-H3、Gemma 4、DeepSeek-V4、FLUX 等。"),
    ("macro-inc/macro", "https://github.com/macro-inc/macro", "Rust", 2606, 1239,
     "Macro 是面向团队的统一工作空间：邮件、聊天、文档、任务、智能体、通话与 CRM，通过共享 AI 记忆以 @ 链接方式串联在一起。"),
    ("megadose/holehe", "https://github.com/megadose/holehe", "Python", 12426, 195,
     "holehe：通过「忘记密码」功能检测某个邮箱是否在 Twitter、Instagram 等站点注册过，并拉取相关信息，常用于 OSINT 与账户安全自查。"),
    ("smicallef/spiderfoot", "https://github.com/smicallef/spiderfoot", "Python", 20677, 283,
     "SpiderFoot：自动化开源情报（OSINT）收集，用于威胁情报与攻击面测绘。"),
    ("NVIDIA-NeMo/Switchyard", "https://github.com/NVIDIA-NeMo/Switchyard", "Rust", 1219, 408,
     "NVIDIA NeMo 出品的 Switchyard（Rust 项目）：让 LLM 应用在模型与供应商之间路由流量，同时保留原生 OpenAI / Anthropic API 兼容性，便于灵活选型、基准测试与成本/性能优化。"),
    ("holaboss-ai/holaOS", "https://github.com/holaboss-ai/holaOS", "TypeScript", 6602, 241,
     "holaOS：开源的「全能 AI 智能体工作空间」，可在你的工具（100+ 集成 + MCP）、应用、浏览器与文件上运行任意智能体（Claude Code、Codex 等），共享记忆，内置模型或自带密钥（BYOK）。"),
    ("kepano/obsidian-skills", "https://github.com/kepano/obsidian-skills", "Unknown", 45757, 292,
     "obsidian-skills：面向 Obsidian 的 Agent 技能库，教你的智能体使用 Obsidian CLI 与 Markdown、Bases、JSON Canvas 等开放格式。"),
    ("3b1b/manim", "https://github.com/3b1b/manim", "Python", 90862, 176,
     "manim：用于制作讲解型数学动画的视频引擎（3Blue1Brown 出品）。"),
    ("msitarzewski/agency-agents", "https://github.com/msitarzewski/agency-agents", "Shell", 145189, 778,
     "触手可及的「完整 AI 代理公司」：从前端能手到社区运营，从灵感注入到现实校验，每个智能体都是具备个性、流程与成熟交付物的专家。"),
    ("Lightricks/LTX-2", "https://github.com/Lightricks/LTX-2", "Python", 8916, 205,
     "Lightricks LTX-2 音视频生成模型的官方 Python 推理与 LoRA 训练工具包。"),
    ("lightningpixel/modly", "https://github.com/lightningpixel/modly", "TypeScript", 5416, 118,
     "modly：用本地 AI 从图片生成 3D 模型的桌面 App，完全运行在你的 GPU 上。"),
    ("infiniflow/ragflow", "https://github.com/infiniflow/ragflow", "Go", 88019, 465,
     "RAGFlow 是领先的开源检索增强生成（RAG）引擎，将前沿 RAG 与智能体能力融合，为 LLM 打造更优质的上下文层。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "Anthropic 官方 Agent 技能库": ["anthropics", "agent skills", "obsidian-skills", "obsidian"],
    "AI 代理机构与集群生态": ["agency", "agency-agents", "complete ai agency", "代理公司"],
    "统一 AI 工作空间（团队 / 智能体）": ["unified workspace", "ai agent workspace", "shared ai memory",
                                "macro-inc", "holaboss", "工作空间"],
    "端侧微型基础模型": ["14mb foundation model", "tiny devices", "needle", "微型设备", "基础模型"],
    "端侧语音 AI 增强": ["dictation", "on-device stt", "fluidvoice", "听写", "端侧"],
    "本地大模型训练与推理 UI": ["run and train llms", "diffusion models", "unsloth", "本地 ui", "扩散模型"],
    "开源 RAG 引擎": ["rag engine", "ragflow", "retrieval-augmented", "rag"],
    "音视频生成模型": ["audio–video generative", "ltx-2", "音视频生成", "lora trainer", "生成模型"],
    "本地 AI 3D 建模": ["3d models from images", "generate 3d", "modly", "3d 模型", "本地 ai"],
    "图原生 AI 基础设施": ["graph-native", "图原生", "accountable ai", "semantica"],
    "威胁情报与账户安全 OSINT": ["osint", "threat intelligence", "攻击面", "spiderfoot", "holehe", "忘记密码", "情报"],
    "数学动画引擎": ["animation engine", "math videos", "manim", "动画引擎", "数学动画"],
    "NVIDIA NeMo 多模型路由": ["switchyard", "route traffic across models", "nvidia-nemo", "模型与供应商"],
}


# Stricter AI matcher: the base version uses bare substring matching, so latin
# keywords like "ai" leak into unrelated names. Latin keywords require ASCII-letter
# boundaries; CJK keywords stay as plain substring checks.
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
    base.TODAY = date(2026, 8, 14)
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
