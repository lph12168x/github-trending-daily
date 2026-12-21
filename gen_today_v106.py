"""Generate GitHub Trending report for 2026-11-19 (v106).

DATA SOURCE (all facts below verified this run)
-----------------------------------------------
fetch_trending_curl.py succeeded via plain-DNS direct connection:
rc=0, 624,144 bytes, complete document ending in </html>, exactly
19 Box-row articles. Freshness verified: saved-file mtime epoch
1795062707 > pre-fetch epoch 1795062680 (12:31:19 CST). NOTE: the
fetch script's TSV columns are name / lang / total_stars / forks /
today_stars (forks before today).
Cross-check: independent WebFetch returned the SAME 19 repos, SAME
order, SAME stars-today values (314/389/1059/547/312/237/258/1524/
365/692/266/232/24/822/1108/218/325/40/53). Total = +8,785 on both
views. Cumulative star counts: report uses the curl values (freshest
at fetch time; WebFetch differed by only a few stars).

CONTENT JUDGMENT
----------------
jailbreaks and p-e-w/heretic: NOT on the list today (both absent).
No political-sensitivity issues. No circumvention/VPN/proxy tools.
All 19 repos included, +8,785 today.
READMEs fetched via Contents API (raw) for ambiguous repos:
  * HKUDS/CLI-Anything -- "Making ALL Software Agent-Native"; AI
        agents use generated CLIs for CAD/3D/diagrams; agent-ready
        for Cursor/Claude Code etc. => AI.
  * appwrite/appwrite -- README explicitly "an MCP and agent-first
        platform ... designed for the AI agents in your workflow"
        with hosted MCP server for coding agents => AI.
  * n8n-io/n8n -- README title "The Platform for AI Agents and
        Workflow Automation", AI-Native Automation Platform,
        build and deploy AI agents => AI.
  * openvinotoolkit/openvino -- deep-learning inference optimization
        toolkit = general ML infrastructure (ggml/kornia precedent)
        => NOT counted as AI.
  * punkpeye/awesome-mcp-servers -- curated MCP server collection;
        no language reported by GitHub (labeled "Unknown").

Counted as AI / Agent related (11/19):
  * cursor/plugins          -- Cursor official agent plugin ecosystem.
  * HKUDS/CLI-Anything      -- making all software agent-native.
  * mvanhorn/last30days-skill-- AI agent research skill.
  * NVIDIA/SkillEvaluator   -- framework for evaluating AI agent skills.
  * google-research/paper-orchestra -- multi-agent paper writing.
  * google-labs-code/stitch-skills-- official Agent Skills library.
  * appwrite/appwrite       -- MCP and agent-first cloud platform.
  * obra/superpowers        -- agentic skills framework.
  * affaan-m/ECC            -- agent harness optimization system.
  * n8n-io/n8n              -- platform for AI agents & workflows.
  * punkpeye/awesome-mcp-servers -- MCP server collection (agent tooling).

NOT counted (8):
  * getarcaneapp/arcane -- Docker management UI.
  * nvm-sh/nvm          -- Node version manager.
  * astral-sh/uv        -- Python package/project manager.
  * sveltejs/svelte     -- frontend framework.
  * jquery/jquery       -- JS library.
  * openvinotoolkit/openvino -- general DL inference toolkit (ggml precedent).
  * DeanChensj/jiangshan-map -- historical/cultural map (ziwei-doushu precedent).
  * solidjs/solid       -- UI library.

NEW / RETURNING / DROPPED (vs 2026-11-18, v105)
-----------------------------------------------
Continuations (8): cursor/plugins, last30days-skill, arcane,
  paper-orchestra, stitch-skills, svelte, superpowers, ECC.
Returning (6): CLI-Anything (last 10-20), SkillEvaluator (11-17),
  nvm (11-13), jiangshan-map (11-17), n8n (09-18),
  awesome-mcp-servers (08-31).
New faces (5): uv, jquery, appwrite, openvino, solid -- all verified
  absent from every historical md report via grep.
Dropped (7): Claude-BugHunter, open-code-review, LoopForge, univer,
  ag-ui, plannotator, minimind. Turnover 7/15 = 47%.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-11-19"
TODAY_FMT = "2026年11月19日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today (verified
# against an independent WebFetch pass). All 19 included, no exclusions.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 17289, 314,
     "cursor/plugins：Cursor 官方插件规范与官方插件集合——按 README，涵盖智能体技能、子智能体、并行云端智能体编排、代码审查，以及 Gmail/Drive/Salesforce/GitHub 等第三方集成；是 Cursor 编码智能体的官方扩展生态。连续第二日在榜，累计 Star 17,289，今日位列 GitHub 原始榜单首位（+314，与涨幅冠军不一致，已按新增重排）。"),
    ("HKUDS/CLI-Anything", "https://github.com/HKUDS/CLI-Anything", "Python", 59910, 389,
     "CLI-Anything：HKUDS 出品的「让所有软件 agent-native」项目——为任意软件自动生成可供 AI 智能体调用的 CLI，配套 CLI-Hub 浏览/安装社区 CLI；演示中智能体借生成的 CLI 完成 CAD 建模、3D 场景、图表、字幕等真实工件，支持 Cursor、Claude Code、Pi 等。回归登榜（上次 10-20），累计 Star 59,910。"),
    ("mvanhorn/last30days-skill", "https://github.com/mvanhorn/last30days-skill", "Python", 70174, 1059,
     "last30days-skill：AI 智能体研究技能——跨 Reddit、X、YouTube、HN、Polymarket 与全网检索任意主题近 30 天动态，并合成有据可查的摘要。连续第三日在榜、今日涨幅第三（+1,059），累计 Star 70,174，刚破 7 万。"),
    ("getarcaneapp/arcane", "https://github.com/getarcaneapp/arcane", "Go", 9888, 547,
     "arcane：Modern Docker Management, Designed for Everyone——面向所有人的现代化 Docker 管理工具，简化容器、镜像与卷的日常运维。连续第三日在榜、今日涨幅第六（+547），累计 Star 9,888，逼近 1 万。"),
    ("NVIDIA/SkillEvaluator", "https://github.com/NVIDIA/SkillEvaluator", "Python", 3818, 312,
     "SkillEvaluator：NVIDIA 出品的 AI 智能体技能/插件多层评测框架——质量门槛、语义重叠检测、合成评测数据集生成，以及实测技能如何影响智能体行为的 live agent evaluation。回归登榜（上次 11-17），累计 Star 3,818。"),
    ("nvm-sh/nvm", "https://github.com/nvm-sh/nvm", "Shell", 96169, 237,
     "nvm：Node Version Manager——POSIX 兼容的 bash 脚本，在同一台机器上管理多个 Node.js 版本，是前端/Node 开发者的常青基础设施。回归登榜（上次 11-13），累计 Star 96,169，逼近 10 万。"),
    ("astral-sh/uv", "https://github.com/astral-sh/uv", "Rust", 92274, 258,
     "uv：Astral 出品的极速 Python 包与项目管理工具，用 Rust 编写，兼容 pip/virtualenv/poetry 等既有工作流，是近年 Python 工具链的热门新星。首次登榜，累计 Star 92,274，逼近 10 万。"),
    ("google-research/paper-orchestra", "https://github.com/google-research/paper-orchestra", "Python", 4434, 1524,
     "paper-orchestra：Google Research 出品的多智能体框架——用于自动化 AI 研究论文写作，多个智能体协同完成文献调研与论文产出。连续第三日在榜、今日首登涨幅榜首（+1,524），累计 Star 4,434。"),
    ("google-labs-code/stitch-skills", "https://github.com/google-labs-code/stitch-skills", "TypeScript", 10462, 365,
     "stitch-skills：Google Labs 官方出品的 Agent Skills 技能库——为 Stitch MCP 服务器设计，每个技能均遵循 Agent Skills 开放标准，可兼容 Antigravity、Gemini CLI、Claude Code、Cursor 等编码智能体。连续第四日在榜，累计 Star 10,462，站稳 1 万。"),
    ("sveltejs/svelte", "https://github.com/sveltejs/svelte", "JavaScript", 89654, 692,
     "svelte：Svelte 官方主仓——「为其余人准备的 Web 开发」，编译时框架的代表，把组件编译为极小、无虚拟 DOM 的原生 JS。连续第三日在榜、今日涨幅第五（+692），累计 Star 89,654，逼近 9 万。"),
    ("jquery/jquery", "https://github.com/jquery/jquery", "JavaScript", 60030, 266,
     "jquery：jQuery JavaScript Library——曾定义了前端 DOM 操作时代的经典库，至今仍在大量存量项目中使用。首次登榜，累计 Star 60,030，站稳 6 万。"),
    ("appwrite/appwrite", "https://github.com/appwrite/appwrite", "TypeScript", 58270, 232,
     "appwrite：面向智能体与开发者的开源云后端——按 README 为「MCP and agent-first platform」，内置 Auth、数据库、存储、函数、消息、实时与托管 MCP 服务器，让 Cursor、Claude Code、Codex 等编码智能体可直接操作线上项目。首次登榜，累计 Star 58,270。"),
    ("openvinotoolkit/openvino", "https://github.com/openvinotoolkit/openvino", "C++", 11369, 24,
     "openvino：Intel 出品的 OpenVINO 工具包——开源深度学习模型优化与推理部署工具，跨平台加速 AI 推理，配套 Generative AI 与 Model Hub。首次登榜，累计 Star 11,369。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 321428, 822,
     "superpowers：久经考验的智能体技能框架与软件开发方法论——把 TDD、代码评审、子智能体协作等实践固化为可组合技能，供 Claude Code、Codex、Cursor 等编码智能体调用。连续第二日在榜、今日涨幅第四（+822），累计 Star 321,428，站稳 32 万。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 306663, 1108,
     "ECC：智能体 harness 性能优化系统——为 Claude Code、Codex、Opencode、Cursor 等提供技能、直觉（instincts）、记忆、安全与研究优先的开发范式。连续第二日在榜、今日涨幅第二（+1,108），累计 Star 306,663，站稳 30 万。"),
    ("DeanChensj/jiangshan-map", "https://github.com/DeanChensj/jiangshan-map", "JavaScript", 8111, 218,
     "jiangshan-map：江山时序·中国历史交互地图时间轴（公元前 403 年至今）——覆盖 18 个朝代、198 个疆域快照，含古今地名沿革与古典诗词路线。回归登榜（上次 11-17），累计 Star 8,111。"),
    ("n8n-io/n8n", "https://github.com/n8n-io/n8n", "TypeScript", 211178, 325,
     "n8n：面向 AI 智能体与工作流自动化的公平代码平台——可视化画布结合自定义代码，可自托管或云端部署，内置原生 AI 能力，支持 1,500+ 集成与 400+ 工作流模板。回归登榜（上次 09-18），累计 Star 211,178。"),
    ("solidjs/solid", "https://github.com/solidjs/solid", "TypeScript", 36636, 40,
     "solidjs：Solid 官方主仓——声明式、高效、灵活的 JavaScript UI 库，以细粒度响应式取代虚拟 DOM。首次登榜，累计 Star 36,636。"),
    ("punkpeye/awesome-mcp-servers", "https://github.com/punkpeye/awesome-mcp-servers", "Unknown", 98096, 53,
     "awesome-mcp-servers：精选 MCP（Model Context Protocol）服务器合集——涵盖客户端、远程服务器、教程与各类 Server 实现，是智能体工具生态的常用索引。回归登榜（上次 08-31），累计 Star 98,096，逼近 10 万。"),
]

# Categories for the "主题观察" auto-matching (matched against desc/name).
CATS = {}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"cursor/plugins", "HKUDS/CLI-Anything", "mvanhorn/last30days-skill",
            "NVIDIA/SkillEvaluator", "google-research/paper-orchestra",
            "google-labs-code/stitch-skills", "appwrite/appwrite",
            "obra/superpowers", "affaan-m/ECC", "n8n-io/n8n",
            "punkpeye/awesome-mcp-servers"}

NON_AI_REASON = {
    "getarcaneapp/arcane": "Docker 管理工具，无智能体身份",
    "nvm-sh/nvm": "Node 版本管理器，无 AI 身份",
    "astral-sh/uv": "Python 包/项目管理工具，无 AI 身份",
    "sveltejs/svelte": "前端框架，无 AI 身份",
    "jquery/jquery": "JS 经典库，无 AI 身份",
    "openvinotoolkit/openvino": "通用深度学习推理工具（ggml 先例）",
    "DeanChensj/jiangshan-map": "历史文化地图（ziwei-doushu 先例）",
    "solidjs/solid": "UI 库，无 AI 身份",
}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    ins = []
    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "Unknown"] = lang_stats.get(r[2] or "Unknown", 0) + 1
    total_today = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[0]

    # Insight 1: top gainer. Today: top (paper-orchestra) != raw #1 (cursor/plugins).
    ins.append(f'<li><b>{top[0].split("/")[-1]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，连续第二日在榜并首登涨幅榜首。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序；本日 <b>GitHub 原始榜单首位为 {rank1[0].split("/")[-1]}（+{rank1[4]:,}，重排后今日第 10）</b>，两者不一致，已按新增重排并注明。</li>')

    maxc = max(lang_stats.values())
    top_langs = [l for l, c in lang_stats.items() if c == maxc]
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]) if l not in top_langs)
    ins.append(f'<li><b>{"与".join(top_langs)} 以 {maxc}/{len(repos)} 席居首</b>：TypeScript 包揽 cursor/plugins、stitch-skills、appwrite、n8n、solid 五席；其余分布：{others}，共 {len(lang_stats)} 种语言（Python 4 / JavaScript 4 / Shell 2 / Rust、Go、C++、Unknown 各 1），无缺色回退。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：paper-orchestra（+{top[4]:,}）、ECC（+{second[4]:,}）与 last30days-skill（+{third[4]:,}）领跑今日榜单，合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>；19 个仓库中仅 3 个单日涨幅破千，长尾由 openvino 的 +{repos[-1][4]:,} 收尾，头部集中度中等。</li>')

    delta_pct = int(round(abs(total_today - 12675) / 12675 * 100))
    ins.append(f'<li><b>热度回落约 {delta_pct}%，但仓库数扩容至 19</b>：今日收录榜单新增合计 <b>+{total_today:,}</b> Stars（{len(repos)} 个仓库），较上期 11-18（+12,675 / 15 个仓库）回落约 <b>{delta_pct}%</b>，但仓库数为 11 月以来最多；近期走势 11-14 +4,996 → 11-15 +6,393 → 11-16 +6,475 → 11-17 +9,704 → 11-18 +12,675 → 今日 +8,785，总量回落而覆盖面扩大。</li>')

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}</b>：{ai_list}。非 AI 的 8 个为 {non_ai_txt}。口径说明：appwrite 与 n8n 经 README 核实分别以「MCP and agent-first」与「Platform for AI Agents」为核心定位，计入 AI；openvino 为通用深度学习推理工具（沿用 ggml/kornia 先例）不计入。</li>')

    ins.append('<li><b>新面孔 5 个、回归 6 个、延续 8 个、掉榜 7 个</b>：首次登榜 <b>uv</b>（Python 工具链）、<b>jquery</b>（前端经典）、<b>appwrite</b>（智能体云后端）、<b>openvino</b>（Intel 推理工具）、<b>solid</b>（UI 库）；回归 CLI-Anything（上次 10-20）、SkillEvaluator（11-17）、nvm（11-13）、jiangshan-map（11-17）、n8n（09-18）、awesome-mcp-servers（08-31）；上期掉榜：Claude-BugHunter、open-code-review、LoopForge、univer、ag-ui、plannotator、minimind，换手率 47%。</li>')

    ins.append('<li><b>主题观察：「经典工具回归日」×「智能体技能层」双线并行</b>——今日榜单罕见地涌入一批老牌基础设施：<b>nvm</b>（Node 版本管理）、<b>uv</b>（Rust 写的 Python 包管理）、<b>jquery</b>（前端经典库）、<b>svelte</b>/<b>solid</b>（现代 UI 框架）、<b>openvino</b>（Intel 推理部署）、<b>n8n</b>（工作流自动化）与 <b>appwrite</b>（云后端）同榜，多为首次登榜或久违回归。与此同时智能体技能层继续扩容：<b>paper-orchestra</b>（多智能体写论文，涨星冠军）、<b>SkillEvaluator</b>（NVIDIA 技能评测）、<b>stitch-skills</b>（Google Labs 官方技能）、<b>superpowers</b>/<b>ECC</b>（技能框架/harness）、<b>CLI-Anything</b>（让所有软件 agent-native）与 <b>awesome-mcp-servers</b>，构成「技能生产→评测→工具接入」的完整链条。</li>')

    ins.append('<li><b>里程碑观察</b>：今日有 <b>2 个 30 万+ 星仓库</b>——<b>superpowers 321,428</b>（站稳 32 万）与 <b>ECC 306,663</b>（站稳 30 万）；<b>n8n 211,178</b> 站稳 21 万；<b>awesome-mcp-servers 98,096</b>、<b>nvm 96,169</b>、<b>uv 92,274</b> 三席逼近 10 万；<b>svelte 89,654</b> 逼近 9 万；last30days-skill <b>70,174</b> 刚破 7 万。中文项目 jiangshan-map 8,111。今日无 100 万+ 仓库。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 11, 19)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace
    # Language colors missing from the v26 table (the TeX lesson: runtime
    # patches do not persist -- re-apply every time these languages appear).
    # Today's languages: TypeScript / Python / JavaScript / Shell / Rust /
    # Go / C++ / Unknown -- all present in v26's LANG_COLORS (Unknown exists).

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
    # Language color sanity check (the TeX lesson: missing colors fall back to #888888).
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
