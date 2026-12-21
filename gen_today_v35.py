#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-11.

Direct egress to github.com is blocked in the sandbox (SSL UNEXPECTED_EOF),
so data was fetched via two independent WebFetch calls that returned an
identical, consistent set of 16 repos. Reuses the polished light/dark HTML +
MD + index generation engine from gen_today_v26 by overriding its module
globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-11"
TODAY_FMT = "2026年08月11日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("semantica-agi/semantica", "https://github.com/semantica-agi/semantica", "Python", 4098, 970,
     "面向上下文与可问责 AI 系统的图原生（Graph-Native）基础设施。"),
    ("msitarzewski/agency-agents", "https://github.com/msitarzewski/agency-agents", "Shell", 141828, 1349,
     "触手可及的「完整 AI 代理公司」：从前端能手到社区运营，每个智能体都是具备个性、流程与成熟交付物的专家。"),
    ("NanmiCoder/MediaCrawler", "https://github.com/NanmiCoder/MediaCrawler", "Python", 61012, 259,
     "小红书 / 抖音 / 快手 / B站 / 微博 / 贴吧 / 知乎多平台社媒数据采集爬虫（中国项目）。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 85741, 659,
     "addyosmani 出品、面向 AI 编码智能体的生产级工程技能库。"),
    ("paperclipai/paperclip", "https://github.com/paperclipai/paperclip", "TypeScript", 76481, 198,
     "职场中人人都在使用的开源智能体（Agent）管理应用。"),
    ("PrimeIntellect-ai/prime-agent", "https://github.com/PrimeIntellect-ai/prime-agent", "TypeScript", 13064, 2642,
     "Prime Intellect 出品的自我进化 RLM（推理语言模型）智能体：面向编码工作流与长时自主任务。"),
    ("LadybirdBrowser/ladybird", "https://github.com/LadybirdBrowser/ladybird", "C++", 65254, 56,
     "真正独立（Truly independent）的 Web 浏览器引擎。"),
    ("ruvnet/RuView", "https://github.com/ruvnet/RuView", "Rust", 89368, 154,
     "RuView 将普通 WiFi 信号转化为实时空间智能、生命体征监测与存在感知——无需一帧视频。"),
    ("danielmiessler/LifeOS", "https://github.com/danielmiessler/LifeOS", "TypeScript", 17908, 315,
     "通用爬山（Hill-climbing）式 AI 框架，帮你从「当前状态」走向生活与工作的「理想状态」。"),
    ("firecrawl/firecrawl", "https://github.com/firecrawl/firecrawl", "TypeScript", 165073, 835,
     "用于大规模搜索、抓取并与网页交互的上下文（Context）API，是 LLM 智能体的数据入口。"),
    ("TauricResearch/TradingAgents", "https://github.com/TauricResearch/TradingAgents", "Python", 97217, 177,
     "TradingAgents：基于多智能体 LLM 的金融交易框架。"),
    ("google-deepmind/weathernext", "https://github.com/google-deepmind/weathernext", "Python", 7352, 325,
     "Google DeepMind 出品的次季节到两周尺度天气预报基础模型。"),
    ("vitali87/code-graph-rag", "https://github.com/vitali87/code-graph-rag", "Python", 3532, 682,
     "面向单体仓库（monorepo）的终极 RAG：借助 AI 与知识图谱查询、理解并编辑多语言代码库。"),
    ("pingdotgg/t3code", "https://github.com/pingdotgg/t3code", "TypeScript", 18030, 389,
     "T3 团队（Theo）打造的开源 AI 编码环境 / 全栈应用脚手架。"),
    ("Comfy-Org/ComfyUI", "https://github.com/Comfy-Org/ComfyUI", "Python", 126320, 922,
     "功能最强大、模块化程度最高的扩散模型图形化界面（GUI）/API/后端，基于节点图工作流。"),
    ("opa334/Dopamine", "https://github.com/opa334/Dopamine", "C", 6021, 111,
     "Dopamine 是面向 iOS 15 至 26(.0.1) 的半非绑定（semi-untethered）越狱工具。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "图原生 AI 基础设施": ["graph-native", "图原生", "accountable ai", "context and accountable"],
    "AI 代理机构生态": ["agency", "代理公司", "代理", "agency-agents"],
    "AI 编码智能体技能库": ["agent-skills", "skills", "工程技能库", "coding agents"],
    "职场智能体管理": ["manage agents", "智能体管理", "paperclip"],
    "自我进化 RLM 推理智能体": ["rlm", "推理语言模型", "自我进化", "self-improving"],
    "空间智能与 WiFi 感知": ["spatial intelligence", "空间智能", "wifi", "vital sign", "presence detection"],
    "通用 AI 自我提升框架": ["hill-climbing", "hill climbing", "ai harness", "理想状态"],
    "Web 抓取与上下文 API": ["context api", "scrape", "firecrawl"],
    "多智能体 LLM 金融交易": ["trading", "llm", "tradingagents", "金融交易", "multi-agents"],
    "天气预报基础模型": ["weather", "天气", "forecast", "weathernext"],
    "代码图谱 RAG": ["rag", "知识图谱", "monorepo", "代码库", "code-graph"],
    "开源 AI 编码环境": ["ai 编码", "coding env", "t3code", "全栈应用脚手架"],
    "扩散模型与 AI 创意工作流": ["diffusion", "扩散模型", "gui", "comfyui"],
    "中文社媒数据采集": ["爬虫", "mediacrawler", "社媒", "crawler"],
    "独立浏览器引擎": ["browser", "ladybird", "浏览器"],
    "iOS 越狱工具": ["jailbreak", "越狱", "dopamine"],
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
    base.TODAY = date(2026, 8, 11)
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
