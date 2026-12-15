"""Generate GitHub Trending report for 2026-12-15 (v128).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 572,884 bytes, complete document ending in </html>,
exactly 13 Box-row articles; raw file mtime 2026-12-15 12:31:37 CST, written
after the run started (12:31:07) -> freshness confirmed. WebFetch cross-check:
SAME 13 repos, SAME display order, SAME stars-today values
(1514/1527/768/85/95/496/3377/547/673/671/45/61/174), summing to +10,033 in
both views. WebFetch cumulative-star counts lag by a few stars; the raw HTML
is authoritative.

CONTENT JUDGMENT
----------------
Relative to 12-14 (12 repos): 6 carry-overs, 7 new faces, 6 drop-offs.
No circumvention/VPN tool and no political sensitivity. The 18+ content
aggregator Hentai-Park is included under the established rule (only
access-circumvention tools are excluded) and described in neutral technical
terms. free-claude-code is included per precedent (61 ToS-compliant providers,
non-circumvention). AI / Agent whitelist: 8/13; non-AI 5
(Hentai-Park, libredesk, scrcpy, horizon, qBittorrent).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-15"
TODAY_FMT = "2026年12月15日"
PREV_TOTAL = 6605   # 12-14, the immediately preceding issue (denominator for trend %)
PREV_DATE = "12-14"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("twobirdsfly/Hentai-Park", "https://github.com/twobirdsfly/Hentai-Park", "TypeScript", 15550, 3377,
     "跨平台成人向内容聚合客户端，把图集、视频、音声、小说与游戏资源的检索、排行榜、阅读播放、订阅追更与离线下载整合到一处，支持聚合搜索与隐私保护；今日涨幅第一，累计 Star 15,550，是典型的低星高增项目。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "JavaScript", 40492, 1527,
     "免费本地插件，把工具输出移出编码智能体的上下文窗口，通过沙箱与 SQLite FTS5 检索将上下文占用降低约 99%，兼容 11 个主流编码智能体且零遥测；今日涨幅第二，累计 Star 40,492，较 12-14 的 +1,059 继续加速。"),
    ("heygen-com/hyperframes", "https://github.com/heygen-com/hyperframes", "TypeScript", 104793, 1514,
     "HeyGen 开源的 AI 视频编辑器，可剪辑自有素材，也能借助 Claude Code、Codex 或免费 Studio 应用创作与二创视频，通过编写 HTML 渲染 MP4；今日涨幅第三，同时是 GitHub 原始榜单首位，累计 Star 104,793，是今日三座 10 万+ 之一。"),
    ("abhinavxd/libredesk", "https://github.com/abhinavxd/libredesk", "Go", 5082, 768,
     "以单个二进制分发的开源自托管客服台，覆盖邮件、在线聊天与 WhatsApp 共享收件箱、知识库、自动化路由、SLA 与满意度统计，作为 Intercom、Zendesk 的轻量替代；今日涨幅第四，累计 Star 5,082。"),
    ("KeygraphHQ/shannon", "https://github.com/KeygraphHQ/shannon", "TypeScript", 54173, 673,
     "面向 Web 应用与 API 的 AI 渗透测试工具，读取源代码识别攻击面并执行真实利用来验证漏洞，确保问题在进入生产前被发现；今日涨幅第五，累计 Star 54,173。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 272401, 671,
     "Nous Research 推出的自我成长型智能体，提供终端运行、记忆与工具调用能力并配套活跃社区；今日涨幅第六，累计 Star 272,401，是今日累计星数最高的仓库。"),
    ("AlexsJones/llmfit", "https://github.com/AlexsJones/llmfit", "Rust", 40844, 547,
     "Rust 编写的本地模型选型工具，收录数百个模型与供应商，一条命令即可判断哪些模型能在你的硬件上运行；今日涨幅第七，累计 Star 40,844。"),
    ("Alishahryar1/free-claude-code", "https://github.com/Alishahryar1/free-claude-code", "Python", 80137, 496,
     "多 harness 编码智能体的模型路由器，让 Claude Code、Codex、VSCode 等 12 种工具免费使用 13 亿+ token，支持终端、IDE、手机与浏览器会话，并明确遵循服务条款；今日涨幅第八，累计 Star 80,137。"),
    ("Genymobile/scrcpy", "https://github.com/Genymobile/scrcpy", "C", 157926, 174,
     "Genymobile 开源的 Android 设备屏幕镜像与控制工具，通过 USB 或网络显示并操控手机，无需 root；今日涨幅第九，累计 Star 157,926，是今日第二座 10 万+ 仓库。"),
    ("openai/skills", "https://github.com/openai/skills", "Python", 29958, 95,
     "OpenAI 官方为 Codex 编码智能体维护的技能目录，提供可复用的技能定义与示例；今日涨幅第十，累计 Star 29,958。"),
    ("horizon-rust/horizon", "https://github.com/horizon-rust/horizon", "Rust", 13117, 85,
     "用 Rust 重写的 Minecraft 26.3 版本实现；今日涨幅第十一，累计 Star 13,117。"),
    ("openai/openai-cookbook", "https://github.com/openai/openai-cookbook", "Jupyter Notebook", 78206, 61,
     "OpenAI 官方的 API 示例与指南仓库，涵盖 embeddings、微调、RAG 等常见任务的 Notebook 教程；今日涨幅第十二，累计 Star 78,206。"),
    ("qbittorrent/qBittorrent", "https://github.com/qbittorrent/qBittorrent", "C++", 42663, 45,
     "开源 BitTorrent 客户端，提供轻量、跨平台且无广告的种子下载体验；今日涨幅末位，仅 +45 Stars，累计 Star 42,663。"),
]

AI_NAMES = {
    "mksglu/context-mode",
    "heygen-com/hyperframes",
    "KeygraphHQ/shannon",
    "NousResearch/hermes-agent",
    "AlexsJones/llmfit",
    "Alishahryar1/free-claude-code",
    "openai/skills",
    "openai/openai-cookbook",
}

NON_AI_REASON = {
    "twobirdsfly/Hentai-Park": "跨平台成人内容聚合客户端",
    "abhinavxd/libredesk": "自托管客服台（AI 仅为附属功能）",
    "Genymobile/scrcpy": "Android 设备投屏与控制",
    "horizon-rust/horizon": "Minecraft Rust 重写（游戏实现）",
    "qbittorrent/qBittorrent": "BitTorrent 下载客户端",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    original_first = "heygen-com/hyperframes（今日 +1,514，重排第三）"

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
    lang_order = sorted(lang_stats.items(), key=lambda x: (-x[1], x[0]))
    top_lang, top_n = lang_order[0]
    top_lang_repos = "、".join(r[0].split("/")[-1] for r in repos if (r[2] or "—") == top_lang)
    others = "、".join(f"{l}（{c}）" for l, c in lang_order if l != top_lang)
    ins.append(
        f'<li><b>{top_lang} 以 {top_n}/{len(repos)} 席居首</b>：'
        f'覆盖 {top_lang_repos}；其余为 {others}，共 {len(lang_stats)} 类。'
        f'全部语言均在 v26 色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    n_over_1k = sum(1 for r in repos if r[4] >= 1000)
    ratio = round(top[4] / repos[-1][4])
    ins.append(
        f'<li><b>头部三强贡献 {round(trio / total * 100)}% 增量</b>：'
        f'Hentai-Park（+{top[4]:,}）、context-mode（+{second[4]:,}）与 hyperframes（+{third[4]:,}）'
        f'合计 +{trio:,}；{len(repos)} 个仓库中仅 <b>{n_over_1k} 席单日破千</b>，'
        f'长尾由 {repos[-1][0].split("/")[-1]} 仅 +{repos[-1][4]} 收尾，头尾差距约 {ratio} 倍。</li>'
    )

    change = round((total - PREV_TOTAL) / PREV_TOTAL * 100)
    ins.append(
        f'<li><b>热度回升约 {change}%，仓库数增至 {len(repos)} 席</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 {PREV_DATE}（+{PREV_TOTAL:,} / 12 个仓库）升温。'
        f'近期走势 12-09 +7,925 → 12-10 +6,331 → 12-11 +9,548 → {PREV_DATE} +6,605 → 今日 +{total:,}。'
        f'{len(repos)} 条为完整 HTML（以 &lt;/html&gt; 结尾、{len(repos)} 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    carry = {"Hentai-Park", "context-mode", "libredesk", "shannon", "hermes-agent", "llmfit"}
    ins.append(
        f'<li><b>榜单换血：新面孔 7、延续 6、掉榜 6</b>：相对 {PREV_DATE}，'
        f'新入榜的是 hyperframes、free-claude-code、scrcpy、openai/skills、horizon、openai-cookbook、qbittorrent；'
        f'延续项目为 Hentai-Park、context-mode、libredesk、shannon、hermes-agent、llmfit；'
        f'ponytail、security-audit-skill、worldmonitor、Kronos、blackbird、PraisonAI 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + 简介核验）</b>：'
        f'{ai_list}。非 AI 的 {len(non_ai)} 个为 {non_ai_txt}。'
        f'七个新入榜项目中，hyperframes、openai/skills、openai-cookbook 为官方或大厂 AI 应用/示例，'
        f'scrcpy、horizon、qBittorrent 为经典开源工具回归，free-claude-code 为遵循 ToS 的多 harness 模型路由器（非规避访问类，沿用先例）；'
        f'Hentai-Park 为 18+ 内容聚合客户端，不属于规避访问类工具，按既定口径正常收录并以中性技术口径介绍。</li>'
    )

    ins.append(
        '<li><b>主题观察：编码智能体工具链 + 官方 AI 技能/示例集中回归</b>——'
        '<b>context-mode / openai/skills / free-claude-code</b> 分别从上文治理、Codex 技能目录与多模型路由切入编码智能体；'
        '<b>hyperframes / openai-cookbook</b> 代表官方 AI 应用与 API 示例；'
        '<b>shannon / llmfit</b> 覆盖 AI 渗透测试与本地模型选型；'
        '<b>scrcpy / qBittorrent / horizon</b> 则是投屏、下载与游戏重写等经典开源工具回归。'
        '值得注意的是，今日涨幅第一再度是非 AI 项目，延续 12-14「低星高增非 AI 项目登顶」的特征。</li>'
    )

    m300k = [r for r in repos if r[3] >= 100000]
    m300k_txt = "、".join(f"{r[0].split('/')[-1]}（{r[3]:,}）" for r in m300k)
    near = [r for r in repos if 35000 <= r[3] < 100000]
    near_txt = "、".join(f"{r[0].split('/')[-1]}（{r[3]:,}）" for r in near)
    ins.append(
        f'<li><b>里程碑观察</b>：今日有 <b>{len(m300k)} 座 10 万+ 星仓库</b>：{m300k_txt}；'
        f'{near_txt} 紧随其后，其中 context-mode 距 4 万仅 508 星。'
        f'低星高增集中在 Hentai-Park（15,550 星单日 +{top[4]:,}）与 libredesk（5,082 星 +{repos[3][4]:,}）。'
        f'无 100 万+ 星项目。</li>'
    )

    ins.append(
        f'<li><b>数据可信度说明</b>：原始页面 572,884 字节、完整闭合、{len(repos)} 个 Box-row，'
        f'本地文件 mtime 12:31 CST（抓取于本轮运行开始后）；WebFetch 独立视图给出相同的 {len(repos)} 个仓库、'
        f'相同展示顺序与相同涨幅序列，逐项求和同为 +{total:,}，两侧一致，'
        f'仅累计星数存在数星缓存滞后，故累计 Star 以原始 HTML 为准。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 15)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: TypeScript / Python / Rust / JavaScript / Go / C / C++
    # / Jupyter Notebook are all covered by v26's LANG_COLORS.

    assert len(REPOS) == 13
    assert sum(r[4] for r in REPOS) == 10033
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

    print("\nSummary: 13 repos, +10,033 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
