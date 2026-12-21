#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-13 (v79).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
Plain-DNS route SUCCEEDED on the first try (rc=0, **562,865 bytes**, document
ends with `</html>`, contains exactly **9** `<article class="Box-row">`
articles) -> today's trending list is 9 repos (not a truncation). NOTE:
direct-connect availability varies by time of day, so never assume either way.

Freshness verified (lesson from 2026-09-23): trending_raw.html / trending.json
were deleted BEFORE the fetch; the saved file's mtime is 2026-10-13 12:31:19,
after the 12:31:07 pre-fetch wall clock, so it is provably this run's output.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 9 repos in the SAME order with IDENTICAL "stars today" values
(45,327 / 1,895 / 246 / 4,095 / 157 / 2,081 / 879 / 97 / 626). Total = +55,403
in BOTH views. Cumulative totals drift slightly between the two views (live
counter); report uses curl values.

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool on
today's list -- all 9 repos are reported, nothing dropped.
New face `Alishahryar1/free-claude-code` was README-checked: it is a
model-router for coding-agent harnesses that aggregates **ToS-friendly
providers** (61 providers, removes integrations that stop being allowed) --
NOT a VPN / proxy / access-evasion tool -> included.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (8/9):
  * morluto/rea            -- agent-driven reverse-engineering platform (MCP).
  * mksglu/context-mode    -- context-window optimization MCP server for AI
                              coding agents (sandboxed tool output, session
                              memory, routing across 17 platforms).
  * storytold/artcraft      -- AI image / video crafting engine (Rust).
  * open-webui/open-webui   -- self-hosted AI chat interface (Ollama / OpenAI
                              API front-end); an AI product, not a framework.
  * cathrynlavery/diagram-design -- Claude Code / Codex / Copilot skill.
  * lyogavin/airllm         -- low-VRAM LLM inference (layer-wise loading).
  * microsoft/BitNet        -- official 1-bit LLM inference framework;
                              LLM-specific (unlike the general tensor
                              framework PyTorch which stays outside the count).
  * Alishahryar1/free-claude-code -- model router / provider aggregator for 11
                              coding-agent harnesses (agent ecosystem).
Non-AI (1/9):
  * bilawalsidhu/gods-eye-view -- browser spy-satellite simulator (3D globe,
    real open spatial data); graphics/visualisation, NOT counted as AI.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-13"
