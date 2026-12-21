#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-09 (v75).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
The plain-DNS route worked this time (no IP fallback needed):
curl rc=0, 562,199 bytes, document ends with </html>, contains exactly
9 `<article class="Box-row">` articles -> today's trending list is 9 repos
(not a truncation).

Freshness verified (lesson from 2026-09-23): trending_raw.html / trending.json
were deleted BEFORE the fetch; `stat` afterwards gave mtime 12:31:23 while the
pre-fetch wall clock was 12:31:13 (fetch finished after start).

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 9 repos in the SAME order with IDENTICAL "stars today" values
(4,669 / 1,160 / 7,738 / 1,774 / 670 / 279 / 392 / 2,103 / 393). Total stars
drift by a handful of units between the two views (live counter); this report
uses the curl values.

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool on
today's list -- all 9 repos are reported, nothing dropped. boykopovar/AnyPS5
was reviewed in the 2026-10-08 run: it is a technical relinker that ports PS5
executables to native Linux/Windows, i.e. reverse-engineering / homebrew
porting, not a circumvention tool.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
  * storytold/artcraft -- README: "IDE for interactive AI image and video
    creation"; GitHub topics: ai, aivideo, imagegeneration -> AI, counted.
  * cathrynlavery/diagram-design -- a diagram-design skill for Claude Code /
    Codex / Copilot / Droid / Pi -> agentic tooling, counted.
  * mattpocock/skills -- coding-agent skill set -> counted.
  * anthropics/knowledge-work-plugins -- Claude Cowork / Claude Code plugins.
  * morluto/rea, thedotmack/claude-mem -> counted.
