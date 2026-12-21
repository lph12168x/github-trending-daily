#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-12 (v78, midday refresh).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
This is a SAME-DAY re-trigger (the 09:24 run produced v77, commit c169ff8).
Plain-DNS route SUCCEEDED this time (rc=0, **554,167 bytes**, document ends
with `</html>`, contains exactly **8** `<article class="Box-row">` articles)
-> today's trending list is 8 repos (not a truncation). NOTE: earlier today the
plain-DNS route failed and v77 had to fall back to `--resolve 140.82.113.3`;
direct-connect availability varies by time of day, so never assume either way.

Freshness verified (lesson from 2026-09-23): trending_raw.html / trending.json
were deleted BEFORE the fetch; the saved file's mtime is 2026-10-12 12:31,
after the 12:31 pre-fetch wall clock, so it is provably this run's output.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 8 repos in the SAME order with IDENTICAL "stars today" values
(25,599 / 3,952 / 2,957 / 1,083 / 886 / 315 / 548 / 466). Total stars drift by
a few dozen units between the two views (live counter); report uses curl.

SAME-DAY REFRESH
----------------
The repo list AND every "stars today" value are IDENTICAL to the 09:24 snapshot;
only the CUMULATIVE totals have risen (the page counts stars in real time, e.g.
rea 106,169 -> 113,753). So this round is a benign same-day snapshot refresh,
not new data and not a stale-file reuse.

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool on
today's list -- all 8 repos are reported, nothing dropped.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (4/8):
  * morluto/rea            -- agent-driven reverse-engineering platform (MCP).
  * storytold/artcraft      -- AI image / video crafting engine (Rust).
  * cathrynlavery/diagram-design -- Claude Code / Codex / Copilot skill.
  * lyogavin/airllm         -- low-VRAM LLM inference (layer-wise loading).
Non-AI (4/8):
  * boykopovar/AnyPS5       -- PS5 executable relinker (reverse-engineering /
    homebrew porting, judged non-circumvention in the 2026-10-08 run).
  * bilawalsidhu/gods-eye-view -- browser spy-satellite simulator (3D globe,
    real open spatial data); graphics/visualisation, NOT counted as AI.
  * pytorch/pytorch         -- deep-learning framework; it IS the substrate for
    AI but the repo is a general numerical/GPU tensor framework, so by the
    established convention (frameworks are not products) it stays outside the
    AI-product count. NOTE: this is a judgement call -- see insight text, which
    states the count explicitly so readers can re-derive it.
  * chrislgarry/Apollo-11   -- original AGC source code (historical archive).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-12"
