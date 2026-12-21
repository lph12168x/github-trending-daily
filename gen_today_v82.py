#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-16 (v82).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
Plain-DNS route succeeded DIRECTLY this round (rc=0, **609,938 bytes**,
document ends with `</html>`, contains exactly **13**
`<article class="Box-row">` articles) -> today's trending list is 13 repos
(not a truncation). No IP fallback needed.

Freshness verified (lesson from 2026-09-23): trending_raw.html / trending.json
were deleted BEFORE the fetch; the saved file's mtime is 2026-10-16 12:34,
after the 12:31:24 pre-fetch wall clock, so it is provably this run's output.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 13 repos in the SAME order with IDENTICAL "stars today" values
(32,314 / 307 / 1,091 / 433 / 3,024 / 582 / 147 / 904 / 1,369 / 1,013 /
30 / 715 / 978). Total = +42,907 in BOTH views. Cumulative totals drift
slightly between the two views (live counter); report uses curl values.

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool on
today's list -- all 13 repos are reported, nothing dropped.
Note: LibreSpark/LibreTV is a self-hosted video-site builder (media
aggregation, same category as yt-dlp style media tools per the 2026-09-30
policy) -- NOT an access-evasion tool, so it is included.
ghidra is a returning repo (judged 10-15).

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (11/13):
  * morluto/rea                        -- agent-driven reverse-engineering (MCP).
  * anthropics/claude-plugins-official -- official Claude Code plugin directory.
  * K-Dense-AI/scientific-agent-skills -- agent skills library for science.
  * JuliusBrussee/caveman              -- token-cutting skill+proxy for coding agents.
  * debpalash/VoiceStudio              -- fully-local voice cloning / TTS.
  * obra/superpowers                   -- agentic skills framework.
  * ruvnet/ruflo                       -- original agent harness / multi-agent swarms.
  * mksglu/context-mode                -- context-window optimization MCP.
  * affaan-m/ECC                       -- agent harness performance optimization.
  * lightseekorg/tokenspeed            -- LLM-specific inference engine (BitNet
                                          precedent of 2026-10-13: LLM-dedicated
                                          inference frameworks count, unlike
                                          general tensor frameworks).
  * xerj-org/xerj                      -- agent data search layer (its SOLE
                                          purpose is serving AI agents / RAG /
                                          agent memory -- unlike dbx, whose AI
                                          features were incidental, this whole
                                          product IS the agent data layer).
Non-AI (2/13):
  * NationalSecurityAgency/ghidra -- SRE framework.
  * LibreSpark/LibreTV            -- self-hosted video-site builder.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-16"
