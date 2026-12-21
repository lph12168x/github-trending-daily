#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-16.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Three independent WebFetch passes
(default / since=daily / tail-focused) all returned an identical, consistent
set of 14 repos; numbers cross-validated (pass 1 and pass 3 byte-identical).
Markdown conversion deterministically truncates at earendil-works/pi (known
WebFetch limit, same class as v54/v55/v56/v57). No politically-sensitive repos.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-16"
TODAY_FMT = "2026年09月16日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 29064, 2756,
     "阿里巴巴开源、经大规模实战验证的高效代码审查工具：确定性流水线 + LLM Agent 混合架构，行级精准评论，内置多语言规则集（NPE、线程安全、XSS、SQL 注入），兼容 OpenAI 与 Anthropic。"),
    ("JustVugg/colibri", "https://github.com/JustVugg/colibri", "C", 34048, 2026,
     "在你已有的硬件上运行前沿 MoE 模型——纯 C、零依赖、专家层从磁盘流式加载，引擎极小、模型极大。"),
    ("ever-co/ever-gauzy", "https://github.com/ever-co/ever-gauzy", "TypeScript", 6756, 634,
     "Ever® Gauzy™ 开源商业管理平台，集 ERP/CRM/HRM/ATS/PM 于一体（gauzy.co）。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 31204, 2072,
     "开源、完全本地运行的 ElevenLabs 替代方案——支持 646 种语言的语音克隆、声音设计、视频配音、听写、转录与有声书制作。"),
    ("Homebrew/BrewUI", "https://github.com/Homebrew/BrewUI", "Swift", 1501, 271,
     "Homebrew 官方 macOS 图形界面。"),
    ("melgarafael/DeskcommCRM", "https://github.com/melgarafael/DeskcommCRM", "TypeScript", 2912, 193,
     "开源 AI 销售操作系统——自托管 CRM，内置原生 AI 智能体 + WhatsApp（WAHA）；面向以聊天成交的业务，是 Kommo、Octadesk、Intercom 的开源替代，支持 MCP、多租户、LGPD。"),
    ("alphaXiv/OpenResearch", "https://github.com/alphaXiv/OpenResearch", "Rust", 3515, 531,
     "把你的编码智能体变成研究智能体（Turn your coding agents into research agents）。"),
    ("NationalSecurityAgency/ghidra", "https://github.com/NationalSecurityAgency/ghidra", "Java", 76855, 725,
     "美国国家安全局开源的软件逆向工程（SRE）框架。"),
    ("danny-avila/LibreChat", "https://github.com/danny-avila/LibreChat", "TypeScript", 43923, 254,
     "增强版 ChatGPT 克隆：支持 Agents、MCP、Skills、DeepSeek、Anthropic、AWS、OpenAI、Responses API、Azure、Groq、GPT-5、Mistral、OpenRouter、Vertex AI、Gemini、Artifacts、模型切换、消息搜索、代码解释器等，可自托管。"),
    ("pacifio/atlas", "https://github.com/pacifio/atlas", "Rust", 4692, 91,
     "面向智能体的源代码管理：同时使用多个编码智能体，在统一位置追踪并查询它们的改动。"),
    ("MG1937/ASC", "https://github.com/MG1937/ASC", "Python", 1255, 129,
     "ASC 是超高速的 Android 反编译前端，专为智能体 / 移动安全研究者设计。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 94898, 307,
     "面向 AI 编码智能体的生产级工程技能集。"),
    ("tonhowtf/omniget", "https://github.com/tonhowtf/omniget", "Rust", 13080, 258,
     "下载 Udemy/Hotmart 课程、YouTube 视频、音乐与电子书——覆盖 1800+ 站点，无需命令行；免费开源桌面应用（Windows/macOS/Linux），内置课程播放器、PDF/EPUB 阅读器与音乐库，基于 yt-dlp，文件全部保存在本地。"),
    ("earendil-works/pi", "https://github.com/earendil-works/pi", "TypeScript", 105864, 458,
     "AI 智能体工具包：统一 LLM API、智能体循环、TUI、编码智能体 CLI。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "开源 AI 代码审查": ["open-code-review", "code review", "代码审查", "llm agent"],
    "本地硬件 MoE 模型推理": ["colibri", "moe", "纯 c", "硬件"],
    "本地语音 / 配音工作室": ["voicestudio", "voice cloning", "语音克隆", "配音", "elevenlabs"],
    "AI 销售 OS / 自托管 CRM": ["deskcommcrm", "crm", "whatsapp", "销售"],
    "编码智能体 → 研究智能体": ["openresearch", "research agent", "研究智能体"],
    "开源软件逆向工程": ["ghidra", "reverse engineering", "逆向工程"],
    "自托管 AI 聊天平台": ["librechat", "chatgpt", "chat", "自托管"],
    "智能体源代码管理": ["pacifio/atlas", "source control", "编码智能体", "coding agent"],
    "Android 反编译 / 移动安全": ["mg1937/asc", "android decompiler", "反编译", "mobile"],
    "AI 编码智能体技能集": ["agent-skills", "engineering skills", "技能"],
    "跨站下载 / 媒体工具": ["omniget", "download", "下载", "yt-dlp"],
    "AI 智能体工具包": ["earendil-works/pi", "agent toolkit", "agent loop", "llm api"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v60).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "mcp",
             "skill", "skills", "rag", "model", "voice", "research", "decompiler"]
_CJK_KW = ["智能体", "大模型", "模型", "智能", "语音", "研究", "安全", "审查", "逆向"]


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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖开源 AI 代码审查、本地 MoE 模型推理、本地语音工作室、AI 销售 OS、编码智能体转研究智能体、自托管 AI 聊天平台、智能体源码管理、Android 反编译、AI 编码技能集、智能体工具包等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 16)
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