TODAY_FMT = "2026年10月12日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("morluto/rea", "https://github.com/morluto/rea", "TypeScript", 113753, 25599,
     "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——覆盖原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"),
    ("boykopovar/AnyPS5", "https://github.com/boykopovar/AnyPS5", "C++", 30591, 3952,
     "AnyPS5：把 PS5 可执行文件自动移植到 Linux 与 Windows 的工具。核心是一个 relinker——直接把可执行文件转换成目标平台的原生格式，并配套实现可动态链接的 PS5 系统 prx 库，因此完全不依赖模拟器、也不需要额外的运行时进程；图形链路上，着色器重编译器把 PS5 着色器翻译成 SPIR-V、交由 Vulkan 执行。项目声明已在本机以稳定 60fps 跑通一款 2D 平台游戏。"),
    ("storytold/artcraft", "https://github.com/storytold/artcraft", "Rust", 18588, 2957,
     "ArtCraft：自称「艺术家的 IDE」，面向交互式 AI 图像与视频创作，主张「先搭场景，再生成」。在 2D 画布上做图层合成与蒙版重绘、在 3D 场景里布景打机位，把提示词变成可精确复现的「crafting」：文生图、提示词图像编辑（Nano Banana Pro、GPT Image 等）、图生 3D 网格、角色姿态与身份迁移、背景移除、图生视频，并允许在工作流内自由选择图像 / 视频模型。Rust 实现，提供桌面端下载与开源构建。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 50719, 1083,
     "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 44 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"),
    ("bilawalsidhu/gods-eye-view", "https://github.com/bilawalsidhu/gods-eye-view", "JavaScript", 51979, 886,
     "gods-eye-view（上帝视角）：运行在浏览器里的「间谍卫星模拟器」，但数据是真的——在逼真的三维地球上做实时开源空间情报。项目把公开卫星轨道与遥感数据接进可自由漫游的 3D 场景，让读者直观看到「卫星此刻在看哪里」，对图形 / 可视化方向的读者直接可参考。"),
    ("lyogavin/airllm", "https://github.com/lyogavin/airllm", "Jupyter Notebook", 36661, 548,
     "AirLLM：用单张 4GB 显存 GPU 跑 70B 大模型的推理方案。核心思路是分层流式加载——把一个上百 GB 的模型按层切分，推理时逐层载入显存、算完即释放，从而把显存占用从「装下整个模型」降到「装下最大的一层」，无需量化、无需多卡即可在消费级硬件上完成大模型推理。"),
    ("pytorch/pytorch", "https://github.com/pytorch/pytorch", "Python", 104587, 315,
     "PyTorch：Python 中的张量计算与动态神经网络库，具备强大的 GPU 加速能力——当今大模型训练与推理生态的事实标准底层框架。"),
    ("chrislgarry/Apollo-11", "https://github.com/chrislgarry/Apollo-11", "Assembly", 74345, 466,
     "Apollo-11：阿波罗 11 号制导计算机（AGC）指令舱与登月舱的原始汇编源码存档。这份由 MIT 仪器实验室编写的代码把人类第一次送上月球，是软件工程史上被引用最多的汇编程序之一；仓库还附有 AGC 汇编器的复刻与解读材料。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体驱动的逆向工程（统一 MCP 服务）": ["reverse engineer", "逆向工程"],
    "面向多个编码智能体的示意图设计": ["diagram-design", "示意图设计"],
    "AI 图像 / 视频创作工作台": ["artcraft", "crafting engine"],
    "低显存大模型推理（分层流式加载）": ["airllm", "70b inference"],
    "浏览器端空间情报与三维可视化": ["spy satellite", "3d globe", "上帝视角"],
    "非 AI：PS5 可执行文件移植工具": ["anyps5", "ps5"],
    "非 AI：深度学习框架底座（张量 / GPU 加速）": ["pytorch", "tensors and dynamic neural networks"],
    "非 AI：阿波罗制导计算机原始源码": ["apollo", "agc"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"morluto/rea", "storytold/artcraft", "cathrynlavery/diagram-design",
            "lyogavin/airllm"}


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

    ins.append(f'<li><b>热度维持在本自动化历史高位（同日刷新）</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，仍为本自动化有记录以来的最高单日增量，高于上一期（10-10，+29,714）与再上一期（10-09，+19,178）。<b>与今日上午（09:24）快照相比，榜单成员与每个仓库的「今日新增」<u>完全一致</u></b>——属同日重复触发，仅各项目累计 Star 因页面实时计数上浮（例如 rea 由 106,169 升至 113,753）。榜单规模维持 {len(repos)} 个，增量高度向头部集中。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(ai)}/{len(repos)}，为近期最低</b>：明确计入 AI 的是 {ai_names}，覆盖智能体驱动的逆向工程、AI 图像 / 视频创作、编码智能体示意图设计技能与低显存大模型推理。<b>本轮出现多个「平台型」而非「AI 产品型」项目</b>（PyTorch 深度学习框架、三维空间情报可视化、阿波罗原始汇编、PS5 移植工具），故 AI 占比降至 {len(ai)}/{len(repos)}。判定口径：仅当仓库本体是 AI / 智能体产品或技能时才计入；PyTorch 是大模型生态的底层框架而非 AI 产品，照此口径不单独计入（本行已明示名单，读者可自行复算）。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 12)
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
