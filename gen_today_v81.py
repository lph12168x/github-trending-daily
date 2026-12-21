#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-15 (v81).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
Plain-DNS route succeeded DIRECTLY this round (rc=0, **593,454 bytes**,
document ends with `</html>`, contains exactly **12**
`<article class="Box-row">` articles) -> today's trending list is 12 repos
(not a truncation). No IP fallback needed.

Freshness verified (lesson from 2026-09-23): trending_raw.html / trending.json
were deleted BEFORE the fetch; the saved file's mtime is 2026-10-15 12:31:28,
after the 12:31:07 pre-fetch wall clock, so it is provably this run's output.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 12 repos in the SAME order with IDENTICAL "stars today" values
(41,034 / 3,538 / 947 / 52 / 163 / 103 / 2,109 / 1,025 / 207 / 1,502 / 139 /
1,008). Total = +51,827 in BOTH views. Cumulative totals drift slightly
between the two views (live counter); report uses curl values.

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool on
today's list -- all 12 repos are reported, nothing dropped.
Notes on familiar faces: ghidra (NSA official reverse-engineering framework,
previously reported), xtool (dev toolchain, judged 10-14), tiny11builder
(legit Windows-image builder), nvm / rust (canonical infra repos).

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (7/12):
  * morluto/rea                       -- agent-driven reverse-engineering (MCP).
  * debpalash/VoiceStudio             -- fully-local voice cloning / TTS.
  * mksglu/context-mode               -- context-window optimization MCP.
  * K-Dense-AI/scientific-agent-skills -- agent skills library for science.
  * HKUDS/CLI-Anything                -- making ALL software agent-native.
  * ifixai-ai/iFixAi                  -- independent auditing of AI agents.
  * vxcontrol/pentagi                 -- autonomous AI pentest agents.
Non-AI (5/12):
  * nvm-sh/nvm            -- node version manager (infra).
  * rust-lang/rust        -- the Rust compiler (language infra).
  * xtool-org/xtool       -- cross-platform Xcode replacement (dev toolchain).
  * ntdevlabs/tiny11builder -- Windows 11 slim-image builder.
  * NationalSecurityAgency/ghidra -- SRE framework (not AI despite agentic
    neighbors like rea relying on it).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-15"
