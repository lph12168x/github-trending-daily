#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-28 (v90).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
fetch_trending_curl.py succeeded on its first (plain-DNS) route: rc=0,
580,995 bytes, complete document ending in </html>, exactly 11 Box-row
articles -> today's list is really 11 repos, not a truncation artifact.
Freshness verified: saved-file mtime 12:31 > pre-fetch time.
Cross-check: independent WebFetch (?since=daily) returned the SAME 11
repos, SAME order, SAME stars-today values
(1,395 / 2,830 / 777 / 617 / 1,449 / 1,465 / 951 / 1,165 / 1,598 /
1,204 / 902). Total = +14,353 on both views.
Cumulative star counts: report uses the curl values (freshest source).

CONTENT NOTE
------------
togg53192-cmd/jailbreaks (+902 today, raw list #11) is EXCLUDED: it is a
curated collection of 31 jailbreak prompts targeting 25+ models (system
prompts / persona locks designed to bypass model safety guardrails).
Per the content policy (same family as circumvention / access-evasion
tools) it is dropped from the report. Included: 10 repos, +13,451 today.
No political-sensitivity issues among the rest.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (10/10): every included repo.
  * elayadesign/ai-design-skills -- design skills for AI coding tools.
  * Nutlope/hallmark             -- anti-AI-slop design skill.
  * nightly-labs/openbot         -- desktop workspace for AI teammates.
  * obra/superpowers             -- agentic skills framework & methodology.
  * pbakaus/impeccable           -- design vocabulary for coding agents.
  * makecindy/cindy              -- open-source out-of-the-box AI Agent.
  * gitroomhq/postiz-app         -- agentic social media scheduling.
  * affaan-m/ECC                 -- agent harness optimization system.
  * HKUDS/DeepTutor              -- lifelong personalized AI tutoring.
  * JetBrains/thinkrail          -- JetBrains vibe-coding AI IDE (pi).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-28"
TODAY_FMT = "2026年10月28日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today (verified
# against an independent WebFetch pass), minus the excluded jailbreaks.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("elayadesign/ai-design-skills", "https://github.com/elayadesign/ai-design-skills", "", 9763, 1395,
     "ai-design-skills：面向 AI 编程工具（Claude Code、Cursor、Codex、Windsurf 等）的设计技能合集——每个技能是自包含文件夹、按需安装，首个技能 landing-page-design 覆盖需求访谈、页面结构、转化文案与完整视觉系统（字距、圆角、动效）。设计技能赛道新军、今日 GitHub 原始榜单首位，为本自动化有记录以来首次登榜，累计 Star 9,763。"),
    ("Nutlope/hallmark", "https://github.com/Nutlope/hallmark", "CSS", 39301, 2830,
     "hallmark：面向 Claude Code、Cursor 与 Codex 的「反 AI 味」设计技能——专治 AI 生成界面的千篇一律（AI-slop）。让智能体生成的 UI 拥有真正的设计质感，今日涨星最快，累计 Star 39,301。"),
    ("nightly-labs/openbot", "https://github.com/nightly-labs/openbot", "TypeScript", 2604, 777,
     "openbot：本地优先（local-first）的桌面工作区，用于持久的 AI 队友——为 Codex、Claude、Grok 提供专属工作区、任务队列、文件共享、浏览器控制与智能体间协作。「多智能体协作工作台」方向的早期项目，累计 Star 2,604，值得关注其成长。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 306603, 617,
     "superpowers：obra 的智能体技能框架与软件开发方法论——「An agentic skills framework & software development methodology that works」。智能体方法论的元老级项目，时隔近四个月（上次在榜 7-03）回归，累计 Star 306,603，今日榜单体量第二。"),
    ("pbakaus/impeccable", "https://github.com/pbakaus/impeccable", "Rust", 90840, 1449,
     "impeccable：「让你的 AI harness 更懂设计的设计词汇」——用 polish 与更大胆的版本引导、用 critique 与 audit 审查、在上线前拦截 AI 味产出。与 hallmark 同处设计技能赛道，累计 Star 90,840。"),
    ("makecindy/cindy", "https://github.com/makecindy/cindy", "TypeScript", 7618, 1465,
     "cindy：「Consider it done. 想到，就能做到。」开源、开箱即用的通用 AI Agent——无需复杂配置，装上就能干活（中英双语简介）。通用型开源 Agent 的「开箱即用化」趋势延续，累计 Star 7,618。"),
    ("gitroomhq/postiz-app", "https://github.com/gitroomhq/postiz-app", "TypeScript", 39541, 951,
     "postiz-app：终极 agentic 社交媒体定时发布工具——一个工具管理多平台内容排期。「智能体化（agentic）」正在吞噬各类工具品类，社媒运营也不例外，累计 Star 39,541。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 291032, 1165,
     "ECC：智能体 harness 性能优化系统——涵盖技能、直觉（instincts）、记忆、安全与研究优先开发，适配 Claude Code、Codex、Opencode、Cursor 等。今日榜单上体量最大的项目，累计 Star 已达 291,032。"),
    ("HKUDS/DeepTutor", "https://github.com/HKUDS/DeepTutor", "Python", 46318, 1598,
     "DeepTutor：终身个性化 AI 导师（Lifelong Personalized Tutoring）——港大 HKUDS 团队的智能辅导产品，官网 deeptutor.info 可直接使用。AI 教育线代表项目，时隔约两个半月（上次在榜 8-12）回归榜单，累计 Star 46,318。"),
    ("JetBrains/thinkrail", "https://github.com/JetBrains/thinkrail", "TypeScript", 4210, 1204,
     "thinkrail：JetBrains 官方「与 pi 一起 vibe coding」轻量级真实 IDE——围绕你的工作方式自适应定制。老牌 IDE 巨头入局 vibe coding 赛道的标志性产品，发布后连续在榜，累计 Star 4,210。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体设计技能赛道": ["hallmark", "impeccable", "ai-design-skills"],
    "通用 AI Agent 与协作工作台": ["cindy", "openbot", "thinkrail"],
    "智能体方法论与 harness 优化": ["superpowers", "ECC"],
    "智能体工具化（社媒运营）": ["postiz"],
    "AI 教育": ["DeepTutor"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"elayadesign/ai-design-skills", "Nutlope/hallmark", "nightly-labs/openbot",
            "obra/superpowers", "pbakaus/impeccable", "makecindy/cindy",
            "gitroomhq/postiz-app", "affaan-m/ECC", "HKUDS/DeepTutor",
            "JetBrains/thinkrail"}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    ins = []
    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "无语言"] = lang_stats.get(r[2] or "无语言", 0) + 1
    total_today = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[0]

    ins.append(f'<li><b>{top[0].split("/")[-1]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars；而 GitHub 原始榜单首位是 ai-design-skills（+{rank1[4]:,}）——<b>两者不一致</b>，且原始首位本身并非涨幅冠军。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>')

    top_langs = [l for l, c in lang_stats.items() if c == max(lang_stats.values())]
    lang_repos = [r[0].split("/")[-1] for r in repos if (r[2] or "无语言") in top_langs]
    ins.append(f'<li><b>TypeScript 最为活跃</b>：占据 {lang_stats["TypeScript"]}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos)}），是今日绝对主力语言；其余席位分布：{"、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]) if l != "TypeScript")}，共 {len(lang_stats)} 种语言/无语言标注。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单，合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>，与上期 44% 持平；头部集中度温和，长尾（后 7 名）均低于 +1,200。</li>')

    ins.append(f'<li><b>热度基本持平</b>：今日收录榜单新增合计 <b>+{total_today:,}</b> Stars（10 个仓库），较上期 10-27（+13,863 / 14 个仓库）微降约 {abs(int(round((total_today-13863)/13863*100)))}%，维持在 10-21 以来的高位水位。</li>')

    ins.append(f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}：本期实现「全 AI 覆盖」</b>——明确计入 AI 的是：{"、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)}。另注：原始榜单第 11 位的 togg53192-cmd/jailbreaks（+902）为「针对 25+ 模型的越狱提示词合集」，属绕过 AI 安全防护类内容，按内容口径剔除、不予收录，剔除后全榜仍为 AI 相关。</li>')

    ins.append('<li><b>新面孔 1 个、回归 2 个、延续 7 个</b>：新进 <b>elayadesign/ai-design-skills</b>（AI 编程工具设计技能合集，本自动化记录中首次登榜即夺原始榜单首位）；回归项：<b>obra/superpowers</b>（智能体技能框架与方法论，上次在榜 7-03）、<b>HKUDS/DeepTutor</b>（AI 终身导师，上次在榜 8-12）；延续项：hallmark、openbot、impeccable、cindy、postiz-app、ECC、thinkrail。较上期掉榜 7 个：TradingAgents、SkillSpector、microduck、Agent-Reach、VoiceStudio、huashu-design、andrej-karpathy-skills。</li>')

    ins.append('<li><b>主题观察：设计技能赛道「三连击」+ 元老双回归</b>——设计线 hallmark（反 AI 味）、impeccable（设计词汇）、ai-design-skills（设计技能合集）同日在榜，「给智能体装审美」从单点技能走向系列化/合集化；方法论线 obra/superpowers 与 harness 线 ECC 双双在榜，构成「技能—方法论—harness 优化」的完整栈；教育线 DeepTutor 回归则提示 AI 教育产品在沉寂两个半月后重新获得关注。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 28)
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
    print(f"\nSummary: {len(REPOS)} repos, +{total_stars:,} stars today (excl. jailbreaks +902)")
    print("Top 3 by today stars:")
    for i, r in enumerate(sorted(REPOS, key=lambda x: -x[4])[:3], 1):
        print(f"  #{i} {r[0]} (+{r[4]:,} stars)")
    # Language color sanity check (the TeX lesson: missing colors fall back to #888888).
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