TODAY_FMT = "2026年10月16日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("morluto/rea", "https://github.com/morluto/rea", "TypeScript", 275070, 32314,
     "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——覆盖原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。今日累计 Star 已达 275,070，连续多日霸榜。"),
    ("anthropics/claude-plugins-official", "https://github.com/anthropics/claude-plugins-official", "Python", 39302, 307,
     "claude-plugins-official：Anthropic 官方维护的高质量 Claude Code 插件目录（official, Anthropic-managed directory）。作为插件生态的官方「精选市场」，它为 Claude Code 用户提供经过审核的插件入口，标志着 Claude Code 插件生态从社区散养走向官方治理。"),
    ("K-Dense-AI/scientific-agent-skills", "https://github.com/K-Dense-AI/scientific-agent-skills", "Python", 50680, 1091,
     "scientific-agent-skills：「把任意 AI 智能体变成 AI 科学家」的科学智能体技能库。提供 177 个经验证的现成技能与 100+ 科学数据库，覆盖生物、化学、医药与药物发现；宣称全球 25 万+ 科学家在用，兼容 Cursor、Claude Code、Codex、Pi、Antigravity 及开放的 Agent Skills 标准。开放技能生态正从编码向科研纵深延伸。"),
    ("JuliusBrussee/caveman", "https://github.com/JuliusBrussee/caveman", "Go", 112704, 433,
     "caveman：「why use many token when few token do trick」——一个病毒式传播的编码智能体技能 + 代理，让智能体「像原始人一样说话」从而削减 65% 的 token 消耗。以戏谑的方式解决真实痛点：智能体冗长的推理与回复正是 token 成本的大头，一个仿生人话术的 system-prompt 技能就省下三分之二的开销。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 69429, 3024,
     "VoiceStudio：开源、完全本地化的 ElevenLabs 替代方案——语音克隆、音色设计、视频配音、听写、转写与有声书制作，支持 646 种语言。全部推理在本地完成，隐私不出设备，是本地语音 AI 方向功能覆盖最全的开源实现之一。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 300068, 582,
     "superpowers：一套「真正好用」的智能体技能框架与软件开发方法论（agentic skills framework & software development methodology）。把工程实践的流程、纪律与最佳实践封装成可复用的技能包，让 Claude Code 等编码智能体按方法论行事而非随手乱写。累计 Star 已达 300,068，是智能体技能生态的头部项目。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 75235, 147,
     "ruflo：「The original agent harness」——部署智能多玩家蜂群（swarms）、编排自治工作流、构建对话式 AI 系统。特性覆盖自适应记忆、自学习智能、联邦化、向量 RAG 集成，原生支持 Claude Code / Codex / Hermes 等多种智能体接入。多智能体编排赛道的元老级框架。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "TypeScript", 29878, 904,
     "Context Mode：面向 AI 编码智能体的上下文窗口优化 MCP 服务。每次 MCP 工具调用的原始返回（一个 Playwright 快照 56 KB、20 个 GitHub issue 59 KB）会把上下文窗口迅速吃满，压缩对话时智能体又会忘记正在编辑的文件与进行中的任务。Context Mode 用沙箱工具把原始数据挡在上下文之外（实测缩减 98%），跨会话持久化任务记忆，并通过 MCP + hooks 在 17 个平台上强制路由。曾登 Hacker News 第一（570+ 分）。"),
    ("NationalSecurityAgency/ghidra", "https://github.com/NationalSecurityAgency/ghidra", "Java", 88954, 1369,
     "Ghidra：NSA（美国国家安全局）开源的软件逆向工程（SRE）框架——反编译、反汇编、脚本化分析一应俱全，是逆向工程领域的标杆工具。本次登榜或与 rea（其原生分析可直接复用 Ghidra）带动的关注回流有关。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 280562, 1013,
     "ECC：智能体 harness 性能优化系统——为 Claude Code、Codex、Opencode、Cursor 等编码智能体提供技能、直觉（instincts）、记忆、安全与研究优先的研发工作流，专注把智能体的执行效率调到最优。累计 Star 已达 280,562，智能体基础设施方向的重量级项目。"),
    ("lightseekorg/tokenspeed", "https://github.com/lightseekorg/tokenspeed", "Python", 2543, 30,
     "TokenSpeed：一个「光速」LLM 推理引擎，主打极致的推理吞吐。当前体量尚小（累计 2,543 Star），属于刚起步的推理框架新面孔；在大模型推理赛道持续内卷的背景下，值得观察其性能路线与差异化定位。"),
    ("xerj-org/xerj", "https://github.com/xerj-org/xerj", "Rust", 5860, 715,
     "XERJ：「AI 搜索数据的新方式」——autoindex 能力一条命令索引代码、文档、日志与 PDF，供搜索、RAG、安全审计与智能体记忆使用，宣称比 grep / sed 节省 40 倍 token，兼容 Elasticsearch 协议（现有客户端无缝迁移）。定位是智能体的数据检索层：让智能体「知道你的数据里有什么」而不必靠 grep 全文乱翻。Rust 实现，体量尚小但增长迅猛。"),
    ("LibreSpark/LibreTV", "https://github.com/LibreSpark/LibreTV", "TypeScript", 18179, 978,
     "LibreTV：一分钟搭建影视站的开源方案，支持 Docker 等多种部署方式。自托管视频聚合播放器的代表项目（媒体聚合类工具，按既有口径收录），对自托管 / 媒体方向读者是熟悉的老朋友。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体驱动的逆向工程（统一 MCP 服务）": ["reverse engineer", "逆向工程"],
    "官方插件生态治理（Claude Code 官方插件目录）": ["claude-plugins-official", "官方维护"],
    "智能体 Harness 与多智能体编排": ["harness", "蜂群", "swarm"],
    "编码智能体的 Token / 上下文优化": ["token", "上下文窗口"],
    "完全本地化的语音克隆与配音（开源 ElevenLabs 替代）": ["voicestudio", "语音克隆"],
    "科学智能体技能库（AI Scientist）": ["scientific-agent-skills", "ai 科学家"],
    "面向智能体的数据检索层（省 token 的索引搜索）": ["xerj", "数据检索层"],
    "轻量 LLM 推理引擎": ["tokenspeed", "推理引擎"],
    "逆向工程标杆工具": ["ghidra"],
    "自托管影视站方案": ["libretv", "影视站"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"morluto/rea", "anthropics/claude-plugins-official",
            "K-Dense-AI/scientific-agent-skills", "JuliusBrussee/caveman",
            "debpalash/VoiceStudio", "obra/superpowers", "ruvnet/ruflo",
            "mksglu/context-mode", "affaan-m/ECC", "lightseekorg/tokenspeed",
            "xerj-org/xerj"}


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
    if len(top_langs) > 1:
        lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
        others = "、".join(f"{l}（{lang_stats[l]}）" for l in sorted(lang_stats, key=lambda x: -lang_stats[x]) if l != top_langs[0])
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])}），是今日主力语言；其余席位分布：{others}。</li>')
    lang_line = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    ins.append(f'<li><b>今日榜单覆盖 {len(lang_stats)} 种语言</b>：{lang_line}。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单；合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>，集中度极高。</li>')

    rea_pct = int(round(top[4] / total_today * 100))
    ins.append(f'<li><b>热度维持历史高位</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，为本自动化历史第四高的单日增量（仅次于 10-14 的 +67,642、10-13 的 +55,403 与 10-15 的 +51,827，高于 10-12 的 +35,806）。榜单规模 {len(repos)} 个（较上期增加 1 个），增量高度向头部集中：仅 {top[0].split("/")[-1]} 一个项目就贡献 +{top[4]:,}，占总增量的 <b>{rea_pct}%</b>。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 相关 {len(ai)}/{len(repos)}</b>：明确计入 AI 的是 {ai_names}，覆盖智能体驱动的逆向工程、官方插件生态、科学智能体技能库、编码智能体 Token 优化、本地语音克隆、智能体技能框架与多智能体编排、上下文窗口优化、harness 性能优化、LLM 推理引擎与智能体数据检索层。不计入的两个：{non_ai}（ghidra 是逆向工程框架，LibreTV 是自托管影视站方案——尽管 rea 的原生分析可直接复用 Ghidra，其本体并非 AI 项目）。判定口径：本行已明示名单，读者可自行复算。</li>')

    ins.append(f'<li><b>新面孔 7 个、回归 3 个、延续 3 个</b>：新进 <b>anthropics/claude-plugins-official</b>（Claude Code 官方插件目录）、<b>JuliusBrussee/caveman</b>（「原始人话术」省 token 技能）、<b>obra/superpowers</b>（智能体技能框架与方法论，累计 300,068 Star）、<b>ruvnet/ruflo</b>（元老级多智能体 harness）、<b>lightseekorg/tokenspeed</b>（光速 LLM 推理引擎）、<b>xerj-org/xerj</b>（智能体数据检索层）、<b>LibreSpark/LibreTV</b>（一分钟搭影视站）；回归的 <b>debpalash/VoiceStudio</b>、<b>affaan-m/ECC</b>、<b>NationalSecurityAgency/ghidra</b>；延续项：rea、scientific-agent-skills、context-mode。rea 连续多日霸榜且累计 Star 达 275,070。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 16)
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
