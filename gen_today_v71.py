#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-29 (v71).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
The plain-DNS route was tried first (it failed); the script fell back through
FALLBACK_IPS and succeeded via `--resolve 140.82.113.3`:
curl rc=0, 547,991 bytes, document ends with </html>, contains exactly
8 `<article class="Box-row">` articles -> today's trending list is 8 repos
(not a truncation).

Freshness was verified (lesson from 2026-09-23): trending_raw.html /
trending.json were deleted BEFORE the fetch and the result checked with
`stat` afterwards -- mtime 12:36:01 vs wall clock 12:36:02.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 8 repos in the SAME order with IDENTICAL "stars today" values. Total
stars drift by a few dozen units between the two views (live counter); this
report uses the curl values.

CONTENT NOTE
------------
No circumvention / access-evasion tools on today's list, so nothing is
dropped -- all 8 repos are reported.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals. TeX and PLSQL were not yet
in LANG_COLORS, so they are added here.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-29"
TODAY_FMT = "2026年09月29日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 44765, 3221,
     "VoiceStudio：开源、完全本地运行的 ElevenLabs 替代品——语音克隆、音色设计、视频配音、听写、转写与有声书制作，覆盖 646 种语言。"),
    ("paperclipai/paperclip", "https://github.com/paperclipai/paperclip", "TypeScript", 93178, 3197,
     "面向团队的 AI 智能体编排开源平台（Node.js 服务 + React 控制台）：把一群智能体当成一家公司来管理——先定义业务目标，再「招聘」团队（CEO、CTO、工程师、设计、市场，任意机器人、任意模型厂商），然后在同一个仪表盘里跟踪任务进度与成本。官方定位一语道破：「OpenClaw 是员工，Paperclip 是公司。」兼容 Claude Code、Codex、Cursor 等。"),
    ("vectorize-io/hindsight", "https://github.com/vectorize-io/hindsight", "Python", 41311, 4561,
     "Hindsight：会「学习」的智能体记忆系统。多数记忆方案只做对话历史召回，Hindsight 的目标是让智能体真正习得而非仅仅记住，并声称在 LongMemEval 长期记忆基准上取得当前最优成绩。核心是 retain / recall / reflect 三种操作，配合记忆银行、心智模型与知识页面；接入方式包括两行代码的 LLM 包装器、MCP 服务器与多种框架集成。"),
    ("NawfalMotii79/PLFM_RADAR", "https://github.com/NawfalMotii79/PLFM_RADAR", "PLSQL", 25825, 158,
     "AERIS-10：开源、低成本的 10.5 GHz 脉冲线性调频（PLFM）相控阵雷达系统，面向高校研究者、无人机开发者与硬核 SDR 爱好者。提供 3 km（8×16 贴片阵列）与 20 km（32×16 波导缝隙阵列）两个版本，支持 ±45° 电子波束扫描；板载 XC7A50T FPGA 完成脉冲压缩、多普勒 FFT、MTI 与 CFAR 处理，STM32F746 负责电源时序与 GPS/IMU，上位机为 Python GUI；硬件采用 CERN-OHL-P、软件采用 MIT 双许可。"),
    ("cs341-illinois/coursebook", "https://github.com/cs341-illinois/coursebook", "TeX", 2596, 195,
     "伊利诺伊大学 CS 341（系统编程）开源教材：把课程讲义、实验与作业整理成一本可自由使用的系统编程入门教科书，采用 LaTeX 撰写、可自行编译，覆盖进程、并发、内存与系统调用等核心主题。"),
    ("byoungd/up", "https://github.com/byoungd/up", "JavaScript", 64904, 327,
     "中文个人成长与学习指南知识库：作者长期整理的「人生进阶指南」，涵盖 AI 学习、英语学习、思维方式与职业成长等主题，是中文技术社区流传较广的一份自学历程沉淀。"),
    ("mvschwarz/openrig", "https://github.com/mvschwarz/openrig", "TypeScript", 1849, 734,
     "OpenRig：多智能体 harness 编排器。用 YAML 定义你的智能体团队，一条命令即可拉起——让 Claude Code 与 Codex 同处一个 rig，作为一个系统统一管理。官方定位是「harness 包装模型，rig 包装你的 harness」，目标是把编码智能体从一堆凌乱的终端会话，变成一个常驻、有组织的团队。"),
    ("dream-num/univer", "https://github.com/dream-num/univer", "TypeScript", 21387, 1099,
     "面向 AI 智能体的「Office Harness」：把电子表格、文档、幻灯片、画布、关系表与 PDF 统一收敛到同一个运行时中。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体长期记忆（会学习）": ["hindsight"],
    "本地语音克隆与 646 语种配音": ["voicestudio"],
    "智能体团队编排与企业级管控": ["paperclip"],
    "Office 文档智能体运行时": ["univer"],
    "多智能体 Harness 统一编排": ["openrig"],
    "非 AI：开源相控阵雷达硬件（AERIS-10）": ["aeris-10", "雷达"],
    "非 AI：大学系统编程开源教材": ["cs341", "教材"],
    "非 AI：中文个人成长知识指南": ["人生进阶"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword:
# byoungd/up carries "AI学习指南" in its upstream blurb but is a general
# personal-growth guide, not an AI project, so keyword matching would misfire.
AI_NAMES = {"vectorize-io/hindsight", "debpalash/VoiceStudio",
            "paperclipai/paperclip", "mvschwarz/openrig", "dream-num/univer"}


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
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，为本轮涨幅冠军。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，是本轮唯一突破四千的涨幅冠军；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])} 等），是今日主力语言。</li>')

    ins.append(f'<li><b>三强合计占八成增量</b>：{top[0]}（+{top[4]:,}）、{second[0]}（+{second[4]:,}）与 {third[0]}（+{third[4]:,}）三者均突破三千 Stars，合计占今日总增量（+{total_today:,}）的 <b>{int((top[4]+second[4]+third[4])/total_today*100)}%</b>。</li>')

    ins.append(f'<li><b>热度继续走高</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，高于 9-28 的 +11,991 与 9-24 的 +7,826，为近期最高的一天。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 生态继续主导榜单</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{ai_names}），覆盖智能体长期记忆、本地语音克隆、智能体团队编排、多智能体 harness 编排与 Office 文档智能体运行时；非 AI 项目 3 个（{non_ai}），分属开源雷达硬件、大学教材与中文学习指南。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 29)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace
    # Languages first seen today; keep the palette authoritative (GitHub linguist).
    base.LANG_COLORS.update({"TeX": "#3D6117", "PLSQL": "#DAD8D8"})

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
