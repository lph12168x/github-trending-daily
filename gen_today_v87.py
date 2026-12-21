#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-23 (v87).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
fetch_trending_curl.py reported UNREACHABLE (its 6 built-in routes all
failed, per the 2026-10-16 lesson). Manual per-IP scan showed
140.82.112.3 / 140.82.114.3 / 140.82.116.3 alive; full page fetched via
--resolve github.com:443:140.82.112.3 (rc=0, 560,716 bytes, complete
document ending in </html>, exactly 9 Box-row articles -> today's list
is really 9 repos, not a truncation artifact).
Cross-check: independent WebFetch (?since=daily) returned the SAME 9
repos, SAME order, SAME stars-today values
(287 / 303 / 1,948 / 2,979 / 1,408 / 693 / 101 / 177 / 119).
Total = +8,015.
Cumulative star counts: report uses the curl values (freshest source).

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool
on today's list -- all 9 repos are reported, nothing dropped.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (5/9):
  * cloudflare/security-audit-skill  -- coding-agent security audit skill.
  * DietrichGebert/ponytail          -- AI-agent code-generation philosophy.
  * Graphify-Labs/graphify           -- codebase -> knowledge-graph skill
                                        for Claude Code / Cursor / Codex /
                                        Gemini CLI.
  * anthropics/knowledge-work-plugins-- Claude Cowork knowledge-worker plugins.
  * luongnv89/claude-howto           -- visual guide to Claude Code (agent
                                        ecosystem learning resource).

NOT counted (4/9):
  * php/php-src         -- language interpreter infrastructure.
  * supabase/supabase   -- Postgres dev platform (mentions AI apps but the
                           product itself is a BaaS; per the dbx/openship
                           precedent).
  * fastapi/fastapi     -- Python web framework.
  * Meloong-Git/PCL     -- Minecraft launcher.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-23"
