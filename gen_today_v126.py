"""Generate GitHub Trending report for 2026-12-11 (v126).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 559,644 chars / 559,794 bytes, complete document
ending in </html>, exactly 12 Box-row articles; raw file mtime
2026-12-11 13:16:37 CST, fetched after the run started -> freshness confirmed.
WebFetch cross-check: SAME 12 repos, SAME display order, SAME stars-today
values (832/1741/438/6/384/2235/1184/948/239/201/238/1102), summing to
+9,548 in both views. WebFetch cumulative-star counts are slightly stale;
the raw HTML is authoritative.

CONTENT JUDGMENT
----------------
Relative to 12-10 (12 repos): 7 carry-overs, 5 new faces, 5 drop-offs.
No circumvention/VPN tool, no political sensitivity. "locally-uncensored"
is a local AI creation studio, not an access-circumvention tool, and is
included per the established rule. AI / Agent whitelist verified per README:
10/12 (all five new entries checked this run). Non-AI 2: gpui, elasticsearch.
worldmonitor is covered with a neutral, technology-only description.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-11"
TODAY_FMT = "2026年12月11日"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("hindsightai/hindsight", "https://github.com/hindsightai/hindsight", "Python", 69836, 2235,
     "会学习的智能体记忆系统，为 Agent 提供可持续积累、检索与演化的长期记忆层，并配套文档与集成示例；今日涨幅第一，累计 Star 69,836，较昨日 +1,573 进一步加速。"),
    ("magnitudedev/magnitude", "https://github.com/magnitudedev/magnitude", "Rust", 16751, 1741,
     "开源本地推理引擎，把模型切分到 GPU、内存与 SSD 上运行，让普通 Mac 与 PC 也能承载大模型，支持 Apple Silicon、NVIDIA、AMD、Intel 乃至纯 CPU；今日涨幅第二，累计 Star 16,751，连续两日跻身前二。"),
    ("XiaomingX/ai-money-maker-handbook", "https://github.com/XiaomingX/ai-money-maker-handbook", "CSS", 11319, 1184,
     "AI 副业赚钱案例与工具合集，收录文章、网站、博客与推文等实战资源，围绕内容流量、工具售卖等路径整理 AI 时代的额外收入方法；今日涨幅第三，累计 Star 11,319，较昨日 +232 大幅跃升。"),
    ("PurpleDoubleD/locally-uncensored", "https://github.com/PurpleDoubleD/locally-uncensored", "TypeScript", 7582, 1102,
     "桌面端一站式本地 AI 工作室，把对话、图像与视频生成以及编码智能体整合进一个开源应用，支持 Windows 与 Linux，无需 Docker、终端或云端；今日涨幅第四，累计 Star 7,582，低星高增特征依旧明显。"),
    ("zed-industries/gpui", "https://github.com/zed-industries/gpui", "Rust", 4771, 948,
     "由 Zed 团队开源的 GPU 加速 Rust UI 框架，同时支持立即模式与保留模式，原生覆盖 macOS、Windows、Linux 并通过 WebAssembly 运行于浏览器；今日涨幅第五，累计 Star 4,771，是今日唯一非 AI 的新面孔。"),
    ("langbot-app/LangBot", "https://github.com/langbot-app/LangBot", "Python", 22131, 832,
     "让智能体在聊天平台中干活的生产级平台，提供工作流、Agent、知识库编排与插件系统，覆盖 Discord、Slack、Telegram、企业微信、公众号、飞书、钉钉、QQ 等渠道，并接入多家大模型与工具；今日涨幅第六，同时是 GitHub 原始榜单首位，累计 Star 22,131。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "JavaScript", 35954, 438,
     "免费本地插件，把工具输出移出编码智能体的上下文窗口，通过沙箱与 SQLite FTS5 检索将上下文占用降低约 99%，兼容 11 个主流编码智能体且零遥测；今日涨幅第七，累计 Star 35,954。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 270356, 384,
     "Nous Research 推出的自我成长型智能体，提供终端运行、记忆与工具调用能力并配套中文文档和活跃社区；今日涨幅第八，累计 Star 270,356，是今日唯一 10 万+ 星仓库。"),
    ("koala73/worldmonitor", "https://github.com/koala73/worldmonitor", "TypeScript", 92420, 239,
     "开源实时态势数据仪表盘，聚合公开新闻、航运与市场等数据源，提供可视化界面、REST API 与 MCP Server，便于开发者构建数据应用与智能体集成；今日涨幅第九，累计 Star 92,420。"),
    ("elastic/elasticsearch", "https://github.com/elastic/elasticsearch", "Java", 79454, 238,
     "免费开源的分布式 RESTful 搜索引擎，提供近实时检索、聚合与水平扩展能力；今日涨幅第十，累计 Star 79,454，连续两日留在榜单。"),
    ("MiniMax-AI/minimax-code", "https://github.com/MiniMax-AI/minimax-code", "TypeScript", 3087, 201,
     "MiniMax 开源的智能体编码框架与本地运行时，提供终端 TUI、无头 CLI、TypeScript/Python SDK、ACP Server 以及 Bunny 多工作流协调器；今日涨幅第十一，累计 Star 3,087，属低星新晋项目。"),
    ("forcedotcom/sf-skills", "https://github.com/forcedotcom/sf-skills", "Python", 1394, 6,
     "Salesforce 官方维护的智能体技能与插件库，覆盖 Agentforce、Lightning、Flow、Apex、SOQL 与 LWC，并为构建插件提供钩子、命令与 MCP Server 支持；今日涨幅末位，仅 +6 Stars，却位列原始榜单第四，累计 Star 1,394。"),
]

AI_NAMES = {
    "hindsightai/hindsight",
    "magnitudedev/magnitude",
    "XiaomingX/ai-money-maker-handbook",
    "PurpleDoubleD/locally-uncensored",
    "langbot-app/LangBot",
    "mksglu/context-mode",
    "NousResearch/hermes-agent",
    "koala73/worldmonitor",
    "MiniMax-AI/minimax-code",
    "forcedotcom/sf-skills",
}

NON_AI_REASON = {
    "zed-industries/gpui": "GPU 加速的 Rust UI 框架",
    "elastic/elasticsearch": "分布式搜索引擎",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    original_first = "LangBot（今日 +832，重排第六）"

    ins = []

    ins.append(
        f'<li><b>涨星冠军 hindsight ≠ 原始榜单首位</b>：'
        f'<b>hindsight</b> 单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
        f'累计 Star {top[3]:,}；而 GitHub 原始榜单第一位是 {original_first}。'
        f'本报告统一按新增 Star 重排，便于跨日横向比较。</li>'
    )

    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "—"] = lang_stats.get(r[2] or "—", 0) + 1
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])) if l != "Python")
    ins.append(
        f'<li><b>Python 以 {lang_stats.get("Python", 0)}/{len(repos)} 席居首</b>：'
        f'覆盖 hindsight、LangBot、sf-skills、hermes-agent；'
        f'其余为 {others}，共 {len(lang_stats)} 类。全部语言均在 v26 色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    ins.append(
        f'<li><b>头部三强贡献 {round(trio / total * 100)}% 增量</b>：'
        f'hindsight（+{top[4]:,}）、magnitude（+{second[4]:,}）与 ai-money-maker-handbook（+{third[4]:,}）'
        f'合计 +{trio:,}；12 个仓库中有 <b>4 席单日破千</b>，'
        f'长尾由 sf-skills 仅 +{repos[-1][4]} 收尾，头尾差距近 400 倍。</li>'
    )

    rise = round((total - 6331) / 6331 * 100)
    ins.append(
        f'<li><b>热度回升约 {rise}%，仓库数维持 12 席</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 12-10（+6,331 / 12 个仓库）明显回暖。'
        f'近期走势 12-07 +8,275 → 12-08 +13,164 → 12-09 +7,925 → 12-10 +6,331 → 今日 +9,548。'
        f'12 条为完整 HTML（以 &lt;/html&gt; 结尾、12 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>榜单小幅换血：新面孔 5、延续 7、掉榜 5</b>：相对 12-10，'
        f'新入榜的是 hermes-agent、gpui、worldmonitor、minimax-code、sf-skills；'
        f'延续项目为 hindsight、magnitude、ai-money-maker-handbook、locally-uncensored、LangBot、context-mode、elasticsearch；'
        f'Decepticon、unsloth、ruflo、sellbird 与 rancher 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 {len(non_ai)} 个为 {non_ai_txt}。'
        f'五个新入榜项目均已逐项核对 README 后分类：sf-skills、hermes-agent、minimax-code 属智能体工具链，'
        f'worldmonitor 为 AI 聚合的数据仪表盘，gpui 则是纯 UI 框架。'
        f'locally-uncensored 虽名称含 "uncensored"，实为本地 AI 创作工作室，并非规避访问类工具，按既定口径正常收录。</li>'
    )

    ins.append(
        '<li><b>主题观察：智能体「记忆 + 本地运行 + 上下文治理」三线并行</b>——'
        '<b>hindsight / hermes-agent</b> 分别从可学习记忆与自我成长智能体切入 Agent 长期能力；'
        '<b>magnitude / locally-uncensored / minimax-code</b> 把推理与编码能力落到本地设备；'
        '<b>context-mode</b> 专攻上下文窗口膨胀这一工程痛点；'
        '<b>LangBot / sf-skills</b> 则分别代表 IM 渠道落地与企业级技能库。'
        '值得注意的是，sf-skills 仅 +6 Stars 仍进入原始榜单第四，说明榜单排序并非只看当日增量。</li>'
    )

    ins.append(
        f'<li><b>里程碑观察</b>：今日仅 <b>hermes-agent 一座 10 万+ 星仓库</b>（270,356），'
        f'worldmonitor 92,420 与 elasticsearch 79,454 分列其后；hindsight 69,836 距 7 万仅 1,164 星。'
        f'低星高增集中在 locally-uncensored（7,582 星 +1,102）、gpui（4,771 星 +948）与'
        f'minimax-code（3,087 星 +201）；sf-skills 1,394 星仅 +6，为今日唯一个位增量。'
        f'无 100 万+ 星项目。</li>'
    )

    ins.append(
        '<li><b>数据可信度说明</b>：原始页面 559,644 字符 / 559,794 字节、完整闭合、12 个 Box-row，'
        '本地文件 mtime 13:16 CST（抓取于本轮运行开始后）；WebFetch 独立视图给出相同的 12 个仓库、'
        '相同展示顺序与相同涨幅序列，逐项求和同为 +9,548，两侧一致，'
        '仅累计星数存在数星缓存滞后，故累计 Star 以原始 HTML 为准。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 11)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: Python / TypeScript / Rust / JavaScript / CSS / Java
    # are all covered by v26's LANG_COLORS.

    assert len(REPOS) == 12
    assert sum(r[4] for r in REPOS) == 9548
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

    print("\nSummary: 12 repos, +9,548 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
