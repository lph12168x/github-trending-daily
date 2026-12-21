"""Generate GitHub Trending report for 2026-11-20 (v107).

DATA SOURCE (all facts below verified this run)
-----------------------------------------------
fetch_trending_curl.py succeeded via plain-DNS direct connection:
rc=0, 598,576 bytes, complete document ending in </html>, exactly
16 Box-row articles. Freshness verified: raw file mtime 12:31:37
CST > pre-fetch time (fetch started 12:31:20). NOTE: the fetch
script's TSV columns are name / lang / total_stars / forks /
today_stars (forks before today).
Cross-check: independent WebFetch returned the SAME 16 repos, SAME
order, SAME stars-today values (1349/2028/898/238/384/825/73/246/
271/954/302/377/38/182/341/126). Total = +8,632 on both views.
Report uses the curl values (freshest at fetch time; WebFetch
differed by only a few cumulative stars).

CONTENT JUDGMENT
----------------
jailbreaks and p-e-w/heretic: NOT on the list today. No political
sensitivity. No circumvention/VPN/proxy client tools.
  * XiaoYouChR/Ghost-Downloader-3 -- a general purpose media
        downloader (yt-dlp class), README only carries a proxy
        advertisement; per 2026-09-30 rule general downloaders
        are NOT excluded. Included.
All 16 repos included, +8,632 today.
READMEs fetched via Contents API (raw) for ambiguous repos:
  * Tracer-Cloud/opensre -- "CLI agent that reads the failed run,
        traces the cause and pushes a fix"; self-hosted with own
        models => AI.
  * cathrynlavery/diagram-design -- "An agent skill that draws
        diagrams as one self-contained HTML + SVG file" => AI.
  * mjmirza/app-store-compliance -- App Store / Play rejection
        playbook; the AI coding-agent skill is a bundled feature
        (Veyra-NRVideo precedent) => NOT counted as AI.
  * XiaoYouChR/Ghost-Downloader-3 -- general downloader => NOT AI.

Counted as AI / Agent related (11/16):
  * elementalsouls/Claude-BugHunter -- Claude Code red-team skill bundle.
  * obra/superpowers                -- agentic skills framework.
  * HKUDS/CLI-Anything              -- making all software agent-native.
  * jingyaogong/minimind            -- LLM training / research project.
  * cursor/plugins                  -- Cursor official plugin ecosystem.
  * firecrawl/firecrawl             -- knowledge infrastructure for agents.
  * cathrynlavery/diagram-design    -- agent skill for editorial diagrams.
  * mvanhorn/last30days-skill       -- AI agent research skill.
  * google-labs-code/stitch-skills  -- official Agent Skills library.
  * Tracer-Cloud/opensre            -- CLI agent for CI/CD reliability.
  * zhouxiaoka/autoclip             -- AI video clipping desktop tool.

NOT counted (5):
  * nginx/nginx                     -- general web server.
  * openvinotoolkit/openvino        -- general DL inference toolkit (ggml precedent).
  * mjmirza/app-store-compliance    -- compliance playbook; AI skill is bundled.
  * toeverything/AFFiNE             -- knowledge base / planning workspace.
  * XiaoYouChR/Ghost-Downloader-3   -- general media downloader.

NEW / RETURNING / DROPPED (vs 2026-11-19, v106)
-----------------------------------------------
Continuations (6): superpowers, CLI-Anything, cursor/plugins,
  openvino, last30days-skill, stitch-skills.
Returning (5): Claude-BugHunter (last 11-18), minimind (11-18),
  diagram-design (10-14), firecrawl/firecrawl (08-11),
  autoclip (09-22).
New faces (5): nginx, app-store-compliance, opensre, AFFiNE,
  Ghost-Downloader-3 -- all verified absent from every historical
  md report via grep.
Dropped (13): arcane, SkillEvaluator, nvm, uv, paper-orchestra,
  svelte, jquery, appwrite, ECC, jiangshan-map, n8n, solid,
  awesome-mcp-servers. Turnover 13/19 = 68%.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-11-20"
TODAY_FMT = "2026年11月20日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today (verified
# against an independent WebFetch pass). All 16 included, no exclusions.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("elementalsouls/Claude-BugHunter", "https://github.com/elementalsouls/Claude-BugHunter", "Python", 12778, 1349,
     "Claude-BugHunter：面向 Claude Code 的漏洞挖掘与外部红队技能包——82 个技能、15 个斜杠命令，收录跨 24 类核心漏洞的 681 个已公开报告模式，并覆盖企业身份与基础设施攻击矩阵。回归登榜（上次 11-18），今日 GitHub 原始榜单首位（+1,349，按新增重排后第二），累计 Star 12,778。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 322216, 2028,
     "superpowers：久经考验的智能体技能框架与软件开发方法论——把 TDD、代码评审、子智能体协作等实践固化为可组合技能，供 Claude Code、Codex、Cursor 等编码智能体调用。连续第三日在榜、今日涨星冠军（+2,028），累计 Star 322,216，站稳 32 万。"),
    ("HKUDS/CLI-Anything", "https://github.com/HKUDS/CLI-Anything", "Python", 60686, 898,
     "CLI-Anything：HKUDS 出品的「让所有软件 agent-native」项目——为任意软件自动生成可供 AI 智能体调用的 CLI，配套 CLI-Hub 浏览/安装社区 CLI；演示中智能体借生成的 CLI 完成 CAD 建模、3D 场景、图表、字幕等真实工件。连续第二日在榜、今日涨幅第四（+898），累计 Star 60,686。"),
    ("jingyaogong/minimind", "https://github.com/jingyaogong/minimind", "Python", 67072, 238,
     "minimind：🧠 用 2 小时从零训练一个 6400 万参数的 LLM——中文社区广受欢迎的 LLM 入门实战项目，覆盖数据处理、预训练、SFT 到部署全流程。回归登榜（上次 11-18），累计 Star 67,072。"),
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 17604, 384,
     "cursor/plugins：Cursor 官方插件规范与官方插件集合——按 README，涵盖智能体技能、子智能体、并行云端智能体编排、代码审查，以及 Gmail/Drive/Salesforce/GitHub 等第三方集成，是 Cursor 编码智能体的官方扩展生态。连续第三日在榜，累计 Star 17,604。"),
    ("firecrawl/firecrawl", "https://github.com/firecrawl/firecrawl", "TypeScript", 204410, 825,
     "firecrawl：让智能体更聪明的知识基础设施——一次 API 调用即可完成网页搜索、抓取与结构化抽取，并接入 550+ 数据提供方，是编码智能体获取外部知识的高频底座。回归登榜（上次 08-11），今日涨幅第五（+825），累计 Star 204,410，站稳 20 万。"),
    ("nginx/nginx", "https://github.com/nginx/nginx", "C", 32383, 73,
     "nginx：NGINX 开源官方仓库——高性能 HTTP 与反向代理服务器，也是全球使用最广泛的 Web 基础设施之一。全历史首次登榜，累计 Star 32,383。"),
    ("openvinotoolkit/openvino", "https://github.com/openvinotoolkit/openvino", "C++", 11598, 246,
     "openvino：Intel 出品的 OpenVINO 工具包——开源深度学习模型优化与推理部署工具，跨平台加速 AI 推理，配套 Generative AI 与 Model Hub。连续第二日在榜，累计 Star 11,598。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 68767, 271,
     "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 与 Pi 的「编辑部级」示意图设计技能——内置 45 种图表类型，产出零依赖、自包含的 HTML + SVG，无阴影，也没有千篇一律的 Mermaid 味。回归登榜（上次 10-14），累计 Star 68,767。"),
    ("mvanhorn/last30days-skill", "https://github.com/mvanhorn/last30days-skill", "Python", 70922, 954,
     "last30days-skill：AI 智能体研究技能——跨 Reddit、X、YouTube、HN、Polymarket 与全网检索任意主题近 30 天动态，并合成有据可查的摘要。连续第四日在榜、今日涨幅第三（+954），累计 Star 70,922，站稳 7 万。"),
    ("google-labs-code/stitch-skills", "https://github.com/google-labs-code/stitch-skills", "TypeScript", 10782, 302,
     "stitch-skills：Google Labs 官方出品的 Agent Skills 技能库——为 Stitch MCP 服务器设计，每个技能均遵循 Agent Skills 开放标准，可兼容 Antigravity、Gemini CLI、Claude Code、Cursor 等编码智能体。连续第五日在榜，累计 Star 10,782，站稳 1 万。"),
    ("mjmirza/app-store-compliance", "https://github.com/mjmirza/app-store-compliance", "Shell", 1982, 377,
     "app-store-compliance：App Store / Google Play 审核合规手册与提交前自动守卫——按 README 收录 117 种被拒模式及修复方案、隐私清单与数据安全检查、95 项合规截止日期（EU AI Act、DSA、COPPA、年龄法），并附带面向 AI 编码智能体的技能。全历史首次登榜，累计 Star 1,982。"),
    ("Tracer-Cloud/opensre", "https://github.com/Tracer-Cloud/opensre", "Python", 13206, 38,
     "opensre：开源 CI/CD 可靠性智能体——按 README 为自托管 CLI agent，读取失败的 CI 运行记录、追踪根因并推送修复供人工审阅，可使用自有模型。全历史首次登榜，累计 Star 13,206。"),
    ("toeverything/AFFiNE", "https://github.com/toeverything/AFFiNE", "TypeScript", 75265, 182,
     "AFFiNE：「不止于 Notion 与 Miro」的下一代知识库——把规划、整理与创作合为一体，隐私优先、开源、可定制、开箱即用。全历史首次登榜，累计 Star 75,265。"),
    ("XiaoYouChR/Ghost-Downloader-3", "https://github.com/XiaoYouChR/Ghost-Downloader-3", "Python", 12945, 341,
     "Ghost-Downloader-3：「下载器的集大成者」——跨平台通用媒体下载工具，主打弱网环境下的稳定下载与统一体验。属 yt-dlp 一类的通用媒体下载器（README 中的代理服务仅为广告），累计 Star 12,945，全历史首次登榜。"),
    ("zhouxiaoka/autoclip", "https://github.com/zhouxiaoka/autoclip", "Python", 11443, 126,
     "autoclip：AI 驱动的一键出片工具——把播客、访谈、课程等长视频自动剪成短视频，生成字幕、封面与发布文案，适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。回归登榜（上次 09-22），累计 Star 11,443。"),
]

# Categories for the "主题观察" auto-matching (matched against desc/name).
CATS = {}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"elementalsouls/Claude-BugHunter", "obra/superpowers",
            "HKUDS/CLI-Anything", "jingyaogong/minimind", "cursor/plugins",
            "firecrawl/firecrawl", "cathrynlavery/diagram-design",
            "mvanhorn/last30days-skill", "google-labs-code/stitch-skills",
            "Tracer-Cloud/opensre", "zhouxiaoka/autoclip"}

NON_AI_REASON = {
    "nginx/nginx": "通用 Web 服务器，无 AI 身份",
    "openvinotoolkit/openvino": "通用深度学习推理工具（ggml 先例）",
    "mjmirza/app-store-compliance": "应用商店合规手册，AI 技能为附属功能（Veyra-NRVideo 先例）",
    "toeverything/AFFiNE": "知识库/协作工作区，本体非 AI（univer 先例）",
    "XiaoYouChR/Ghost-Downloader-3": "通用媒体下载器，无 AI 身份",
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

    # Insight 1: top gainer. Today: top (superpowers) != raw #1 (Claude-BugHunter).
    ins.append(f'<li><b>{top[0].split("/")[-1]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，连续第三日在榜并登顶涨幅榜。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序；本日 <b>GitHub 原始榜单首位为 {rank1[0].split("/")[-1]}（+{rank1[4]:,}，重排后今日第 2）</b>，两者不一致，已按新增重排并注明。</li>')

    maxc = max(lang_stats.values())
    top_langs = [l for l, c in lang_stats.items() if c == maxc]
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]) if l not in top_langs)
    ins.append(f'<li><b>{"与".join(top_langs)} 以 {maxc}/{len(repos)} 席居首</b>：Python 包揽 Claude-BugHunter、CLI-Anything、minimind、last30days-skill、opensre、Ghost-Downloader-3、autoclip 七席；其余分布：{others}，共 {len(lang_stats)} 种语言（TypeScript 4 / Shell 2 / C、C++、HTML 各 1），无缺色回退。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：superpowers（+{top[4]:,}）、Claude-BugHunter（+{second[4]:,}）与 last30days-skill（+{third[4]:,}）领跑今日榜单，合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>；16 个仓库中仅 2 个单日涨幅破千，长尾由 opensre 的 +{repos[-1][4]:,} 收尾，头部集中度中等。</li>')

    delta_pct = int(round(abs(total_today - 8785) / 8785 * 100))
    ins.append(f'<li><b>热度基本持平（约 -{delta_pct}%），仓库数 19→16</b>：今日收录榜单新增合计 <b>+{total_today:,}</b> Stars（{len(repos)} 个仓库），较上期 11-19（+8,785 / 19 个仓库）微降约 <b>{delta_pct}%</b>；近期走势 11-15 +6,393 → 11-16 +6,475 → 11-17 +9,704 → 11-18 +12,675 → 11-19 +8,785 → 今日 +8,632，总量站稳 8K 档而覆盖面收窄。</li>')

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}</b>：{ai_list}。非 AI 的 5 个为 {non_ai_txt}。口径说明：opensre 与 diagram-design 经 README 核实分别以「CLI agent for CI/CD」与「agent skill」为核心定位，计入 AI；app-store-compliance 的 AI 技能为合规手册的附属功能，沿用 Veyra-NRVideo 先例不计入；Ghost-Downloader-3 为 yt-dlp 类通用媒体下载器，按 09-30 规则剔除口径不剔除。</li>')

    ins.append('<li><b>新面孔 5 个、回归 5 个、延续 6 个、掉榜 13 个</b>：首次登榜 <b>nginx</b>（Web 基础设施常青树）、<b>app-store-compliance</b>（应用商店合规手册）、<b>opensre</b>（CI/CD 可靠性智能体）、<b>AFFiNE</b>（开源知识库）、<b>Ghost-Downloader-3</b>（通用下载器）；回归 Claude-BugHunter（上次 11-18）、minimind（11-18）、diagram-design（10-14）、firecrawl（08-11）、autoclip（09-22）；上期掉榜：arcane、SkillEvaluator、nvm、uv、paper-orchestra、svelte、jquery、appwrite、ECC、jiangshan-map、n8n、solid、awesome-mcp-servers，换手率 68%。</li>')

    ins.append('<li><b>主题观察：「技能回归」×「智能体走向真实工作流」</b>——上期爆发后，今日榜单出现一批技能类老面孔回归：<b>Claude-BugHunter</b>（漏洞挖掘/红队 82 技能，原始榜首）、<b>diagram-design</b>（编辑部级图表技能）、<b>superpowers</b>/<b>stitch-skills</b>/<b>last30days-skill</b> 延续在榜；同时智能体开始接管具体工作流：<b>opensre</b> 自动追查 CI 失败并推修复、<b>autoclip</b> 一键长视频转短视频、<b>firecrawl</b> 提供 550+ 数据源的知识底座、<b>CLI-Anything</b> 让任意软件 agent-native。中文阵营四席：minimind、Ghost-Downloader-3、autoclip 与 AFFiNE。</li>')

    ins.append('<li><b>里程碑观察</b>：今日有 <b>2 个 10 万+ 星仓库</b>——<b>superpowers 322,216</b>（站稳 32 万）与 <b>firecrawl 204,410</b>（站稳 20 万）；<b>AFFiNE 75,265</b> 与 <b>last30days-skill 70,922</b> 分别站稳 7 万档；<b>diagram-design 68,767</b>、<b>minimind 67,072</b>、<b>CLI-Anything 60,686</b> 构成 6 万档梯队；新登榜的 nginx 仅 32,383 星，属「低星高增」的基础设施首秀。今日无 100 万+ 仓库。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 11, 20)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace
    # Language colors missing from the v26 table (the TeX lesson: runtime
    # patches do not persist -- re-apply every time these languages appear).
    # Today's languages: Python / TypeScript / Shell / C / C++ / HTML --
    # all present in v26's LANG_COLORS, no patch needed.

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
