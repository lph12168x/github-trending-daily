"""Generate GitHub Trending report for 2026-12-14 (v127).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 561,281 bytes, complete document ending in </html>,
exactly 12 Box-row articles; raw file mtime 2026-12-14 09:41:57 CST, written
after the run started -> freshness confirmed. WebFetch cross-check: SAME 12
repos, SAME display order, SAME stars-today values
(1059/1316/820/1646/604/83/202/576/67/31/67/134), summing to +6,605 in both
views. WebFetch cumulative-star counts lag by a few stars; the raw HTML is
authoritative.

CONTENT JUDGMENT
----------------
Relative to 12-11 (12 repos): 3 carry-overs, 9 new faces, 9 drop-offs.
No circumvention/VPN tool and no political sensitivity. The 18+ content
aggregator Hentai-Park is included under the established rule (only
access-circumvention tools are excluded) and described in neutral technical
terms. AI / Agent whitelist verified per README / repo page: 9/12; non-AI 3
(Hentai-Park, blackbird, libredesk -- AI profiling / assistant is auxiliary).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-14"
TODAY_FMT = "2026年12月14日"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("twobirdsfly/Hentai-Park", "https://github.com/twobirdsfly/Hentai-Park", "TypeScript", 11804, 1646,
     "跨平台成人向内容聚合客户端，把图集、视频、音声、小说与游戏资源的检索、排行榜、阅读播放、订阅追更与离线下载整合到一处，支持多语言界面与隐私设置；今日涨幅第一，累计 Star 11,804，是典型的低星高增项目。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 212032, 1316,
     "把「最资深工程师的克制」注入 AI 编码智能体的技能集，强调复用现有代码而非堆砌依赖，提供代码审查、任务到 PR 的独立复审循环以及本地成本与 Token 看板；今日涨幅第二，累计 Star 212,032，是今日两座 10 万+ 之一。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "JavaScript", 39122, 1059,
     "免费本地插件，把工具输出移出编码智能体的上下文窗口，通过沙箱与 SQLite FTS5 检索将上下文占用降低约 99%，兼容 11 个主流编码智能体且零遥测；今日涨幅第三，同时是 GitHub 原始榜单首位，累计 Star 39,122，较 12-11 的 +438 明显加速。"),
    ("cloudflare/security-audit-skill", "https://github.com/cloudflare/security-audit-skill", "JavaScript", 87061, 820,
     "Cloudflare 开源的编码智能体安全审计技能，支持全库审计、CI 差异审查与六阶段深度审计，由独立智能体复核每条发现并输出机器可读的 SARIF/JSON 报告；今日涨幅第四，累计 Star 87,061。"),
    ("koala73/worldmonitor", "https://github.com/koala73/worldmonitor", "TypeScript", 94198, 604,
     "开源实时态势数据仪表盘，聚合公开新闻、航运咽喉、冲突与市场等数据源，提供可视化界面、REST API 与 MCP Server，便于构建数据应用与智能体集成；今日涨幅第五，累计 Star 94,198，较 12-11 的 +239 明显回升。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 271681, 576,
     "Nous Research 推出的自我成长型智能体，提供终端运行、记忆与工具调用能力并配套活跃社区；今日涨幅第六，累计 Star 271,681，是今日累计星数最高的仓库。"),
    ("AlexsJones/llmfit", "https://github.com/AlexsJones/llmfit", "Rust", 40217, 202,
     "Rust 编写的本地模型选型工具，收录数百个模型与供应商，一条命令即可判断哪些模型能在你的硬件上运行；今日涨幅第七，累计 Star 40,217。"),
    ("abhinavxd/libredesk", "https://github.com/abhinavxd/libredesk", "Go", 4228, 134,
     "以单个二进制分发的开源自托管客服台，覆盖邮件、在线聊天与 WhatsApp 共享收件箱、知识库、自动化路由、SLA 与满意度统计，并附带 AI 问答与坐席助手；今日涨幅第八，累计 Star 4,228。"),
    ("KeygraphHQ/shannon", "https://github.com/KeygraphHQ/shannon", "TypeScript", 53434, 83,
     "面向 Web 应用与 API 的 AI 渗透测试工具，读取源代码识别攻击面并执行真实利用来验证漏洞，支持直接扫描工作树与模型端点检查；今日涨幅第九，累计 Star 53,404。"),
    ("shiyu-coder/Kronos", "https://github.com/shiyu-coder/Kronos", "Python", 49082, 67,
     "面向金融市场「语言」的基础模型，提供分词器、预测器与 mini/small/base 多档开源权重，附带微调脚本与 Web UI，用于金融时序建模；今日涨幅第十（与 blackbird 同增 67），累计 Star 49,082。"),
    ("antoniaci/blackbird", "https://github.com/antoniaci/blackbird", "Python", 10893, 67,
     "开源 OSINT 工具，基于 WhatsMyName 在上百个平台按用户名或邮箱批量检索账号，提供智能过滤、PDF/CSV 导出与可选的 AI 画像分析；今日涨幅第十一（与 Kronos 同增 67），累计 Star 10,893。"),
    ("MervinPraison/PraisonAI", "https://github.com/MervinPraison/PraisonAI", "Python", 10298, 31,
     "开源 Python/TypeScript 智能体框架，支持多智能体协作、工作流、记忆、工具调用、MCP 与 RAG，可在本地乃至完全离线运行，面向隐私要求高的团队；今日涨幅末位，仅 +31 Stars，累计 Star 10,298。"),
]

AI_NAMES = {
    "DietrichGebert/ponytail",
    "mksglu/context-mode",
    "cloudflare/security-audit-skill",
    "koala73/worldmonitor",
    "NousResearch/hermes-agent",
    "AlexsJones/llmfit",
    "KeygraphHQ/shannon",
    "shiyu-coder/Kronos",
    "MervinPraison/PraisonAI",
}

NON_AI_REASON = {
    "twobirdsfly/Hentai-Park": "跨平台内容聚合客户端",
    "abhinavxd/libredesk": "自托管客服台（AI 仅为附属功能）",
    "antoniaci/blackbird": "OSINT 账号检索（AI 画像为附属功能）",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    original_first = "context-mode（今日 +1,059，重排第三）"

    ins = []

    ins.append(
        f'<li><b>涨星冠军 Hentai-Park ≠ 原始榜单首位</b>：'
        f'<b>Hentai-Park</b> 单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
        f'累计 Star {top[3]:,}；而 GitHub 原始榜单第一位是 {original_first}。'
        f'本报告统一按新增 Star 重排，便于跨日横向比较。</li>'
    )

    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "—"] = lang_stats.get(r[2] or "—", 0) + 1
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])) if l != "Python")
    ins.append(
        f'<li><b>Python 以 {lang_stats.get("Python", 0)}/{len(repos)} 席居首</b>：'
        f'覆盖 hermes-agent、Kronos、blackbird、PraisonAI；'
        f'其余为 {others}，共 {len(lang_stats)} 类。全部语言均在 v26 色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    ins.append(
        f'<li><b>头部三强贡献 {round(trio / total * 100)}% 增量</b>：'
        f'Hentai-Park（+{top[4]:,}）、ponytail（+{second[4]:,}）与 context-mode（+{third[4]:,}）'
        f'合计 +{trio:,}；12 个仓库中仅 <b>3 席单日破千</b>，'
        f'长尾由 PraisonAI 仅 +{repos[-1][4]} 收尾，头尾差距逾 50 倍。</li>'
    )

    fall = round((9548 - total) / 9548 * 100)
    ins.append(
        f'<li><b>热度回落约 {fall}%，仓库数维持 12 席</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 12-11（+9,548 / 12 个仓库）降温。'
        f'近期走势 12-08 +13,164 → 12-09 +7,925 → 12-10 +6,331 → 12-11 +9,548 → 今日 +6,605。'
        f'12 条为完整 HTML（以 &lt;/html&gt; 结尾、12 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>榜单大幅换血：新面孔 9、延续 3、掉榜 9</b>：相对 12-11，'
        f'新入榜的是 Hentai-Park、ponytail、security-audit-skill、shannon、llmfit、Kronos、PraisonAI、blackbird、libredesk；'
        f'延续项目为 context-mode、worldmonitor、hermes-agent；'
        f'hindsight、magnitude、ai-money-maker-handbook、locally-uncensored、gpui、LangBot、elasticsearch、minimax-code 与 sf-skills 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 {len(non_ai)} 个为 {non_ai_txt}。'
        f'九个新入榜项目均已逐项核对 README 或仓库主页后分类：ponytail、security-audit-skill、shannon 属智能体技能与安全工具链，'
        f'Kronos 是金融基础模型，llmfit 服务本地模型选型；blackbird 的 AI 画像与 libredesk 的 AI 助手均非产品主线，沿用 dbx 口径归为非 AI。'
        f'Hentai-Park 为 18+ 内容聚合客户端，不属于规避访问类工具，按既定口径正常收录并以中性技术口径介绍。</li>'
    )

    ins.append(
        '<li><b>主题观察：编码智能体治理与垂直模型并行</b>——'
        '<b>ponytail / context-mode / security-audit-skill</b> 分别从「少写代码」的克制原则、上下文窗口治理与安全审计技能切入工程效率；'
        '<b>hermes-agent / PraisonAI</b> 代表通用智能体框架；'
        '<b>Kronos / llmfit</b> 把模型能力落到金融时序与本地硬件选型两个垂直场景；'
        '<b>shannon / blackbird</b> 则覆盖攻防与开源情报。'
        '值得注意的是，今日涨幅第一并非 AI 项目，而是低星高增的内容聚合客户端。</li>'
    )

    ins.append(
        f'<li><b>里程碑观察</b>：今日有 <b>ponytail（212,032）与 hermes-agent（271,681）两座 10 万+ 星仓库</b>，'
        f'worldmonitor 94,198、security-audit-skill 87,061 分列其后；context-mode 39,122 距 4 万仅 878 星。'
        f'低星高增集中在 Hentai-Park（11,804 星 +1,646）、libredesk（4,228 星 +134）与 PraisonAI（10,298 星仅 +31）。'
        f'无 100 万+ 星项目。</li>'
    )

    ins.append(
        '<li><b>数据可信度说明</b>：原始页面 561,281 字节、完整闭合、12 个 Box-row，'
        '本地文件 mtime 09:41 CST（抓取于本轮运行开始后）；WebFetch 独立视图给出相同的 12 个仓库、'
        '相同展示顺序与相同涨幅序列，逐项求和同为 +6,605，两侧一致，'
        '仅累计星数存在数星缓存滞后，故累计 Star 以原始 HTML 为准。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 14)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: JavaScript / TypeScript / Python / Rust / Go
    # are all covered by v26's LANG_COLORS.

    assert len(REPOS) == 12
    assert sum(r[4] for r in REPOS) == 6605
    assert all(REPOS[i][4] >= REPOS[i + 1][4] for i in range(len(REPOS) - 1))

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

    print("\nSummary: 12 repos, +6,605 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
