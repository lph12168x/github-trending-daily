#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-08 (v74, same-day refresh).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
This is the SECOND trigger of the day (first was v73 at ~09:12, commit
375fc45). This run's plain-DNS route succeeded directly:
curl rc=0, 608,284 bytes, document ends with </html>, contains exactly
13 `<article class="Box-row">` articles -> today's trending list is 13 repos
(not a truncation). Note the direct-connection availability fluctuates; v73
needed the IP fallback while this run did not.

Freshness verified (lesson from 2026-09-23): trending_raw.html / trending.json
were deleted BEFORE the fetch; `stat` afterwards gave mtime 12:31:32 while the
pre-fetch wall clock was 12:31:20 (fetch finished after start).

SAME-DAY REFRESH (important, mirrors the 2026-09-28 v69/v70 case)
----------------------------------------------------------------
Re-fetching confirms the list, ordering and every "stars today" value are
IDENTICAL to the 09:12 run; only the cumulative Star counters drifted upward
(rea 15,244->16,552; AnyPS5 10,642->11,159; skills 279,616->279,886 ...), i.e.
a live-counter snapshot refresh rather than new data. This file therefore
updates the totals only; descriptions and insights are unchanged from v73.

CONTENT NOTE
------------
Reviewed the borderline new entry boykopovar/AnyPS5: it is a technical
relinker that ports PS5 executables to native Linux/Windows (native relink +
PSX prx system libraries, no emulator), the same reverse-engineering /
homebrew-porting category as willfaust/Madeira which has been reported before.
It is NOT a circumvention / access-evasion tool, so it is reported. No
political-sensitivity issues on today's list -- all 13 repos are reported,
nothing dropped.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-08"
TODAY_FMT = "2026年10月08日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("morluto/rea", "https://github.com/morluto/rea", "TypeScript", 16552, 4655,
     "rea（rea-agents）：智能体驱动的逆向工程自动化平台（TypeScript / Node.js，已至 v5.0），主张「用智能体逆向一切——从应用行为一路深入到原生二进制」。同时提供 CLI 与 MCP 接口，把成熟逆向工具串成统一工作流：原生二进制侧接入 Hopper、Ghidra 与 IDA 反汇编器；JavaScript 侧用 Wakaru 还原被打包 / 混淆的模块；固件侧集成 Binwalk 与 Unblob 解包；Web 侧分析 HAR 与 mitmproxy 流量并自动对敏感数据脱敏。所有结论都要求给出可验证的证据（Evidence）。项目由早期的 Hopper MCP 服务器 betterBinaryMCP 演化而来。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 279886, 1403,
     "mattpocock/skills：面向「真正的工程师」的编码智能体技能集，直接取自作者本人的 .agents 目录——把资深工程师的工作习惯沉淀成可复用、可移植的智能体技能。"),
    ("boykopovar/AnyPS5", "https://github.com/boykopovar/AnyPS5", "C++", 11159, 2716,
     "AnyPS5：把 PS5 可执行文件自动移植到 Linux 与 Windows 的工具。核心是一个 relinker——直接把可执行文件转换成目标平台的原生格式，并配套实现可动态链接的 PS5 系统 prx 库，因此完全不依赖模拟器、也不需要额外的运行时进程；图形链路上，着色器重编译器把 PS5 着色器翻译成 SPIR-V、交由 Vulkan 执行。项目声明已在本机以稳定 60fps 跑通一款 2D 平台游戏。"),
    ("ayghri/i-have-adhd", "https://github.com/ayghri/i-have-adhd", "Python", 55285, 619,
     "i-have-adhd：专治「编码智能体把答案埋在废话里」的技能——强制智能体以 ADHD 友好、结论优先的方式输出，让你一眼看到重点。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 45181, 825,
     "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 42 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"),
    ("addyosmani/agent-skills", "https://github.com/addyosmani/agent-skills", "JavaScript", 102939, 677,
     "agent-skills：来自知名前端工程师 Addy Osmani 的生产级 AI 编码智能体工程技能集，把经过实战检验的工程实践整理成智能体可直接调用的技能。"),
    ("EpicGames/raddebugger", "https://github.com/EpicGames/raddebugger", "C", 7914, 90,
     "RAD Debugger（Epic Games）：原生、用户态、多进程的图形化调试器，目前处于 Alpha 阶段，先支持本机 Windows x64 + PDB 调试，后续将扩展到 Linux 与 DWARF 调试信息；配套还在推进自研的 RAD Debug Info（RDI）格式与 RAD 链接器。"),
    ("thedotmack/claude-mem", "https://github.com/thedotmack/claude-mem", "TypeScript", 97847, 578,
     "claude-mem：为「每一个」智能体提供跨会话的持久上下文——记录智能体在会话中的全部动作，用 AI 压缩成记忆，再把相关上下文注入到后续会话中。兼容 Claude Code、OpenClaw、Codex、Gemini、Hermes、Copilot、OpenCode 等。"),
    ("manaflow-ai/cmux", "https://github.com/manaflow-ai/cmux", "Swift", 27910, 44,
     "cmux：基于 Ghostty 的开源 macOS 终端，带垂直标签页与「通知环」——编码智能体需要你关注时，面板亮起蓝圈、标签高亮。自带浏览器、工作区、分屏与一套 CLI，可与 Claude Code、Codex、Gemini CLI、Aider、Cline 等任何能在终端里跑的智能体配合；官方强调它只提供「原语」而非成品方案，把工作流交给开发者自己组装。"),
    ("trycua/cua", "https://github.com/trycua/cua", "Rust", 28830, 228,
     "cua：把计算机操作（Computer-Use）智能体推向 2.0——开源驱动 + 跨操作系统集群（fleets）+ 基准套件，覆盖训练、评测与数据生成。"),
    ("cloudflare/security-audit-skill", "https://github.com/cloudflare/security-audit-skill", "JavaScript", 26168, 576,
     "cloudflare/security-audit-skill：面向编码智能体的多阶段安全审计技能，产出经独立验证、机器可读的漏洞发现结果，让安全审计嵌入到智能体的编码流程中。"),
    ("tester-army/e2e", "https://github.com/tester-army/e2e", "TypeScript", 7667, 1390,
     "e2e（TesterArmy）：宣称「下一代」的端到端测试框架——用自然语言描述目标，由智能体驱动 Web / 移动应用去达成，并在同一个测试里用定位器与断言校验结果。带智能体步骤的用例会记录动作，下次运行直接回放、不再调用模型，直到应用发生变化；不含智能体步骤的测试则完全无需模型。软件包拆分为 SDK / CLI、基于 Playwright 的 Web 引擎、iOS / Android 移动引擎与行为决策执行器等，Apache-2.0 开源。"),
    ("DuarteSantos8/openGym", "https://github.com/DuarteSantos8/openGym", "JavaScript", 7182, 1493,
     "openGym：自托管的健身与自重训练记录工具——编排训练计划、记录训练（超级组、热身、有氧），直观看到哪些肌群处于已训练、疲劳还是退化状态，并支持从 FitNotes / Strong / Hevy 导入数据、Passkey 登录。数据始终存在你自己的服务器上。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体驱动的自动化逆向工程": ["rea-agents", "逆向工程", "reverse engineer"],
    "编码智能体「技能集」生态": ["技能集"],
    "智能体持久记忆 / 跨会话上下文": ["claude-mem", "跨会话", "持久上下文"],
    "计算机操作（Computer-Use）智能体": ["computer-use", "计算机操作"],
    "编码智能体安全审计技能": ["security-audit", "安全审计技能"],
    "智能体驱动的 E2E 测试": ["端到端测试", "tester-army"],
    "结论优先的智能体输出技能": ["adhd", "结论优先"],
    "面向多个编码智能体的示意图设计": ["diagram-design", "示意图设计"],
    "面向 AI 智能体的 macOS 终端": ["cmux", "ghostty"],
    "非 AI：PS5 可执行文件移植工具": ["anyps5", "ps5"],
    "非 AI：原生图形化调试器": ["raddebugger", "调试器"],
    "非 AI：自托管健身与训练记录": ["opengym", "健身"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword:
# cmux (manaflow-ai/cmux) is a terminal emulator rather than an AI model, but its
# sole stated purpose is the AI-coding-agent workflow (notification rings, agent
# panes), so it belongs to the agentic tooling ecosystem and is counted. The
# three non-AI entries (AnyPS5 relinker, RAD debugger, openGym) have no AI/agent
# component at all.
AI_NAMES = {"morluto/rea", "mattpocock/skills", "ayghri/i-have-adhd",
            "cathrynlavery/diagram-design", "addyosmani/agent-skills",
            "thedotmack/claude-mem", "manaflow-ai/cmux", "trycua/cua",
            "cloudflare/security-audit-skill", "tester-army/e2e"}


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
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，是本轮唯一突破四千的涨幅冠军。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])} 等），是今日主力语言。</li>')

    ins.append(f'<li><b>三强合计约占六成增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单，其中前两者均突破两千 Stars；三者合计占今日总增量（+{total_today:,}）的 <b>{int((top[4]+second[4]+third[4])/total_today*100)}%</b>。</li>')

    ins.append(f'<li><b>热度维持高位（同日刷新）</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，与今日上午快照完全一致（同日重复触发，名单与各仓库「今日新增」均未变，仅累计 Star 因实时计数上浮），仍显著高于 9-29 的 +13,492 与 9-28 的 +11,991；榜单规模为 {len(repos)} 个。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 生态继续主导榜单</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{ai_names}），覆盖智能体逆向工程、编码智能体技能集、跨会话持久记忆、计算机操作智能体、安全审计与智能体驱动测试等方向；非 AI 项目 {len(repos)-len(ai)} 个（{non_ai}），分属 PS5 移植工具、原生调试器与自托管健身记录。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 8)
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