TODAY_FMT = "2026年10月23日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today (verified
# against an independent WebFetch pass).
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("php/php-src", "https://github.com/php/php-src", "C", 41163, 287,
     "php-src：PHP 解释器本体——PHP 语言的官方实现与解释器源码仓库，维护着从 Zend 引擎到标准库的全部核心代码。老牌语言基础设施罕见登上 Trending，这类「语言运行时」项目登榜通常对应大版本发布或重要 RFC 合并带来的关注度脉冲，累计 Star 41,163。"),
    ("anthropics/knowledge-work-plugins", "https://github.com/anthropics/knowledge-work-plugins", "Python", 31612, 303,
     "knowledge-work-plugins：Anthropic 官方开源的知识工作者插件库，主要面向 Claude Cowork 场景使用。把 Anthropic 的智能体能力从编码延伸到更广泛的知识工作，官方生态持续扩张的信号。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 173497, 1948,
     "ponytail：「让你的 AI 智能体像房间里最懒的资深工程师那样思考——最好的代码是你永远不必写的代码」。一套反过度工程的智能体编码哲学/提示词框架，用「懒惰」约束智能体的产出规模。累计 Star 已达 173,497，在「如何驾驭智能体写代码」这条赛道上自成一家。"),
    ("cloudflare/security-audit-skill", "https://github.com/cloudflare/security-audit-skill", "JavaScript", 39592, 2979,
     "security-audit-skill：Cloudflare 官方的编码智能体安全审计技能——对代码库执行多阶段安全审计，产出经独立验证、机器可读的审计发现。智能体不只写代码，还要对产出负责：把「安全审计」做成智能体技能（skill）是 AI 安全工程化的标志性方向。今日以 +2,979 涨星居首，重返榜单即登顶。"),
    ("Graphify-Labs/graphify", "https://github.com/Graphify-Labs/graphify", "Python", 132966, 1408,
     "graphify：把任意代码库——连同其文档、SQL Schema、配置文件与 PDF——转换成可查询的知识图谱；提供 /graphify 技能，支持 Claude Code、Cursor、Codex 与 Gemini CLI。采用本地确定性 AST 解析、每条边都可解释、不依赖向量库。当智能体需要「理解整个代码库」时，知识图谱是比向量检索更精确的底座，累计 Star 已达 132,966。"),
    ("supabase/supabase", "https://github.com/supabase/supabase", "TypeScript", 113488, 693,
     "Supabase：「Postgres 开发平台」——给你一个专属 Postgres 数据库来构建 Web、移动与 AI 应用，认证、文件存储、边缘函数、实时订阅等后端全家桶开箱即用。开源 BaaS（后端即服务）赛道的事实标准之一，累计 Star 113,488；本次登榜是本自动化有记录以来该项目的首次亮相。"),
    ("fastapi/fastapi", "https://github.com/fastapi/fastapi", "Python", 103754, 101,
     "FastAPI：高性能、易学、编码迅速、生产就绪的 Python Web 框架，凭借类型标注驱动的自动文档与异步支持成为现代 Python API 开发的默认选择之一。累计 Star 103,754 的老牌基础设施，本次登榜属少见的基础框架热度回归。"),
    ("luongnv89/claude-howto", "https://github.com/luongnv89/claude-howto", "Python", 43226, 177,
     "claude-howto：Claude Code 的可视化、示例驱动学习指南——从基础概念到高级智能体用法，附大量可直接复制粘贴的模板，强调「拿来即用」的即时价值。今日新面孔：智能体生态的「教学层」也开始形成独立项目，累计 Star 43,226。"),
    ("Meloong-Git/PCL", "https://github.com/Meloong-Git/PCL", "Visual Basic .NET", 8703, 119,
     "PCL（Plain Craft Launcher）：Minecraft 启动器，用 Visual Basic .NET 编写，是国内广受欢迎的 MC 启动器之一。今日新面孔：游戏工具链方向；Visual Basic .NET 语言登上 Trending 极为罕见，为本自动化记录中首次出现该语言。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体技能生态（安全审计 / 知识工作 / 代码理解）": ["security-audit-skill", "knowledge-work-plugins", "graphify", "知识图谱"],
    "智能体编码哲学": ["ponytail", "最懒"],
    "Claude Code 学习资源": ["claude-howto", "学习指南"],
    "Web 框架与后端平台": ["supabase", "fastapi"],
    "语言运行时与解释器": ["php-src", "解释器"],
    "游戏工具链": ["PCL", "启动器"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"cloudflare/security-audit-skill", "DietrichGebert/ponytail",
            "Graphify-Labs/graphify", "anthropics/knowledge-work-plugins",
            "luongnv89/claude-howto"}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "无语言"] = lang_stats.get(r[2] or "无语言", 0) + 1
    max_cnt = max(lang_stats.values())
    top_langs = sorted([l for l, c in lang_stats.items() if c == max_cnt])
    total_today = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[0]

    if top[0] == rank1[0]:
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，为今日最高（GitHub 原始榜单首位与其一致，合并表述场景）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars；GitHub 原始榜单首位同为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    # language distribution
    if len(top_langs) > 1:
        lang_repos = [r[0].split("/")[-1] for r in repos if (r[2] or "无语言") in top_langs]
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        lang_repos = [r[0].split("/")[-1] for r in repos if (r[2] or "无语言") in top_langs]
        others = "、".join(f"{l}（{lang_stats[l]}）" for l in sorted(lang_stats, key=lambda x: -lang_stats[x]) if l != top_langs[0])
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])}），是今日绝对主力语言；其余席位分布：{others}。</li>')
    lang_line = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    ins.append(f'<li><b>今日榜单覆盖 {len(lang_stats)} 种语言</b>：{lang_line}。其中 <b>Visual Basic .NET</b> 为本自动化有记录以来首次出现——Meloong-Git/PCL（Minecraft 启动器）是今日最「复古」的技术栈。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单，合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>，较上期 49% 明显回升；其余 6 个仓库单日增量均低于 +700，呈「头部集中、长尾平淡」格局，本期没有单一霸榜巨无霸。</li>')

    ins.append(f'<li><b>热度继续回落</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，较上期 10-21（+14,693）回落约 {int(round((14693-total_today)/14693*100))}%，为 <b>9 月 24 日（+7,826）以来最低单日增量</b>（10-22 无记录，自动化未触发）。榜单规模 {len(repos)} 个（上期 15 个）。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(ai)}/{len(repos)}</b>：明确计入 AI 的是 {ai_names}。口径说明：supabase 简介虽提及「构建 AI 应用」，但本体是 Postgres 开发平台（BaaS），按 dbx/openship 先例不计入 AI；ponytail 虽是「编码哲学」但本体就是约束 AI 智能体行为，计入 Agent 生态；claude-howto 是 Claude Code 的教学资源，计入 Agent 生态。判定口径：本行已明示名单，读者可自行复算。</li>')

    ins.append('<li><b>新面孔 5 个、延续 4 个</b>：新进 <b>php/php-src</b>（PHP 解释器本体）、<b>supabase/supabase</b>（Postgres 开发平台）、<b>fastapi/fastapi</b>（Python Web 框架）、<b>Meloong-Git/PCL</b>（Minecraft 启动器）、<b>luongnv89/claude-howto</b>（Claude Code 可视化指南）——其中 4 个是多年沉淀的「经典基础设施」项目，在本自动化 100 期记录中均属首次登榜；延续项（隔 10-22 无记录）：security-audit-skill、ponytail、graphify、knowledge-work-plugins。较上期掉榜 11 个：ai-job-search、orca、opencode、ComfyUI、ruflo、agency-agents、headroom、Kronos、vllm、wshobson/agents、agentic-awesome-skills。</li>')

    ins.append('<li><b>主题观察：经典基础设施与智能体生态同榜</b>——本期 9 个仓库中 4 个是十年量级的老牌基础项目（php-src、supabase、fastapi、PCL），5 个来自智能体技能/教学生态。上期「技能层全面爆发」的势头降温，榜单结构回归「基础设施 + 智能体」的混合形态；头部三强（security-audit-skill、ponytail、graphify）仍全部来自智能体生态，说明智能体赛道依旧是涨星主引擎。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 23)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace
    # New language color today (GitHub official): Visual Basic .NET
    base.LANG_COLORS = {**base.LANG_COLORS, "Visual Basic .NET": "#945db7"}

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