Non-AI: boykopovar/AnyPS5 (PS5 relinker), EpicGames/raddebugger (debugger),
liquidslr/system-design-notes (book notes).  6/9 AI-related.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-09"
TODAY_FMT = "2026年10月09日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("boykopovar/AnyPS5", "https://github.com/boykopovar/AnyPS5", "C++", 16482, 4669,
     "AnyPS5：把 PS5 可执行文件自动移植到 Linux 与 Windows 的工具。核心是一个 relinker——直接把可执行文件转换成目标平台的原生格式，并配套实现可动态链接的 PS5 系统 prx 库，因此完全不依赖模拟器、也不需要额外的运行时进程；图形链路上，着色器重编译器把 PS5 着色器翻译成 SPIR-V、交由 Vulkan 执行。项目声明已在本机以稳定 60fps 跑通一款 2D 平台游戏。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 46673, 1160,
     "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 42 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"),
    ("morluto/rea", "https://github.com/morluto/rea", "TypeScript", 29352, 7738,
     "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，把智能体接到分析原生二进制、JavaScript / Electron 应用、.NET 程序集与网站的工具链上，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都要附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 281344, 1774,
     "mattpocock/skills：面向「真正的工程师」的编码智能体技能集，直接取自作者本人的 .agents 目录——把资深工程师的工作习惯沉淀成可复用、可移植的智能体技能。"),
    ("thedotmack/claude-mem", "https://github.com/thedotmack/claude-mem", "TypeScript", 98625, 670,
     "claude-mem：为「每一个」智能体提供跨会话的持久上下文——记录智能体在会话中的全部动作，用 AI 压缩成记忆，再把相关上下文注入到后续会话中。兼容 Claude Code、OpenClaw、Codex、Gemini、Hermes、Copilot、OpenCode 等。"),
    ("EpicGames/raddebugger", "https://github.com/EpicGames/raddebugger", "C", 8159, 279,
     "RAD Debugger（Epic Games）：原生、用户态、多进程的图形化调试器，目前处于 Alpha 阶段，先支持本机 Windows x64 + PDB 调试，后续将扩展到 Linux 与 DWARF 调试信息；配套还在推进自研的 RAD Debug Info（RDI）格式与 RAD 链接器。"),
    ("anthropics/knowledge-work-plugins", "https://github.com/anthropics/knowledge-work-plugins", "Python", 27751, 392,
     "Anthropic 官方开源的知识工作者插件集，为 Claude Cowork 打造（同时兼容 Claude Code）。每个插件把某一职能所需的「技能 + 连接器 + 斜杠命令 + 子智能体」打包在一起，开箱即用，更可按公司自己的工具、术语与流程改写。本次开源 11 个插件，覆盖生产力、销售、客户支持、产品管理、市场营销、法务、财务、数据、企业搜索、生物医药研究与插件管理本身；连接器横跨 Slack、Notion、Jira、HubSpot、Figma、Snowflake、Databricks、Microsoft 365 等。Apache-2.0。"),
    ("storytold/artcraft", "https://github.com/storytold/artcraft", "Rust", 8501, 2103,
     "ArtCraft：自称「艺术家的 IDE」，面向交互式 AI 图像与视频创作，主张「先搭场景，再生成」。在 2D 画布上做图层合成与蒙版重绘、在 3D 场景里布景打机位，把提示词变成可精确复现的「crafting」：文生图、提示词图像编辑（Nano Banana Pro、GPT Image 等）、图生 3D 网格、角色姿态与身份迁移、背景移除、图生视频，并允许在工作流内自由选择图像 / 视频模型。Rust 实现，提供桌面端下载与开源构建。"),
    ("liquidslr/system-design-notes", "https://github.com/liquidslr/system-design-notes", "—", 24808, 393,
     "《System Design Interview – An Insider's Guide》（Alex Xu，第 1、2 卷）的读书笔记，按章节整理成仓库：从「从零扩展到百万用户」「容量估算」「系统设计面试框架」等方法论，到限流器、一致性哈希、键值存储、分布式唯一 ID、URL 短链、网页爬虫、通知系统、News Feed、聊天系统、搜索自动补全、YouTube、Google Drive、Google Maps、分布式消息队列、指标监控告警、广告点击聚合、酒店预订、分布式邮件、S3 式对象存储等 24+ 个经典系统设计题的拆解。作者声明笔记仍在持续补充中。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体驱动的逆向工程（统一 MCP 服务）": ["reverse engineer", "逆向工程"],
    "编码智能体「技能集」生态": ["技能集"],
    "面向多个编码智能体的示意图设计": ["diagram-design", "示意图设计"],
    "智能体跨会话持久记忆": ["claude-mem", "跨会话", "持久上下文"],
    "知识工作者智能体插件（Claude Cowork）": ["cowork", "知识工作者"],
    "AI 图像 / 视频创作工作台": ["artcraft", "artists"],
    "非 AI：PS5 可执行文件移植工具": ["anyps5", "ps5"],
    "非 AI：原生图形化调试器": ["raddebugger", "调试器"],
    "非 AI：系统设计面试读书笔记": ["system design", "system desgin", "系统设计", "读书笔记"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"morluto/rea", "storytold/artcraft", "mattpocock/skills",
            "cathrynlavery/diagram-design", "thedotmack/claude-mem",
            "anthropics/knowledge-work-plugins"}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    max_cnt = max(lang_stats.values())
    top_langs = sorted([l for l, c in lang_stats.items() if c == max_cnt])
    total_today = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[0]

    if top[0] == rank1[0]:
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，是本轮唯一突破七千的涨幅冠军；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}，今日第二）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序——rea 在原始榜单中仅列第 3 位。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])}），是今日主力语言；其余 7 个席位由 C++、HTML、Shell、C、Python、Rust 与「无语言」项目各占其一。</li>')

    ins.append(f'<li><b>三强合计约占七成半增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单，<b>三者均突破两千 Stars</b>；合计占今日总增量（+{total_today:,}）的 <b>{int((top[4]+second[4]+third[4])/total_today*100)}%</b>。</li>')

    ins.append(f'<li><b>热度显著回升</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，较上一期（10-08，+15,294）明显走高，也是本自动化自 9-11（+21,528）以来录得的最高单日增量；榜单规模为 {len(repos)} 个（较上期 13 个收窄，但头部涨幅更集中）。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 生态继续主导榜单</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{ai_names}），覆盖智能体逆向工程、编码智能体技能集、跨会话持久记忆、知识工作者插件与 AI 图像 / 视频创作等方向；非 AI 项目 {len(repos)-len(ai)} 个（{non_ai}），分属 PS5 移植工具、原生调试器与系统设计读书笔记。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 9)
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
