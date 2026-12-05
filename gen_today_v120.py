"""Generate GitHub Trending report for 2026-12-05 (v120).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 547,462 chars / 547,479 bytes, complete
document ending in </html>, exactly 11 Box-row articles; raw file mtime
2026-12-05 12:31:47 CST, fresh. WebFetch cross-check: SAME 11 repos,
SAME display order, SAME stars-today values
(694/49/231/297/59/135/28/66/279/158/215); both views +2,211.

CONTENT JUDGMENT
----------------
Today's list is a near-total rotation from 12-04: only cursor/plugins
carries over; 10 new faces, 15 drop-offs. No circumvention/VPN tool,
no political sensitivity. AI / Agent whitelist verified per README:
7/11 (skills, openui, openworker, Decepticon, cursor/plugins,
chrome-devtools-mcp, TradingAgents). Non-AI 4: bitcoin,
ciencia-da-computacao, Droidspaces-OSS, infisical (AI-agent access is
only one feature of a secrets platform, same rule as dbx on 09-29).
The language-less curriculum repo is displayed as "—", present in
v26's LANG_COLORS.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-05"
TODAY_FMT = "2026年12月5日"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 339687, 694,
     "工程师日常使用的 Agent 技能集，主打小巧、可组合、跨模型适配，覆盖真实工程流程而非“氛围编程”；今日涨幅第一，也是 GitHub 原始榜单首位，累计 Star 339,687，距 34 万仅 313 星。"),
    ("andrewyng/openworker", "https://github.com/andrewyng/openworker", "Python", 20488, 297,
     "吴恩达团队开源的桌面工作助手与 Harness SDK，可调研、写作、审代码并跨工具执行任务，支持自带云端或本地模型与权限审批；今日涨幅第二，累计 Star 20,488。"),
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 21697, 279,
     "Cursor 官方插件规范与插件集合，覆盖教学、持续学习、团队工作流、深度代码审查等场景，每个插件自带 .cursor-plugin/plugin.json 清单；昨日榜单唯一延续项目，今日涨幅第三，累计 Star 21,697。"),
    ("thesysdev/openui", "https://github.com/thesysdev/openui", "TypeScript", 17336, 231,
     "生成式 UI 开放标准与全栈框架，让模型输出可直接渲染的界面组件；今日涨幅第四，累计 Star 17,336。"),
    ("TauricResearch/TradingAgents", "https://github.com/TauricResearch/TradingAgents", "TypeScript", 125227, 215,
     "面向金融研究的多智能体框架，以 Agent 分工完成信息搜集、分析与交易决策研究，配套 arXiv 论文；今日涨幅第五，累计 Star 125,227，是今日第二座 10 万+ 星仓库。"),
    ("ChromeDevTools/chrome-devtools-mcp", "https://github.com/ChromeDevTools/chrome-devtools-mcp", "TypeScript", 60660, 158,
     "把 Chrome DevTools 暴露为 MCP Server/CLI，让编码智能体操控真实浏览器，完成性能追踪、网络与控制台调试及可靠自动化；今日涨幅第六，累计 Star 60,660。"),
    ("ravindu644/Droidspaces-OSS", "https://github.com/ravindu644/Droidspaces-OSS", "Kotlin", 3142, 135,
     "在已 root 的 Android 手机或 Linux 主机上以容器运行完整 Linux 发行版，直接复用宿主内核、无模拟无虚拟机，约 450 KB 静态二进制即可启动 systemd/OpenRC；今日涨幅第七，累计 Star 3,142。"),
    ("Infisical/infisical", "https://github.com/Infisical/infisical", "TypeScript", 31447, 66,
     "开源安全基础设施平台，统一管理密钥、证书、密钥对、特权访问与 AI Agent 访问；今日涨幅第八，累计 Star 31,447。"),
    ("Universidade-Livre/ciencia-da-computacao", "https://github.com/Universidade-Livre/ciencia-da-computacao", "—", 21342, 59,
     "葡萄牙语计算机科学自学路线图，面向自主学习者系统梳理从基础到进阶的课程与资料；今日涨幅第九，累计 Star 21,342，原榜未标注主语言。"),
    ("bitcoin/bitcoin", "https://github.com/bitcoin/bitcoin", "C++", 91083, 49,
     "Bitcoin Core 的集成与预发布代码树，负责 P2P 网络区块与交易的全量验证，并附带可选钱包与图形界面；今日涨幅第十，累计 Star 91,083。"),
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 7263, 28,
     "自主红队渗透测试 Agent，以自动化方式执行侦察与攻击链任务并生成报告；今日涨幅末位，累计 Star 7,263，是今日增量最低的仓库。"),
]

AI_NAMES = {
    "mattpocock/skills",
    "andrewyng/openworker",
    "cursor/plugins",
    "thesysdev/openui",
    "TauricResearch/TradingAgents",
    "ChromeDevTools/chrome-devtools-mcp",
    "BitterSecurity/Decepticon",
}

NON_AI_REASON = {
    "bitcoin/bitcoin": "P2P 数字货币节点与钱包",
    "Universidade-Livre/ciencia-da-computacao": "葡语计算机自学课程",
    "ravindu644/Droidspaces-OSS": "Android/Linux 容器运行时",
    "Infisical/infisical": "密钥与访问管理平台",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[0]
    ins = []

    ins.append(
        f'<li><b>{top[0].split("/")[-1]} 今日涨星最快，且与 GitHub 原始榜单首位一致</b>：'
        f'单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>；'
        f'累计 Star {top[3]:,}，距 34 万仅 313 星。'
        f'GitHub 榜单并非按当日涨幅排序，但今日重排后第一名与原始榜单首位均为 {rank1[0]}（+{rank1[4]:,}）。'
        f'今日无单日破千仓库，榜首 +694 较昨日榜首 +1,422 回落约 51%。</li>'
    )

    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "—"] = lang_stats.get(r[2] or "—", 0) + 1
    top_langs = [l for l, c in lang_stats.items() if c == max(lang_stats.values())]
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])) if l not in top_langs)
    ins.append(
        f'<li><b>{"与".join(top_langs)} 以 {max(lang_stats.values())}/{len(repos)} 席居首</b>：'
        f'TypeScript 覆盖 openui、cursor/plugins、chrome-devtools-mcp、TradingAgents、infisical 五席；'
        f'其余分布：{others}，共 {len(lang_stats)} 类（含未标注主语言的葡语课程仓库，以“—”展示）。'
        f'全部语言均在色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    ins.append(
        f'<li><b>头部三强贡献约 {round(trio / total * 100)}% 增量</b>：'
        f'skills（+{top[4]:,}）、openworker（+{second[4]:,}）与 cursor/plugins（+{third[4]:,}）合计 '
        f'+{trio:,}；11 个仓库中仅 1 席破 500、无 1 席破千，长尾由 Decepticon +{repos[-1][4]:,} 收尾，'
        f'全部席位均破 20。</li>'
    )

    delta = round((9603 - total) / 9603 * 100)
    ins.append(
        f'<li><b>热度断崖式回落约 −{delta}%，仓库数由 16 降至 11</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 12-04（+9,603 / 16 个仓库）大幅回落；近期走势 12-01 +10,132 → 12-02 +10,386 → '
        f'12-03 +9,686 → 12-04 +9,603 → 今日 +2,211。'
        f'11 条为完整 HTML（以 &lt;/html&gt; 结尾、11 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>连续十三期「零换手」终结，迎来大换血</b>：相对 12-04 名单，'
        f'<b>新面孔 10、延续 1、掉榜 15</b>；唯一留榜项目为 <b>cursor/plugins</b>（昨日 +290 → 今日 +279）。'
        f'此前的 Claude-BugHunter、superpowers、firecrawl、AFFiNE 等 15 席今日全部退出，'
        f'榜单从“技能框架”切换为更分散的工具、基础设施与教育项目。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 4 个为 {non_ai_txt}。'
        f'Infisical 虽提供 AI Agent 访问管理，但本体是密钥/证书平台，按 09-29 的 dbx 口径不计入 AI；'
        f'Decepticon 是红队安全 Agent，并非翻墙/规避访问工具，按 09-30 口径保留。</li>'
    )

    ins.append(
        '<li><b>主题观察：从单一「技能框架」扩散到 Agent 工具链</b>——'
        '<b>mattpocock/skills</b> 以工程师日常技能集登顶，<b>openworker</b> 把调研/写作/审代码做成桌面助手，'
        '<b>cursor/plugins</b> 把团队工作流固化为插件，<b>openui</b> 定义生成式 UI 标准，'
        '<b>chrome-devtools-mcp</b> 让智能体直接操控浏览器，<b>TradingAgents</b> 将多智能体引入金融研究。'
        '与此同时 Droidspaces-OSS、Infisical、Bitcoin Core 与葡语 CS 路线占据四席基础设施/教育位置。</li>'
    )

    ins.append(
        '<li><b>里程碑观察</b>：今日两座 10 万+ 星仓库——'
        '<b>mattpocock/skills 339,687</b> 距 34 万仅 313 星、<b>TradingAgents 125,227</b> 首次进入本简报即站上 12 万；'
        'chrome-devtools-mcp 60,660、Infisical 31,447、cursor/plugins 21,697、ciencia-da-computacao 21,342、'
        'openworker 20,488 构成中坚梯队；Decepticon 仅 7,263 星且 +28，为典型低增量长尾。今日无 100 万+ 仓库。</li>'
    )

    ins.append(
        '<li><b>数据可信度说明</b>：原始页面 547,462 字符、完整闭合、11 个 Box-row，'
        '本地文件 mtime 12:31:47（抓取前于 12:30:43 启动）；WebFetch 独立视图给出相同的 11 个仓库、'
        '相同展示顺序与相同涨幅序列，两侧合计均为 +2,211，故低总量与少席位并非抓取失败。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 5)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: TypeScript / Python / Shell / C++ / Kotlin / —
    # all present in v26's LANG_COLORS, no patch needed.

    assert len(REPOS) == 11
    assert sum(r[4] for r in REPOS) == 2211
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

    print("\nSummary: 11 repos, +2,211 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
