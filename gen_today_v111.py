"""Generate GitHub Trending report for 2026-11-26 (v111).

DATA SOURCE (verified this run)
-------------------------------
fetch_trending_curl.py succeeded on the plain DNS route: rc=0, 598,531 chars,
complete document ending in </html>, exactly 16 Box-row articles. Freshness
verified: raw file mtime 2026-11-26 12:31:57 CST > fetch start. Cross-check via
WebFetch: SAME 16 repos, SAME order, SAME stars-today values (1652/903/1106/
826/416/1135/176/191/1141/945/355/858/348/574/951/880); both views +12,457.

CONTENT JUDGMENT
----------------
All 16 repos are exact carry-overs from 11-25 (fifth consecutive all-carryover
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

TODAY_STR = "2026-11-26"
TODAY_FMT = "2026年11月26日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("elementalsouls/Claude-BugHunter", "https://github.com/elementalsouls/Claude-BugHunter", "Python", 23240, 1652,
     "Claude-BugHunter：面向 Claude Code 的漏洞挖掘与外部红队技能包——今日 README 已更新为 85 个技能、16 个斜杠命令，收录跨 24 类核心漏洞的 681 个已公开报告模式，并覆盖企业身份与基础设施攻击矩阵。连续第五日在榜，今日 GitHub 原始榜单首位且再度登顶涨幅榜（+1,652），累计 Star 23,240。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 326751, 903,
     "superpowers：久经考验的智能体技能框架与软件开发方法论——把 TDD、代码评审、子智能体协作等实践固化为可组合技能，供 Claude Code、Codex、Cursor 等编码智能体调用。连续第七日在榜，今日涨幅第七（+903），累计 Star 326,751，站稳 32 万。"),
    ("HKUDS/CLI-Anything", "https://github.com/HKUDS/CLI-Anything", "Python", 65808, 1106,
     "CLI-Anything：HKUDS 出品的「让所有软件 agent-native」项目——为任意软件自动生成可供 AI 智能体调用的 CLI，配套 CLI-Hub 浏览/安装社区 CLI；演示中智能体借生成的 CLI 完成 CAD 建模、3D 场景、图表、字幕等真实工件。连续第六日在榜，今日涨幅第四（+1,106），累计 Star 65,808。"),
    ("jingyaogong/minimind", "https://github.com/jingyaogong/minimind", "Python", 71132, 826,
     "minimind：🧠 两小时从零训练一个 6400 万参数的 LLM——中文社区广受欢迎的 LLM 入门实战项目，覆盖数据处理、预训练、SFT 到部署全流程。连续第五日在榜，今日涨幅第十（+826），累计 Star 71,132，站稳 7 万。"),
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 19582, 416,
     "cursor/plugins：Cursor 官方插件规范与官方插件集合——涵盖智能体技能、子智能体、并行云端智能体编排、代码审查，以及 Gmail/Drive/Salesforce/GitHub 等第三方集成，是 Cursor 编码智能体的官方扩展生态。连续第七日在榜，累计 Star 19,582。"),
    ("firecrawl/firecrawl", "https://github.com/firecrawl/firecrawl", "TypeScript", 210201, 1135,
     "firecrawl：让智能体更聪明的知识基础设施——一次 API 调用即可完成网页搜索、抓取与结构化抽取，并接入 550+ 数据提供方，是编码智能体获取外部知识的高频底座。连续第五日在榜，今日涨幅第三（+1,135），累计 Star 210,201，站稳 21 万。"),
    ("nginx/nginx", "https://github.com/nginx/nginx", "C", 33403, 176,
     "nginx：NGINX 开源官方仓库——高性能 HTTP 与反向代理服务器，也是全球使用最广泛的 Web 基础设施之一。连续第五日在榜，累计 Star 33,403。"),
    ("openvinotoolkit/openvino", "https://github.com/openvinotoolkit/openvino", "C++", 12684, 191,
     "openvino：Intel 出品的 OpenVINO 工具包——开源深度学习模型优化与推理部署工具，跨平台加速 AI 推理，配套 Generative AI 与 Model Hub。连续第六日在榜，累计 Star 12,684。"),
    ("cathrynlavery/diagram-design", "https://github.com/cathrynlavery/diagram-design", "HTML", 73195, 1141,
     "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid、Qoder 与 Pi 的「编辑部级」示意图设计技能——内置 52 种图表类型，产出零依赖、自包含的 HTML + SVG，无阴影，也没有千篇一律的 Mermaid 味。连续第五日在榜，今日涨幅第二（+1,141，首次破千），累计 Star 73,195。"),
    ("mvanhorn/last30days-skill", "https://github.com/mvanhorn/last30days-skill", "Python", 75224, 945,
     "last30days-skill：AI 智能体研究技能——跨 Reddit、X、YouTube、HN、Polymarket 与全网检索任意主题近 30 天动态，并合成有据可查的摘要。连续第八日在榜、今日涨幅第六（+945），累计 Star 75,224。"),
    ("google-labs-code/stitch-skills", "https://github.com/google-labs-code/stitch-skills", "TypeScript", 13034, 355,
     "stitch-skills：Google Labs 官方出品的 Agent Skills 技能库——为 Stitch MCP 服务器设计，每个技能均遵循 Agent Skills 开放标准，可兼容 Antigravity、Gemini CLI、Claude Code、Cursor 等编码智能体。连续第九日在榜，累计 Star 13,034。"),
    ("mjmirza/app-store-compliance", "https://github.com/mjmirza/app-store-compliance", "Shell", 6581, 858,
     "app-store-compliance：App Store / Google Play 审核合规手册与提交前自动守卫——按 README 收录 124 种被拒模式及修复方案、隐私清单与数据安全检查、114 项合规截止日期（EU AI Act、DSA、COPPA、年龄法），并附带面向 AI 编码智能体的技能。连续第五日在榜，今日涨幅第九（+858），累计 Star 6,581，典型「低星高增」。"),
    ("Tracer-Cloud/opensre", "https://github.com/Tracer-Cloud/opensre", "Python", 15577, 348,
     "opensre：开源 CI/CD 可靠性智能体——按 README 为自托管 CLI agent，读取失败的 CI 运行记录、追踪根因并推送修复供人工审阅，可使用自有模型。连续第五日在榜，累计 Star 15,577。"),
    ("toeverything/AFFiNE", "https://github.com/toeverything/AFFiNE", "TypeScript", 78583, 574,
     "AFFiNE：「不止于 Notion 与 Miro」的下一代知识库——把规划、整理与创作合为一体，隐私优先、开源、可定制、开箱即用。连续第五日在榜，累计 Star 78,583，为今日 10 万以下仓库中星数最高者。"),
    ("XiaoYouChR/Ghost-Downloader-3", "https://github.com/XiaoYouChR/Ghost-Downloader-3", "Python", 18407, 951,
     "Ghost-Downloader-3：「下载器的集大成者」——跨平台通用媒体下载工具，主打弱网环境下的稳定下载与统一体验。属 yt-dlp 一类的通用媒体下载器（README 中的代理服务仅为广告），按 09-30 口径不剔除；连续第五日在榜，今日涨幅第五（+951），累计 Star 18,407。"),
    ("zhouxiaoka/autoclip", "https://github.com/zhouxiaoka/autoclip", "Python", 16323, 880,
     "autoclip：AI 驱动的一键出片工具——把播客、访谈、课程等长视频自动剪成短视频，生成字幕、封面与发布文案，适配抖音、小红书、TikTok、Reels 与 YouTube Shorts。连续第五日在榜，今日涨幅第八（+880），累计 Star 16,323。"),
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
    ins.append(f'<li><b>{top[0].split("/")[-1]} 今日涨星最快，且为 GitHub 原始榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，连续第五日在榜并再度登顶涨幅榜；今日其 README 将技能数更新至 85 个、斜杠命令 16 条。GitHub 的榜单排序并非按当日涨幅，但今日两者恰好一致；本报告统一按「今日新增 Star」重排，原始榜单首位为 {rank1[0].split("/")[-1]}（+{rank1[4]:,}），与重排后第一名相同。</li>')

    maxc = max(lang_stats.values())
    top_langs = [l for l, c in lang_stats.items() if c == maxc]
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]) if l not in top_langs)
    ins.append(f'<li><b>{"与".join(top_langs)} 以 {maxc}/{len(repos)} 席居首</b>：Python 包揽 Claude-BugHunter、CLI-Anything、minimind、last30days-skill、opensre、Ghost-Downloader-3、autoclip 七席；其余分布：{others}，共 {len(lang_stats)} 种语言（TypeScript 4 / Shell 2 / C、C++、HTML 各 1），无缺色回退。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：Claude-BugHunter（+{top[4]:,}）、diagram-design（+{second[4]:,}）与 firecrawl（+{third[4]:,}）领跑，合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>；16 个仓库中有 4 席单日涨幅破千（另含 CLI-Anything +1,106），长尾由 nginx 的 +{repos[-1][4]:,} 收尾，但全部 16 席均破百，分布依旧均衡。</li>')

    delta_pct = int(round(abs(total_today - 12214) / 12214 * 100))
    ins.append(f'<li><b>热度微升约 +{delta_pct}%，仓库数持平 16</b>：今日新增合计 <b>+{total_today:,}</b> Stars（{len(repos)} 个仓库），较上期 11-25（+12,214 / 16 个仓库）微升约 <b>{delta_pct}%</b>；近期走势 11-19 +8,785 → 11-20 +8,632 → 11-23 +9,790 → 11-24 +11,791 → 11-25 +12,214 → 今日 +12,457，连续三日站稳 1.2 万档，维持近期高水位。</li>')

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}</b>：{ai_list}。非 AI 的 5 个为 {non_ai_txt}。口径沿用 11-20 的 README 核验：opensre / diagram-design 计入 AI；app-store-compliance 的 AI 技能为附属功能不计入；Ghost-Downloader-3 属通用媒体下载器，按 09-30 规则不剔除、也不计 AI。</li>')

    ins.append('<li><b>新面孔 0、回归 0、延续 16、掉榜 0——连续第五期「零换手」</b>：今日 16 席与 11-25 <b>完全一致</b>，不仅名单相同，连 GitHub 原始榜单的展示顺序也一字未变，换手率连续第五期为 0%。这批技能与工作流项目在工作日持续占据关注高位，榜单流动性处于近期低点；变化主要发生在项目内部（Claude-BugHunter 技能数 84→85、app-store-compliance 截止日期 112→114）而非名单更替。</li>')

    ins.append('<li><b>主题观察：「技能 + 真实工作流」双线延续第五期</b>——<b>Claude-BugHunter</b> 以 85 个漏洞挖掘/红队技能、单日 +1,652 再度登顶，<b>diagram-design</b> 把 52 种图表类型的编辑部级示意图做成技能并首次破千（+1,141，升至第二），<b>firecrawl</b>（+1,135）与 <b>CLI-Anything</b>（+1,106）分别提供知识底座与「让软件 agent-native」的 CLI 生成；<b>app-store-compliance</b> 把 114 项合规截止日期做成提交前守卫、<b>autoclip</b> 一键长视频转短视频、<b>opensre</b> 自动追查 CI 失败、<b>superpowers</b> 把工程方法论固化为可组合技能。中文阵营四席：minimind、Ghost-Downloader-3、autoclip 与 AFFiNE。</li>')

    ins.append('<li><b>里程碑观察</b>：今日 <b>2 个 10 万+ 星仓库</b>——<b>firecrawl 210,201</b> 站上 21 万、<b>superpowers 326,751</b> 站稳 32 万；<b>AFFiNE 78,583</b>、<b>last30days-skill 75,224</b>、<b>diagram-design 73,195</b>、<b>minimind 71,132</b> 四席 7 万档，CLI-Anything 65,808 构成 6 万梯队；<b>app-store-compliance 仅 6,581 星却单日 +858</b>，是今日最典型的「低星高增」。今日无 100 万+ 仓库。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 11, 26)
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
