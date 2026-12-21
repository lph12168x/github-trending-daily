#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-23.

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED (and a bug that was caught this run)
--------------------------------------------------------------
2026-09-23 was a bad egress day for github.com: the DNS-resolved IP
(20.205.243.166) timed out, and of the FALLBACK_IPS only 20.27.177.113
answered HTTP 200 -- but its BODY transfer throttled to ~1.3 KB/s, so
--max-time 120 produced a truncated 163 KB file (no Box-row). A parallel
attempt against 140.82.114.3 with --max-time 280 did finish and produced a
COMPLETE document (548,472 bytes, ends with </html>) containing exactly
8 `<article class="Box-row">` articles -> today's trending list really is
8 repos.

BUG FIXED IN fetch_trending_curl.py THIS RUN
--------------------------------------------
The script wrote into a fixed path and then read that same path back to
decide whether the fetch succeeded. On a failed fetch curl leaves the
PREVIOUS run's file untouched, so the script happily reported "ok via dns"
and returned YESTERDAY's page. That is exactly what happened on the first
attempt today (it re-reported the 2026-09-22 roster). The fetch path is now
unlinked before each attempt and the result is validated against mtime.
Lesson: always sanity-check freshness (mtime / expected roster), never trust
the fetch tool's own success report.

Cross-validation: three independent WebFetch passes (global view, plus the
python / typescript / go / rust / javascript language views) agreed with the
raw HTML on all 8 global repos and on every "stars today" value. Note that the
per-language trending pages are SEPARATE lists, not a superset of the global
one, so they must not be merged into the daily roster. No politically
sensitive repos.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-23"
TODAY_FMT = "2026年09月23日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("anthropics/financial-services", "https://github.com/anthropics/financial-services", "Python", 36481, 438,
     "Claude for Financial Services：面向金融服务工作流（投资银行、股票研究、私募股权、财富管理）的参考智能体、技能与数据连接器。同一份源码两种用法——装成 Claude Cowork 插件，或经 Claude Managed Agents API 部署到自有工作流引擎之上，提示词与技能完全一致。"),
    ("agent-substrate/substrate", "https://github.com/agent-substrate/substrate", "Go", 3067, 245,
     "面向自主智能体的开源执行运行时（由 Google 生态贡献者主导，README 声明非 Google 官方支持产品）。为运行数百万个沙箱而生，密度达标准容器运行时的 10 倍；支持 microVM 与 gVisor 等多种沙箱、零信任内核与网络隔离，actor→worker 多路复用实现亚 500ms 恢复、每秒 500+ 次挂起/恢复，并复用 Kubernetes 做基础设施供给与 worker 生命周期管理。"),
    ("dream-num/univer", "https://github.com/dream-num/univer", "TypeScript", 15678, 255,
     "面向 AI 智能体的「Office Harness」：把电子表格、文档、幻灯片、画布、关系表与 PDF 统一收敛到同一个运行时中。"),
    ("davila7/claude-code-templates", "https://github.com/davila7/claude-code-templates", "Python", 31191, 64,
     "用于配置与监控 Claude Code 的命令行工具。"),
    ("google/ax", "https://github.com/google/ax", "Go", 7872, 2305,
     "Google 开源的智能体编排（agentic orchestration）运行时。"),
    ("mvt-project/mvt", "https://github.com/mvt-project/mvt", "Python", 14198, 441,
     "Mobile Verification Toolkit：移动设备取证工具包，用于检测手机是否已被入侵或被监听的迹象。"),
    ("superdesigndev/treg", "https://github.com/superdesigndev/treg", "Python", 2304, 230,
     "面向智能体工具的「OpenRouter」：把各类 agent 工具聚合起来统一调度与路由。"),
    ("browser-use/video-use", "https://github.com/browser-use/video-use", "Python", 25989, 191,
     "用编码智能体（coding agents）来剪辑视频。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体执行运行时 / 沙箱基础设施": ["substrate", "执行运行时"],
    "Office 文档智能体运行时": ["univer", "office harness"],
    "AI 编码智能体配置与监控": ["claude-code-templates", "配置与监控"],
    "智能体编排运行时": ["google/ax", "编排"],
    "智能体工具聚合与路由": ["treg", "openrouter"],
    "AI 视频剪辑": ["video-use", "剪辑视频"],
    "移动设备取证": ["mvt", "取证"],
    "金融服务垂直智能体": ["financial-services", "金融服务"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks. "agentic" added this run so
# google/ax ("Google's open agentic orchestration runtime") is counted, while
# mvt-project/mvt (pure mobile forensics) is correctly excluded.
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
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，是榜单上唯一破两千的项目；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])} 等），是今日绝对主力。</li>')

    runner = repos[1]
    ins.append(f'<li><b>涨势第二、三名</b>：{runner[0]}（+{runner[4]:,}）与 {repos[2][0]}（+{repos[2][4]:,}）紧随其后，与涨星冠军共同构成今日第一梯队。</li>')

    ai = sorted([r for r in repos if _ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态几乎占据整张榜单</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖智能体执行运行时与沙箱基础设施、智能体编排运行时、Office 文档智能体运行时、AI 编码智能体工具链、智能体工具聚合路由、AI 视频剪辑、金融服务垂直智能体等方向；唯一非 AI 项目是移动取证工具 mvt。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 23)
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
