#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-13.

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

TODAY_STR = "2026-08-13"
TODAY_FMT = "2026年08月13日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 10549, 2855,
     "为 Claude Code 准备的 29 种编辑型图表类型，纯 HTML + SVG 实现，无阴影、拒绝 Mermaid 式套话。"),
    ("macro-inc/macro", "https://github.com/macro-inc/macro", "Rust", 1833, 227,
     "Macro 是面向团队的统一工作空间：邮件、聊天、文档、任务、智能体、通话与 CRM，通过共享 AI 记忆以 @ 链接方式串联在一起。"),
    ("semantica-agi/semantica", "https://github.com/semantica-agi/semantica", "Python", 5733, 845,
     "面向「有上下文、可问责」AI 系统的图原生（Graph-Native）基础设施。"),
    ("stablyai/orca", "https://github.com/stablyai/orca", "TypeScript", 43911, 1235,
     "Orca 是面向并行智能体集群的 ADE（智能体开发环境）：用自有订阅运行任意编码智能体，覆盖桌面、移动端与 VPS。"),
    ("msitarzewski/agency-agents", "https://github.com/msitarzewski/agency-agents", "Shell", 144587, 1873,
     "触手可及的「完整 AI 代理公司」：从前端能手到社区运营，每个智能体都是具备个性、流程与成熟交付物的专家。"),
    ("shiyu-coder/Kronos", "https://github.com/shiyu-coder/Kronos", "Python", 36943, 266,
     "Kronos：面向金融市场「语言」的基础模型（Foundation Model）。"),
    ("NanmiCoder/MediaCrawler", "https://github.com/NanmiCoder/MediaCrawler", "Python", 61983, 215,
     "小红书笔记 / 抖音视频 / 快手视频 / B 站视频 / 微博帖子 / 百度贴吧 / 知乎问答文章及评论的多平台爬虫工具（中国项目）。"),
    ("hugohe3/ppt-master", "https://github.com/hugohe3/ppt-master", "Python", 45609, 476,
     "让 AI 把文档或主题直接变成真实的原生 PowerPoint 演示文稿：原生图形、转场与动画，按需生成数据图表与表格，从演讲者备注生成语音旁白，并支持自定义 .pptx 模板（by Hugo He）。"),
    ("infiniflow/ragflow", "https://github.com/infiniflow/ragflow", "Go", 87563, 139,
     "RAGFlow 是领先的开源检索增强生成（RAG）引擎，将前沿 RAG 与智能体能力融合，为 LLM 打造更优质的上下文层。"),
    ("paperclipai/paperclip", "https://github.com/paperclipai/paperclip", "TypeScript", 77747, 571,
     "职场中人人都在使用的开源智能体（Agent）管理应用。"),
    ("NVIDIA-NeMo/Switchyard", "https://github.com/NVIDIA-NeMo/Switchyard", "Rust", 831, 421,
     "NVIDIA NeMo 出品的 Switchyard（Rust 项目，页面未提供完整简介），面向智能体推理与编排场景。"),
    ("ZuodaoTech/everyone-can-use-english", "https://github.com/ZuodaoTech/everyone-can-use-english", "TypeScript", 36096, 86,
     "《人人都能用英语》——一套开源英语学习教程合集（中国开发者项目）。"),
    ("smicallef/spiderfoot", "https://github.com/smicallef/spiderfoot", "Python", 20354, 74,
     "SpiderFoot：自动化开源情报（OSINT）收集，用于威胁情报与攻击面测绘。"),
    ("localsend/localsend", "https://github.com/localsend/localsend", "Dart", 87821, 213,
     "LocalSend：开源的跨平台 AirDrop 替代品，支持本地设备间文件互传。"),
    ("Lightricks/LTX-2", "https://github.com/Lightricks/LTX-2", "Python", 8714, 65,
     "Lightricks LTX-2 音视频生成模型的官方 Python 推理与 LoRA 训练工具包。"),
    ("embabel/embabel-agent", "https://github.com/embabel/embabel-agent", "Kotlin", 4226, 40,
     "Embabel：面向 JVM 的智能体框架（发音 Em-BAY-bel）。"),
    ("cactus-compute/needle", "https://github.com/cactus-compute/needle", "Python", 4245, 315,
     "needle：面向微型设备的 14MB 基础模型，可用于手机、可穿戴设备、智能家居与机器人。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 代理机构与集群生态": ["agency", "代理公司", "agents at work", "fleet of parallel agents",
                           "agency-agents", "orca", "paperclip", "manage agents"],
    "图原生 AI 基础设施": ["graph-native", "图原生", "accountable ai", "context and accountable", "semantica"],
    "智能体框架（JVM）": ["agent framework for the jvm", "embabel", "jvm", "智能体框架"],
    "金融基础模型": ["foundation model", "financial markets", "金融", "kronos"],
    "AI 图表设计规范": ["diagram", "图表", "claude code", "mermaid", "diagram-design"],
    "大模型文档转 PPT": ["powerpoint", "ppt", "ppt-master", "演示文稿", "原生 powerpoint"],
    "开源 RAG 引擎": ["rag engine", "rag", "ragflow", "retrieval-augmented", "智能体能力"],
    "中文社媒数据采集": ["爬虫", "小红书", "抖音", "mediacrawler"],
    "端侧微型基础模型": ["foundation model for tiny", "14mb", "tiny devices", "needle", "微型设备"],
    "音视频生成模型": ["audio–video generative", "ltx-2", "音视频生成", "lora trainer"],
    "统一 AI 团队工作空间": ["unified workspace", "shared ai memory", "macro", "工作空间", "crm"],
    "威胁情报 OSINT": ["osint", "threat intelligence", "攻击面", "spiderfoot"],
    "跨平台文件互传": ["airdrop", "cross-platform alternative", "localsend", "文件互传"],
    "开源英语学习教程": ["人人都能用英语", "everyone can use english", "英语学习"],
    "NVIDIA NeMo 推理框架": ["nvidia", "switchyard", "nemo"],
}


# Stricter AI matcher: the base version uses bare substring matching, so latin
# keywords like "ai" leak into unrelated names (e.g. "harveyai" contains "ai",
# "authentik" contains "ai"). Latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (no word boundaries in Chinese).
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
    base.TODAY = date(2026, 8, 13)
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
