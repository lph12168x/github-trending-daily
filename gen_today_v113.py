"""Generate GitHub Trending report for 2026-11-28 (v113).

DATA SOURCE (verified this run)
-------------------------------
fetch_trending_curl.py succeeded on the plain DNS route: rc=0, 599,352 chars,
complete document ending in </html>, exactly 16 Box-row articles. Freshness
verified: raw file mtime 2026-11-28 12:31:33 CST > fetch start. Cross-check via
WebFetch: SAME 16 repos, SAME order, SAME stars-today values (1608/922/666/
660/243/822/146/151/725/675/311/530/328/474/836/718); both views +9,815.

CONTENT JUDGMENT
----------------
All 16 repos are exact carry-overs from 11-27 (seventh consecutive all-carryover
issue, identical display order). AI / Agent whitelist reused from v107's
README verification: 11/16. No circumvention/VPN tools, no political
sensitivity. Ghost-Downloader-3 remains included per the 2026-09-30 rule
(general media downloader, proxy mention is an ad only).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-11-28"
TODAY_FMT = "2026年11月28日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("elementalsouls/Claude-BugHunter", "https://github.com/elementalsouls/Claude-BugHunter", "Python", 26278, 1608,
     "Claude-BugHunter：面向 Claude Code 的漏洞挖掘与外部红队技能包——收录 85 个技能、16 个斜杠命令、跨 24 类核心漏洞的 681 个已公开报告模式，并覆盖企业身份与基础设施攻击矩阵。连续第七日在榜，今日 GitHub 原始榜单首位且再度登顶涨幅榜（+1,608），累计 Star 26,278。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 328426, 922,
     "superpowers：久经考验的智能体技能框架与软件开发方法论——把 TDD、代码评审、子智能体协作等实践固化为可组合技能，供 Claude Code、Codex、Cursor 等编码智能体调用。连续第九日在榜，今日涨幅第二（+922），累计 Star 328,426，站稳 32 万。"),
    ("HKUDS/CLI-Anything", "https://github.com/HKUDS/CLI-Anything", "Python", 67080, 666,
     "CLI-Anything：HKUDS 出品的「让所有软件 agent-native」项目——为任意软件自动生成可供 AI 智能体调用的 CLI，配套 CLI-Hub 浏览/安装社区 CLI；演示中智能体借生成的 CLI 完成 CAD 建模、3D 场景、图表、字幕等真实工件。连续第八日在榜，今日涨幅第八（+666），累计 Star 67,080。"),
    ("jingyaogong/minimind", "https://github.com/jingyaogong/minimind", "Python", 72272, 660,
     "minimind：🧠 两小时从零训练一个 6400 万参数的 LLM——中文社区广受欢迎的 LLM 入门实战项目，覆盖数据处理、预训练、SFT 到部署全流程。连续第七日在榜，今日涨幅第九（+660），累计 Star 72,272，站稳 7 万。"),
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 20043, 243,
     "cursor/plugins：Cursor 官方插件规范与官方插件集合——涵盖智能体技能、子智能体、并行云端智能体编排、代码审查，以及 Gmail/Drive/Salesforce/GitHub 等第三方集成，是 Cursor 编码智能体的官方扩展生态。连续第九日在榜，累计 Star 20,043。"),
    ("firecrawl/firecrawl", "https://github.com/firecrawl/firecrawl", "TypeScript", 211778, 822,
     "firecrawl：让智能体更聪明的知识基础设施——一次 API 调用即可完成网页搜索、抓取与结构化抽取，并接入 550+ 数据提供方，是编码智能体获取外部知识的高频底座。连续第七日在榜，今日涨幅第四（+822），累计 Star 211,778，站稳 21 万。"),
    ("nginx/nginx", "https://github.com/nginx/nginx", "C", 33686, 146,
     "nginx：NGINX 开源官方仓库——高性能 HTTP 与反向代理服务器，也是全球使用最广泛的 Web 基础设施之一。连续第七日在榜，累计 Star 33,686。"),
    ("openvinotoolkit/openvino", "https://github.com/openvinotoolkit/openvino", "C++", 12969, 151,
     "openvino：Intel 出品的 OpenVINO 工具包——开源深度学习模型优化与推理部署工具，跨平台加速 AI 推理，配套 Generative AI 与 Model Hub。连续第八日在榜，累计 Star 12,969。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 74523, 725,
     "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 与 Pi 的「编辑部级」示意图设计技能——内置 52 种图表类型，产出零依赖、自包含的 HTML + SVG，无阴影，也没有千篇一律的 Mermaid 味。连续第七日在榜，今日涨幅第五（+725），累计 Star 74,523。"),
    ("mvanhorn/last30days-skill", "https://github.com/mvanhorn/last30days-skill", "Python", 76434, 675,
     "last30days-skill：AI 智能体研究技能——跨 Reddit、X、YouTube、HN、Polymarket 与全网检索任意主题近 30 天动态，并合成有据可查的摘要。连续第十日在榜、今日涨幅第七（+675），累计 Star 76,434。"),
    ("google-labs-code/stitch-skills", "https://github.com/google-labs-code/stitch-skills", "TypeScript", 13634, 311,
     "stitch-skills：Google Labs 官方出品的 Agent Skills 技能库——为 Stitch MCP 服务器设计，每个技能均遵循 Agent Skills 开放标准，可兼容 Antigravity、Gemini CLI、Claude Code、Cursor 等编码智能体。连续第十一日在榜，累计 Star 13,634。"),
    ("mjmirza/app-store-compliance", "https://github.com/mjmirza/app-store-compliance", "Shell", 7994, 530,
     "app-store-compliance：App Store / Google Play 审核合规手册与提交前自动守卫——收录 125 种被拒模式及修复方案、隐私清单与数据安全检查、117 项合规截止日期（EU AI Act、DSA、COPPA、年龄法），并附带面向 AI 编码智能体的技能。连续第七日在榜，今日涨幅第十（+530），累计 Star 7,994，典型「低星高增」。"),
    ("Tracer-Cloud/opensre", "https://github.com/Tracer-Cloud/opensre", "Python", 16180, 328,
     "opensre：开源 CI/CD 可靠性智能体——按 README 为自托管 CLI agent，读取失败的 CI 运行记录、追踪根因并推送修复供人工审阅，可使用自有模型。连续第七日在榜，累计 Star 16,180。"),
    ("toeverything/AFFiNE", "https://github.com/toeverything/AFFiNE", "TypeScript", 79521, 474,
     "AFFiNE：「不止于 Notion 与 Miro」的下一代知识库——把规划、整理与创作合为一体，隐私优先、开源、可定制、开箱即用。连续第七日在榜，累计 Star 79,521，逼近 8 万。"),
    ("XiaoYouChR/Ghost-Downloader-3", "https://github.com/XiaoYouChR/Ghost-Downloader-3", "Python", 19973, 836,
     "Ghost-Downloader-3：「下载器的集大成者」——跨平台通用媒体下载工具，主打弱网环境下的稳定下载与统一体验。属 yt-dlp 一类的通用媒体下载器（README 中的代理服务仅为广告），按 09-30 口径不剔除；连续第七日在榜，今日涨幅第三（+836），累计 Star 19,973。"),
    ("zhouxiaoka/autoclip", "https://github.com/zhouxiaoka/autoclip", "Python", 17670, 718,
     "autoclip：AI 驱动的一键出片工具——本地优先的 AI 剪辑与 MCP Server、零订阅，把播客、访谈、课程等长视频自动剪成短视频，生成字幕、封面与发布文案，适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。连续第七日在榜，今日涨幅第六（+718），累计 Star 17,670。"),
]

CATS = {}

# Explicit whitelist, inherited from v107's README-verified judgment.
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

    # Insight 1: top gainer. Today top gainer == GitHub raw #1 (agreement).
    ins.append(f'<li><b>{top[0].split("/")[-1]} 今日涨星最快，且为 GitHub 原始榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，连续第七日在榜并再度登顶涨幅榜；其 README 维持 85 个技能、16 条斜杠命令与 681 个已公开漏洞报告模式。GitHub 的榜单排序并非按当日涨幅，但今日两者恰好一致；本报告统一按「今日新增 Star」重排，原始榜单首位为 {rank1[0].split("/")[-1]}（+{rank1[4]:,}），与重排后第一名相同。</li>')

    maxc = max(lang_stats.values())
    top_langs = [l for l, c in lang_stats.items() if c == maxc]
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]) if l not in top_langs)
    ins.append(f'<li><b>{"与".join(top_langs)} 以 {maxc}/{len(repos)} 席居首</b>：Python 包揽 Claude-BugHunter、CLI-Anything、minimind、last30days-skill、opensre、Ghost-Downloader-3、autoclip 七席；其余分布：{others}，共 {len(lang_stats)} 种语言（TypeScript 4 / Shell 2 / C、C++、HTML 各 1），无缺色回退。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：Claude-BugHunter（+{top[4]:,}）、superpowers（+{second[4]:,}）与 Ghost-Downloader-3（+{third[4]:,}）领跑，合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>；16 个仓库中仅 1 席单日涨幅破千，长尾由 nginx 的 +{repos[-1][4]:,} 收尾，但全部 16 席均破百，分布相对均衡。</li>')

    delta_pct = int(round(abs(total_today - 10641) / 10641 * 100))
    ins.append(f'<li><b>热度回落约 −{delta_pct}%，仓库数持平 16</b>：今日新增合计 <b>+{total_today:,}</b> Stars（{len(repos)} 个仓库），较上期 11-27（+10,641 / 16 个仓库）回落约 <b>{delta_pct}%</b>；近期走势 11-23 +9,790 → 11-24 +11,791 → 11-25 +12,214 → 11-26 +12,457 → 11-27 +10,641 → 今日 +9,815，连续两日回落但仍站在 9 千档。</li>')

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}</b>：{ai_list}。非 AI 的 5 个为 {non_ai_txt}。口径沿用 11-20 的 README 核验：opensre / diagram-design 计入 AI；app-store-compliance 的 AI 技能为附属功能不计入；Ghost-Downloader-3 属通用媒体下载器，按 09-30 规则不剔除、也不计 AI。</li>')

    ins.append('<li><b>新面孔 0、回归 0、延续 16、掉榜 0——连续第七期「零换手」</b>：今日 16 席与 11-27 <b>完全一致</b>，不仅名单相同，连 GitHub 原始榜单的展示顺序也一字未变，换手率连续第七期为 0%。两个采集视图（原始 HTML 与网页视图）给出的 16 条英文简介亦无变化；今日变动集中在 Star 数值与当日增量，app-store-compliance 维持 125 项被拒模式 / 117 项截止日期，autoclip 维持「本地优先 AI 剪辑 + MCP Server、零订阅」定位。</li>')

    ins.append('<li><b>主题观察：「技能 + 真实工作流」双线延续第七期</b>——<b>Claude-BugHunter</b> 以 85 个漏洞挖掘/红队技能、单日 +1,608 再度登顶，<b>superpowers</b>（+922）把工程方法论固化为可组合技能并升至第二，<b>Ghost-Downloader-3</b>（+836）与 <b>firecrawl</b>（+822）分别代表通用下载工具与 550+ 数据源的知识底座，<b>diagram-design</b> 把 52 种图表类型的编辑部级示意图做成技能（+725）；<b>autoclip</b>（+718）本地一键出片并提供 MCP Server，<b>app-store-compliance</b>（+530）把 125 项被拒模式与 117 项合规截止日期做成提交前守卫，<b>opensre</b>（+328）自动追查 CI 失败，<b>CLI-Anything</b>（+666）让软件 agent-native。中文阵营四席：minimind、Ghost-Downloader-3、autoclip 与 AFFiNE。</li>')

    ins.append('<li><b>里程碑观察</b>：今日 <b>2 个 10 万+ 星仓库</b>——<b>firecrawl 211,778</b> 站稳 21 万、<b>superpowers 328,426</b> 站稳 32 万；<b>AFFiNE 79,521</b> 逼近 8 万，last30days-skill 76,434、diagram-design 74,523、minimind 72,272 构成 7 万梯队，CLI-Anything 67,080 构成 6 万梯队；<b>app-store-compliance 仅 7,994 星却单日 +530</b>，是今日最典型的「低星高增」。今日无 100 万+ 仓库。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 11, 28)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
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
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