TODAY_FMT = "2026年10月15日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("morluto/rea", "https://github.com/morluto/rea", "TypeScript", 247990, 41034,
     "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——覆盖原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 66889, 3538,
     "VoiceStudio：开源、完全本地化的 ElevenLabs 替代方案——语音克隆、音色设计、视频配音、听写、转写与有声书制作，支持 646 种语言。全部推理在本地完成，隐私不出设备，是本地语音 AI 方向功能覆盖最全的开源实现之一。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "TypeScript", 29274, 947,
     "Context Mode：面向 AI 编码智能体的上下文窗口优化 MCP 服务。每次 MCP 工具调用的原始返回（一个 Playwright 快照 56 KB、20 个 GitHub issue 59 KB）会把上下文窗口迅速吃满，压缩对话时智能体又会忘记正在编辑的文件与进行中的任务。Context Mode 用沙箱工具把原始数据挡在上下文之外（实测 315 KB 压到 5.4 KB、缩减 98%），跨会话持久化任务记忆，并通过 MCP + hooks 在 17 个平台上强制路由。曾登 Hacker News 第一（570+ 分）。"),
    ("nvm-sh/nvm", "https://github.com/nvm-sh/nvm", "Shell", 95487, 52,
     "Node Version Manager（nvm）：POSIX 兼容的 bash 脚本，用于管理多个活跃的 node.js 版本——前端 / Node 开发者人手一套的老牌基础设施工具。累计 Star 已达 95,487，此次以日均数十星的姿态重返 Trending，多为新版发布或社区关注回流所致。"),
    ("K-Dense-AI/scientific-agent-skills", "https://github.com/K-Dense-AI/scientific-agent-skills", "Python", 49536, 163,
     "scientific-agent-skills：「把任意 AI 智能体变成 AI 科学家」的科学智能体技能库。提供 177 个经验证的现成技能与 100+ 科学数据库，覆盖生物、化学、医药与药物发现；宣称全球 25 万+ 科学家在用，兼容 Cursor、Claude Code、Codex、Pi、Antigravity 及开放的 Agent Skills 标准。开放技能生态正从编码向科研纵深延伸。"),
    ("HKUDS/CLI-Anything", "https://github.com/HKUDS/CLI-Anything", "Python", 52650, 103,
     "CLI-Anything（HKUDS 出品）：主张「让所有软件 Agent-Native」——把传统命令行工具改造为智能体可理解、可调用、可组合的形态，让既有软件无缝接入智能体工作流。配套 CLI-Hub 门户（clianything.cc），是「智能体原生改造既有软件」方向的代表项目。"),
    ("ifixai-ai/iFixAi", "https://github.com/ifixai-ai/iFixAi", "Python", 27652, 2109,
     "iFixAi：面向 AI 智能体的独立审计工具。由人类或智能体自身运行，回答 AI Agent 经济中最关键的问题——「智能体是否在做它该做的事？」官方宣称 120 秒内给出答案。随着智能体接管越来越多的实际工作，对智能体行为的独立审计正在成为刚需赛道。"),
    ("vxcontrol/pentagi", "https://github.com/vxcontrol/pentagi", "Go", 29743, 1025,
     "PentAGI：全自主 AI 智能体系统，可执行复杂的渗透测试任务。把渗透测试这一高度专业化、强流程性的安全工作交给自治智能体编排完成，是「垂直领域自主智能体」在安全方向的代表作。"),
    ("rust-lang/rust", "https://github.com/rust-lang/rust", "Rust", 120119, 207,
     "Rust 语言官方仓库——「让每个人都能构建可靠且高效的软件」。系统级语言基础设施罕见登榜，累计 Star 已达 120,119，通常由重要版本发布或重大 RFC 落地带动关注回流。"),
    ("xtool-org/xtool", "https://github.com/xtool-org/xtool", "Swift", 11045, 1502,
     "xtool：跨平台 Xcode 替代方案——在 Linux / WSL / macOS 上用开放标准复刻 Xcode 核心能力：把 SwiftPM 包构建成 iOS 应用、签名并安装到设备、以编程方式对接 Apple Developer Services，配套 xtool new / dev / devices / install / launch 等完整 CLI 与可嵌入的 XKit 库。让 iOS 开发摆脱「必须有 Mac + Xcode」的束缚，对 CI 与异构开发环境尤其友好。"),
    ("ntdevlabs/tiny11builder", "https://github.com/ntdevlabs/tiny11builder", "C#", 20318, 139,
     "tiny11builder：WinUI 应用，用于构建更精简的自定义 Windows 11 安装镜像——去掉系统里用不到的组件，产出体积更小的安装介质。面向想给老设备减负或定制系统盘的用户，属系统定制工具而非规避类项目。"),
    ("NationalSecurityAgency/ghidra", "https://github.com/NationalSecurityAgency/ghidra", "Java", 87752, 1008,
     "Ghidra：NSA（美国国家安全局）开源的软件逆向工程（SRE）框架——反编译、反汇编、脚本化分析一应俱全，是逆向工程领域的标杆工具。本次登榜或与 rea（其原生分析可直接复用 Ghidra）带动的关注回流有关。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体驱动的逆向工程（统一 MCP 服务）": ["reverse engineer", "逆向工程"],
    "编码智能体的上下文窗口优化（MCP 服务）": ["context-mode", "上下文窗口"],
    "科学智能体技能库（AI Scientist）": ["scientific-agent-skills", "ai 科学家"],
    "软件 Agent-Native 化改造": ["cli-anything", "agent-native"],
    "AI 智能体的独立审计": ["ifixai", "独立审计"],
    "全自主渗透测试智能体": ["pentagi", "渗透测试"],
    "完全本地化的语音克隆与配音（开源 ElevenLabs 替代）": ["voicestudio", "语音克隆"],
    "跨平台 Xcode 替代（iOS 开发摆脱 Mac 束缚）": ["xtool", "xcode 替代"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"morluto/rea", "debpalash/VoiceStudio", "mksglu/context-mode",
            "K-Dense-AI/scientific-agent-skills", "HKUDS/CLI-Anything",
            "ifixai-ai/iFixAi", "vxcontrol/pentagi"}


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
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，是本轮唯一突破一万的涨幅冠军（GitHub 原始榜单首位与其一致，合并表述场景）。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars；GitHub 原始榜单首位同为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    # language distribution
    multi = sorted([l for l, c in lang_stats.items() if c >= 2], key=lambda l: -lang_stats[l])
    if len(top_langs) > 1:
        lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
        others = "、".join(f"{l}（{lang_stats[l]}）" for l in sorted(lang_stats, key=lambda x: -lang_stats[x]) if l != top_langs[0])
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])}），是今日主力语言；其余席位分布：{others}。</li>')
    lang_line = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    ins.append(f'<li><b>今日榜单覆盖 {len(lang_stats)} 种语言</b>：{lang_line}；其中 {"、".join(top_langs)} 占 {max_cnt} 席最多{"，TypeScript 另占 2 席（rea、context-mode）" if lang_stats.get("TypeScript") == 2 and top_langs[0] != "TypeScript" else ""}，其余各 1 席。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单；合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>，集中度极高。</li>')

    rea_pct = int(round(top[4] / total_today * 100))
    ins.append(f'<li><b>热度维持历史高位</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，为本自动化历史第三高的单日增量（仅次于 10-14 的 +67,642 与 10-13 的 +55,403，高于 10-12 的 +35,806）。榜单规模 {len(repos)} 个（较上期增加 3 个），增量高度向头部集中：仅 {top[0].split("/")[-1]} 一个项目就贡献 +{top[4]:,}，占总增量的 <b>{rea_pct}%</b>。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 相关 {len(ai)}/{len(repos)}</b>：明确计入 AI 的是 {ai_names}，覆盖智能体驱动的逆向工程、本地语音克隆、编码智能体上下文优化、科学智能体技能库、软件 Agent-Native 化、智能体独立审计与全自主渗透测试。不计入的五个：{non_ai}（nvm 与 rust 是语言 / 运行时基础设施，xtool 是 iOS 开发工具链，tiny11builder 是系统镜像定制工具，ghidra 是逆向工程框架——尽管 rea 的原生分析可直接复用 Ghidra，其本体并非 AI 项目）。判定口径：本行已明示名单，读者可自行复算。</li>')

    ins.append(f'<li><b>新面孔 6 个、回归 3 个、延续 3 个</b>：新进 <b>nvm-sh/nvm</b>（Node 版本管理器，累计 95,487 Star 的老牌基础设施）、<b>K-Dense-AI/scientific-agent-skills</b>（科学智能体技能库）、<b>HKUDS/CLI-Anything</b>（软件 Agent-Native 化）、<b>ifixai-ai/iFixAi</b>（智能体独立审计）、<b>vxcontrol/pentagi</b>（全自主渗透测试智能体）、<b>ntdevlabs/tiny11builder</b>（Win11 精简镜像）与回归的 <b>debpalash/VoiceStudio</b>、<b>rust-lang/rust</b>、<b>NationalSecurityAgency/ghidra</b>；延续项：rea、context-mode、xtool。rea 连续多日霸榜且累计 Star 达 247,990。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 15)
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
