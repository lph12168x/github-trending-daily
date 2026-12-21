#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-28 (midday refresh, v70).

Data source: https://github.com/trending.

WHY THIS RUN EXISTS
-------------------
The 2026-09-28 brief had already been produced and pushed at 09:03 (commit
f142067). A second unattended trigger fired at 12:37, so this run re-fetched
the live page and republished the snapshot. The trending LIST and the
per-repo "stars today" values are IDENTICAL to the 09:03 run; only the
cumulative total-star counters drifted upward (the page counts stars live).
So this is a genuine refresh of the same day's snapshot, not a re-run on
stale data and not a new day's list.

HOW THE DATA WAS OBTAINED
-------------------------
The first route (plain DNS) failed (curl rc=56, 0 bytes); the script fell
back through FALLBACK_IPS and succeeded via `--resolve 20.87.245.0`:
curl rc=0, 559,108 bytes, document ends with </html>, contains exactly
9 `<article class="Box-row">` articles -> today's trending list is 9 repos
(not a truncation).

Freshness was verified (lesson from 2026-09-23): trending_raw.html /
trending.json were deleted BEFORE the fetch and the result checked with
`stat` afterwards -- mtime 12:37:29 vs wall clock 12:37:38.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 9 repos in the SAME order with IDENTICAL "stars today" values. Total
stars drift by a few units between the two views (live counter); this
report uses the curl values.

CONTENT NOTE
------------
The raw page listed 9 repos; `InfinityLoop1308/PipePipe` (an Android
front-end for accessing YouTube and other services freely) is dropped per
the standing content policy on circumvention-adjacent tools, leaving 8 repos
in this report. Rationale recorded in the automation memory.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals. All languages appearing today
(TypeScript / Python / C) are already present in LANG_COLORS.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-28"
TODAY_FMT = "2026年09月28日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("paperclipai/paperclip", "https://github.com/paperclipai/paperclip", "TypeScript", 90437, 2401,
     "面向团队的 AI 智能体编排开源平台（Node.js 服务 + React 控制台）：把一群智能体当成一家公司来管理——先定义业务目标，再「招聘」团队（CEO、CTO、工程师、设计、市场，任意机器人、任意模型厂商），然后在同一个仪表盘里跟踪任务进度与成本。官方定位一语道破：「OpenClaw 是员工，Paperclip 是公司。」兼容 Claude Code、Codex、Cursor 等。"),
    ("vectorize-io/hindsight", "https://github.com/vectorize-io/hindsight", "Python", 37898, 4520,
     "Hindsight：会「学习」的智能体记忆系统。多数记忆方案只做对话历史召回，Hindsight 的目标是让智能体真正习得而非仅仅记住，并声称在 LongMemEval 长期记忆基准上取得当前最优成绩。核心是 retain / recall / reflect 三种操作，配合记忆银行、心智模型与知识页面；接入方式包括两行代码的 LLM 包装器、MCP 服务器与多种框架集成。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 40608, 3086,
     "VoiceStudio：开源、完全本地运行的 ElevenLabs 替代品——语音克隆、音色设计、视频配音、听写、转写与有声书制作，覆盖 646 种语言。"),
    ("rohitg00/ai-engineering-from-scratch", "https://github.com/rohitg00/ai-engineering-from-scratch", "Python", 59547, 790,
     "AI 工程从零到一：一份系统化的 AI 工程参考手册，20 个阶段、523 节课，覆盖从模型原理到工程落地的完整路径，并提供简体中文等 12 种语言的翻译版本。"),
    ("vercel-labs/scriptc", "https://github.com/vercel-labs/scriptc", "TypeScript", 5464, 102,
     "Vercel Labs 实验项目：TypeScript → 原生编译器。把 TypeScript / JavaScript 编译为带类型的 IR、可读的 C 代码、文本 LLVM IR、汇编与目标文件、原生可执行文件以及 WebAssembly 模块；解析与类型检查复用 TypeScript 编译器，源码形态的输出仅依赖 Node。"),
    ("mvschwarz/openrig", "https://github.com/mvschwarz/openrig", "TypeScript", 1107, 114,
     "OpenRig：多智能体 harness 编排器。用 YAML 定义你的智能体团队，一条命令即可拉起——让 Claude Code 与 Codex 同处一个 rig，作为一个系统统一管理。官方定位是「harness 包装模型，rig 包装你的 harness」，目标是把编码智能体从一堆凌乱的终端会话，变成一个常驻、有组织的团队。"),
    ("dream-num/univer", "https://github.com/dream-num/univer", "TypeScript", 20720, 895,
     "面向 AI 智能体的「Office Harness」：把电子表格、文档、幻灯片、画布、关系表与 PDF 统一收敛到同一个运行时中。"),
    ("willfaust/Madeira", "https://github.com/willfaust/Madeira", "C", 861, 83,
     "Madeira：在未越狱的 iPhone 上运行 Windows PC 游戏。把 Wine（ARM64EC）、负责 x86-64 → ARM64 翻译的 FEX-Emu，以及负责 D3D11 → Metal 的 DXMT 组合起来，以单个 Mach 进程运行在 iOS 上。定位是研究项目而非成品：需要侧载安装、需调试器附加以启用 JIT，且存在按游戏而异的兼容性问题。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 智能体团队编排与企业级管控": ["paperclip"],
    "智能体长期记忆与「会学习」": ["hindsight"],
    "本地语音克隆与音视频配音": ["voicestudio", "语音克隆"],
    "多智能体 Harness 统一编排": ["openrig"],
    "Office 文档智能体运行时": ["univer"],
    "AI 工程系统化学习路径": ["from-scratch", "523"],
    "TypeScript 转原生编译器": ["scriptc", "编译器"],
    "非 AI 项目（iOS 运行 Windows 游戏）": ["madeira"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks. scriptc (a plain compiler) and
# Madeira (a game compatibility layer) are correctly excluded.
_LATIN_KW = ["ai", "agent", "agentic", "llm", "gpt", "claude", "codex",
             "machine learning", "mcp", "skill", "skills", "rag", "model",
             "voice", "research", "decompiler", "generative ui"]
_CJK_KW = ["智能体", "大模型", "模型", "智能", "语音"]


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
    rank1 = REPOS[0]
    if top[0] == rank1[0]:
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，为本轮涨幅冠军。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，为本轮涨幅冠军；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])} 等），是今日绝对主力。</li>')

    second = repos[1]
    third = repos[2]
    ins.append(f'<li><b>三强均破两千</b>：涨星冠军 {top[0]}（+{top[4]:,}）之外，{second[0]}（+{second[4]:,}）与 {third[0]}（+{third[4]:,}）同样突破两千 Stars，三者合计占今日总增量（+{sum(r[4] for r in repos):,}）的 <b>{int((top[4]+second[4]+third[4])/sum(r[4] for r in repos)*100)}%</b>，构成今日绝对第一梯队。</li>')

    ai = sorted([r for r in repos if _ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态继续统治榜单</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖智能体团队编排与企业级管控、智能体长期记忆、本地语音克隆、多智能体 harness 编排、Office 文档智能体运行时、AI 工程学习路径等方向；非 AI 项目仅剩 TypeScript 原生编译器 scriptc 与 iOS 跑 Windows 游戏的编译层 Madeira。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 28)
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
