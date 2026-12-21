#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-10 (v76).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
Plain-DNS route FAILED this time (curl rc=56 / rc=000, 0 bytes) and so did
4 of the 6 FALLBACK_IPS. Success came via `--resolve github.com:443:20.87.245.0`
in an explicit multi-IP sweep: rc=200, **582,276 bytes**, document ends with
`</html>`, contains exactly **11** `<article class="Box-row">` articles
-> today's trending list is 11 repos (not a truncation).

Freshness verified (lesson from 2026-09-23): trending_raw.html / trending.json
were deleted BEFORE the fetch; the saved file's mtime is 12:38, after the
12:31 pre-fetch wall clock, so it is provably this run's output.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 11 repos in the SAME order with IDENTICAL "stars today" values
(14,927 / 5,868 / 1,687 / 1,739 / 326 / 709 / 95 / 436 / 3,752 / 110 / 65).
Total stars drift by a few dozen units between the two views (live counter);
this report uses the curl values.

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool on
today's list -- all 11 repos are reported, nothing dropped.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (8/11):
  * morluto/rea                -- agent-driven reverse engineering (MCP).
  * mattpocock/skills          -- coding-agent skill set.
  * cathrynlavery/diagram-design -- Claude Code / Codex / Copilot skill.
  * anthropics/knowledge-work-plugins -- Claude Cowork plugins.
  * BerriAI/litellm            -- LLM gateway / model routing.
  * addyosmani/agent-skills    -- AI coding-agent skills.
  * storytold/artcraft         -- AI image / video crafting engine.
  * twostraws/SwiftUI-Agent-Skill -- AI-tool agent skill.
Non-AI (3/11):
  * boykopovar/AnyPS5          -- PS5 executable relinker (reverse-engineering
    / homebrew porting, judged non-circumvention in the 2026-10-08 run).
  * alibaba/open-code-review   -- LLM-assisted but deterministic-pipeline code
    review tool; the repo is a code-review product, so NOT counted as AI.
  * Robbyant/lingbot-map       -- 3D-reconstruction research code (CV/geometry),
    ECCV 2026 candidate; of interest to graphics readers, NOT counted as AI.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-10"