TODAY_FMT = "2026年10月13日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("morluto/rea", "https://github.com/morluto/rea", "TypeScript", 167725, 45327,
     "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——覆盖原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"),
    ("storytold/artcraft", "https://github.com/storytold/artcraft", "Rust", 22677, 4095,
     "ArtCraft：自称「艺术家的 IDE」，面向交互式 AI 图像与视频创作，主张「先搭场景，再生成」。在 2D 画布上做图层合成与蒙版重绘、在 3D 场景里布景打机位，把提示词变成可精确复现的「crafting」：文生图、提示词图像编辑（Nano Banana Pro、GPT Image 等）、图生 3D 网格、角色姿态与身份迁移、背景移除、图生视频，并允许在工作流内自由选择图像 / 视频模型。Rust 实现，提供桌面端下载与开源构建。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 52910, 2081,
     "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 44 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"),
    ("bilawalsidhu/gods-eye-view", "https://github.com/bilawalsidhu/gods-eye-view", "JavaScript", 53974, 1895,
     "gods-eye-view（上帝视角）：运行在浏览器里的「间谍卫星模拟器」，但数据是真的——在逼真的三维地球上做实时开源空间情报。项目把公开卫星轨道与遥感数据接进可自由漫游的 3D 场景，让读者直观看到「卫星此刻在看哪里」，对图形 / 可视化方向的读者直接可参考。"),
    ("lyogavin/airllm", "https://github.com/lyogavin/airllm", "Jupyter Notebook", 37671, 879,
     "AirLLM：用单张 4GB 显存 GPU 跑 70B 大模型的推理方案。核心思路是分层流式加载——把一个上百 GB 的模型按层切分，推理时逐层载入显存、算完即释放，从而把显存占用从「装下整个模型」降到「装下最大的一层」，无需量化、无需多卡即可在消费级硬件上完成大模型推理。"),
    ("Alishahryar1/free-claude-code", "https://github.com/Alishahryar1/free-claude-code", "Python", 59357, 626,
     "Free Claude Code（FCC）：把 Claude Code、Codex、VSCode、Pi、OpenCode 等 11 种编码智能体（harness）接到统一的模型目录上——聚合 61 家「符合服务条款」的免费 / 付费 / 订阅 / 本地模型提供商，每月 1.3B+ 免费 token；同一会话内可自由切换提供商与模型，提供商故障时自动 fallback 到下一个已配置模型而无需重开会话；支持浏览器原生 Code 会话、终端 / 桌面 / IDE / 手机多端接入与本地 Whisper 语音输入。项目强调遵守各提供商 ToS（不再被允许的集成即移除），AGPL-3.0 许可。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "TypeScript", 27451, 246,
     "Context Mode：面向 AI 编码智能体的上下文窗口优化 MCP 服务。每次 MCP 工具调用的原始返回（一个 Playwright 快照 56 KB、20 个 GitHub issue 59 KB）会把上下文窗口迅速吃满，压缩对话时智能体又会忘记正在编辑的文件与进行中的任务。Context Mode 用沙箱工具把原始数据挡在上下文之外（实测 315 KB 压到 5.4 KB、缩减 98%），跨会话持久化任务记忆，并通过 MCP + hooks 在 17 个平台上强制路由。曾登 Hacker News 第一（570+ 分）。"),
    ("open-webui/open-webui", "https://github.com/open-webui/open-webui", "Python", 155205, 157,
     "Open WebUI：用户友好的自托管 AI 界面，支持 Ollama、OpenAI API 等多种后端——本地大模型生态中最流行的 Web 前端之一，提供类 ChatGPT 的对话体验、多模型管理与丰富的扩展能力。"),
    ("microsoft/BitNet", "https://github.com/microsoft/BitNet", "C++", 40968, 97,
     "BitNet：微软官方的 1-bit 大模型（BitNet b1.58）推理框架。围绕 1-bit / 1.58-bit 量化大模型构建的原生推理实现，让大模型以极低的计算与内存开销在普通硬件上运行，是大模型端侧 / 低成本推理方向的代表性官方实现。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体驱动的逆向工程（统一 MCP 服务）": ["reverse engineer", "逆向工程"],
    "编码智能体的上下文窗口优化（MCP 服务）": ["context-mode", "上下文窗口"],
    "编码智能体的多模型路由与免费额度聚合": ["free-claude-code", "11 种编码智能体"],
    "AI 图像 / 视频创作工作台": ["artcraft", "crafting engine"],
    "面向多个编码智能体的示意图设计": ["diagram-design", "示意图设计"],
    "低显存大模型推理（分层流式加载）": ["airllm", "70b inference"],
    "1-bit 大模型官方推理框架": ["bitnet", "1-bit"],
    "自托管 AI 对话界面": ["open-webui", "自托管 ai 界面"],
    "浏览器端空间情报与三维可视化": ["spy satellite", "3d globe", "上帝视角"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"morluto/rea", "mksglu/context-mode", "storytold/artcraft",
            "open-webui/open-webui", "cathrynlavery/diagram-design",
            "lyogavin/airllm", "microsoft/BitNet", "Alishahryar1/free-claude-code"}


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
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，是本轮唯一突破一万的涨幅冠军（GitHub 原始榜单首位与其一致）。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，是本轮唯一突破一万的涨幅冠军；GitHub 原始榜单首位同为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    # language distribution
    other = sorted([l for l in lang_stats if l not in top_langs and l != "—"])
    if len(top_langs) > 1:
        lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])}），是今日主力语言；其余席位由 {"、".join(other)} 与「无语言」项目占据。</li>')
    lang_line = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    if max_cnt == 1:
        ins.append(f'<li><b>今日榜单覆盖 {len(lang_stats)} 种语言、分布为近期最均衡的一次</b>：{lang_line}——{len(repos)} 个席位分散在 {len(lang_stats)} 种语言上，<b>没有任何语言占据两席以上</b>，罕见的「一语言一席」格局。</li>')
    else:
        ins.append(f'<li><b>今日榜单覆盖 {len(lang_stats)} 种语言</b>：{lang_line}；其中 {"、".join(top_langs)} 各占 {max_cnt} 席并列最多。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单；合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>，集中度极高。</li>')

    rea_pct = int(round(top[4] / total_today * 100))
    ins.append(f'<li><b>热度刷新本自动化历史纪录</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，打破 10-12 刚创下的历史最高单日增量纪录（+35,806），也远高于 10-10（+29,714）。榜单规模 {len(repos)} 个（上期 8 个），增量高度向头部集中：仅 {top[0].split("/")[-1]} 一个项目就贡献 +{top[4]:,}，占总增量的 <b>{rea_pct}%</b>。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(ai)}/{len(repos)}</b>：明确计入 AI 的是 {ai_names}，覆盖智能体驱动的逆向工程、编码智能体上下文优化、AI 图像 / 视频创作、自托管 AI 界面、编码智能体示意图技能、低显存大模型推理、1-bit 大模型推理与编码智能体多模型路由。唯一不计入的是 gods-eye-view（浏览器三维空间情报，图形 / 可视化方向）。判定口径：BitNet 是 LLM 专用推理框架故计入（区别于通用张量框架 PyTorch 的既有不计入口径）；free-claude-code 本体即编码智能体的模型路由生态，计入 Agent 生态（本行已明示名单，读者可自行复算）。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 13)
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