TODAY_FMT = "2026年10月10日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("morluto/rea", "https://github.com/morluto/rea", "TypeScript", 51208, 14927,
     "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——分析原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"),
    ("boykopovar/AnyPS5", "https://github.com/boykopovar/AnyPS5", "C++", 22970, 5868,
     "AnyPS5：把 PS5 可执行文件自动移植到 Linux 与 Windows 的工具。核心是一个 relinker——直接把可执行文件转换成目标平台的原生格式，并配套实现可动态链接的 PS5 系统 prx 库，因此完全不依赖模拟器、也不需要额外的运行时进程；图形链路上，着色器重编译器把 PS5 着色器翻译成 SPIR-V、交由 Vulkan 执行。项目声明已在本机以稳定 60fps 跑通一款 2D 平台游戏。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 282996, 1687,
     "mattpocock/skills：面向「真正的工程师」的编码智能体技能集，直接取自作者本人的 .agents 目录——把资深工程师的工作习惯沉淀成可复用、可移植的智能体技能。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 48090, 1739,
     "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 44 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"),
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 45412, 326,
     "阿里巴巴开源的代码审查工具，主打「经受过阿里规模检验」：采用混合架构，把确定性流水线与 LLM 智能体结合起来——静态规则负责精确到行的确定性检查，LLM 智能体负责理解语义的审查意见。内置多语言规则集，覆盖空指针（NPE）、线程安全、XSS、SQL 注入等常见缺陷，兼容 OpenAI 与 Anthropic 接口。"),
    ("anthropics/knowledge-work-plugins", "https://github.com/anthropics/knowledge-work-plugins", "Python", 28369, 709,
     "Anthropic 官方开源的知识工作者插件集，为 Claude Cowork 打造（同时兼容 Claude Code）。每个插件把某一职能所需的「技能 + 连接器 + 斜杠命令 + 子智能体」打包在一起，开箱即用，更可按公司自己的工具、术语与流程改写。连接器横跨 Slack、Notion、Jira、HubSpot、Figma、Snowflake、Databricks、Microsoft 365 等。Apache-2.0。"),
    ("BerriAI/litellm", "https://github.com/BerriAI/litellm", "Python", 60754, 95,
     "LiteLLM：一个 AI 网关 / 模型路由层，用「Rust 内核 + Python SDK」重写，主打更快更轻。统一以 OpenAI（或各家原生）格式调用 100 多个大模型 API，并内置成本追踪、护栏（guardrails）、负载均衡与日志；支持 Bedrock、Azure、OpenAI、Anthropic、Vertex AI、vLLM、NVIDIA NIM 等后端。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 104111, 436,
     "addyosmani/agent-skills：面向 AI 编码智能体的「生产级」工程技能集，由知名前端工程师 Addy Osmani 维护，把可复用的工程实践固化为智能体可直接调用的技能。"),
    ("storytold/artcraft", "https://github.com/storytold/artcraft", "Rust", 11962, 3752,
     "ArtCraft：自称「艺术家的 IDE」，面向交互式 AI 图像与视频创作，主张「先搭场景，再生成」。在 2D 画布上做图层合成与蒙版重绘、在 3D 场景里布景打机位，把提示词变成可精确复现的「crafting」：文生图、提示词图像编辑（Nano Banana Pro、GPT Image 等）、图生 3D 网格、角色姿态与身份迁移、背景移除、图生视频，并允许在工作流内自由选择图像 / 视频模型。Rust 实现，提供桌面端下载与开源构建。"),
    ("Robbyant/lingbot-map", "https://github.com/Robbyant/lingbot-map", "Python", 17778, 110,
     "LingBot-Map（灵宝地图）：流式三维重建的「几何上下文 Transformer」，被标注为 ECCV 2026 最佳论文候选。它面向流式输入的 3D 重建任务，用几何先验与大模型注意力机制结合的方式恢复场景结构——对图形 / 三维视觉方向的读者具有直接参考价值。"),
    ("twostraws/SwiftUI-Agent-Skill", "https://github.com/twostraws/SwiftUI-Agent-Skill", "—", 5535, 65,
     "SwiftUI-Agent-Skill：由知名 Swift 教育者 Paul Hudson（twostraws）维护的 SwiftUI 智能体技能，让 Claude Code、Codex 等 AI 工具更懂 SwiftUI 的写法与最佳实践。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体驱动的逆向工程（统一 MCP 服务）": ["reverse engineer", "逆向工程"],
    "编码智能体「技能集」生态": ["技能集", "agent-skills", "agent-skill"],
    "面向多个编码智能体的示意图设计": ["diagram-design", "示意图设计"],
    "知识工作者智能体插件（Claude Cowork）": ["cowork", "知识工作者"],
    "AI 网关 / 模型路由基础设施": ["litellm", "网关"],
    "AI 图像 / 视频创作工作台": ["artcraft", "artists"],
    "阿里开源的企业级 AI 代码审查": ["open-code-review", "代码审查"],
    "非 AI：PS5 可执行文件移植工具": ["anyps5", "ps5"],
    "非 AI：流式三维重建研究（ECCV 2026 候选）": ["lingbot", "三维重建", "3d reconstruction"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"morluto/rea", "storytold/artcraft", "mattpocock/skills",
            "cathrynlavery/diagram-design", "anthropics/knowledge-work-plugins",
            "BerriAI/litellm", "addyosmani/agent-skills",
            "twostraws/SwiftUI-Agent-Skill"}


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

    other = sorted([l for l in lang_stats if l not in top_langs and l != "—"])
    if len(top_langs) > 1:
        lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])}），是今日主力语言；其余席位由 {"、".join(other)} 与「无语言」项目占据。</li>')

    ins.append(f'<li><b>头部三强贡献约七成半增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单；合计占今日总增量（+{total_today:,}）的 <b>{int((top[4]+second[4]+third[4])/total_today*100)}%</b>。</li>')

    ins.append(f'<li><b>热度再创新高</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，较上一期（10-09，+19,178）继续走高，<b>为本自动化自 9-11（+21,528）以来录得的最高单日增量</b>；榜单规模 {len(repos)} 个（较上期 9 个回升）。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 生态继续主导榜单</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{ai_names}），覆盖智能体逆向工程、编码智能体技能集、LLM 网关、知识工作者插件与 AI 图像 / 视频创作等方向；非 AI 项目 {len(repos)-len(ai)} 个（{non_ai}），分属 PS5 移植工具、AI 辅助代码审查工具与三维重建研究。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 10)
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
