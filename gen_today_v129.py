"""Generate GitHub Trending report for 2026-12-16 (v129).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 550,009 bytes, complete document ending in </html>,
exactly 11 Box-row articles; raw file mtime 2026-12-16 12:32:01 CST, written
after the run started (12:31:25) -> freshness confirmed. WebFetch cross-check:
SAME 11 repos, SAME display order, SAME stars-today values
(1685/3193/672/1216/2654/588/968/76/953/621/106), summing to +12,732 in
both views. WebFetch cumulative-star counts lag by a few stars; the raw HTML
is authoritative.

CONTENT JUDGMENT
----------------
Relative to 12-15 (13 repos): 5 carry-overs, 6 new faces, 8 drop-offs.
No circumvention/VPN tool and no political sensitivity. The 18+ content
aggregator Hentai-Park is included under the established rule (only
access-circumvention tools are excluded) and described in neutral technical
terms. Decepticon is an autonomous AI red-team agent with an explicit
"written authorization required" disclaimer (authorized pentest, not a
circumvention tool) -- included and counted as AI. AI / Agent whitelist: 8/11;
non-AI 3 (horizon, Hentai-Park, rusty-teams -- the latter's MCP agents are an
opt-in side feature, dbx precedent).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-16"
TODAY_FMT = "2026年12月16日"
PREV_TOTAL = 10033   # 12-15, the immediately preceding issue (denominator for trend %)
PREV_DATE = "12-15"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("heygen-com/hyperframes", "https://github.com/heygen-com/hyperframes", "TypeScript", 107084, 3193,
     "HeyGen 开源的 AI 视频编辑器，可剪辑自有素材，也能借助 Claude Code、Codex 或免费 Studio 应用创作与二创视频，通过编写 HTML 渲染 MP4；今日涨幅第一，累计 Star 107,084，也是今日四座 10 万+ 之一。"),
    ("twobirdsfly/Hentai-Park", "https://github.com/twobirdsfly/Hentai-Park", "TypeScript", 17638, 2654,
     "跨平台成人向内容聚合客户端，把图集、视频、音声、小说与游戏资源的检索、排行榜、阅读播放、订阅追更与离线下载整合到一处，支持聚合搜索与隐私保护；今日涨幅第二，累计 Star 17,638，延续低星高增特征。"),
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 16451, 1685,
     "面向红队的自主 AI 渗透测试智能体，以 LangGraph 编排 16 个专职智能体模拟完整攻击链（侦察、利用、提权、横向移动与 C2），在 Kali 沙箱中运行并明确要求须获系统所有者书面授权；今日涨幅第三且为 GitHub 原始榜单首位，累计 Star 16,451。"),
    ("horizon-rust/horizon", "https://github.com/horizon-rust/horizon", "Rust", 14136, 1216,
     "用 Rust 重写的 Minecraft 26.3 版本实现；今日涨幅第四，累计 Star 14,136。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "JavaScript", 41325, 968,
     "免费本地插件，把工具输出移出编码智能体的上下文窗口，通过沙箱与 SQLite FTS5 检索将上下文占用降低约 99%，兼容 11 个主流编码智能体且零遥测；今日涨幅第五，累计 Star 41,325。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 348505, 953,
     "面向工程师的 AI 编码智能体技能集，以可复用的技能定义沉淀软件工程方法论；今日涨幅第六，累计 Star 348,505，是今日累计星数最高的仓库。"),
    ("NousResearch/hermes-agent", "https://github.com/NousResearch/hermes-agent", "Python", 273120, 672,
     "Nous Research 推出的自我成长型智能体，提供终端运行、记忆与工具调用能力并配套活跃社区；今日涨幅第七，累计 Star 273,120，是今日第三座 10 万+ 仓库。"),
    ("danieldaeschle/rusty-teams", "https://github.com/danieldaeschle/rusty-teams", "Rust", 1976, 621,
     "用 Rust 与 GPUI 编写的原生 Microsoft Teams 客户端，登录工作账号即可在 Windows、Linux 与 macOS 使用，提供离线全文搜索、原生通话与本地缓存，本地 MCP 智能体默认关闭仅作附属能力；今日涨幅第八，累计 Star 仅 1,976，是今日最典型的低星高增新面孔。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 338650, 588,
     "可落地的智能体技能框架与软件开发方法论，把编码智能体的技能组合与工程流程系统化；今日涨幅第九，累计 Star 338,650，为今日累计星数第二高的仓库。"),
    ("openai/plugins", "https://github.com/openai/plugins", "JavaScript", 9309, 106,
     "OpenAI 官方插件仓库；今日涨幅第十，累计 Star 9,309。"),
    ("shiyu-coder/Kronos", "https://github.com/shiyu-coder/Kronos", "Python", 49508, 76,
     "面向金融市场语言的基础模型，把市场时序数据当作一种语言来建模；今日涨幅末位，仅 +76 Stars，累计 Star 49,508。"),
]

AI_NAMES = {
    "heygen-com/hyperframes",
    "BitterSecurity/Decepticon",
    "mksglu/context-mode",
    "mattpocock/skills",
    "NousResearch/hermes-agent",
    "obra/superpowers",
    "openai/plugins",
    "shiyu-coder/Kronos",
}

NON_AI_REASON = {
    "twobirdsfly/Hentai-Park": "跨平台成人内容聚合客户端",
    "horizon-rust/horizon": "Minecraft Rust 重写（游戏实现）",
    "danieldaeschle/rusty-teams": "原生 Teams 客户端（MCP 智能体为可选附属功能）",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    original_first = "BitterSecurity/Decepticon（今日 +1,685，重排第三）"

    ins = []

    ins.append(
        f'<li><b>涨星冠军 hyperframes ≠ 原始榜单首位</b>：'
        f'<b>hyperframes</b> 单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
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
        f'hyperframes（+{top[4]:,}）、Hentai-Park（+{second[4]:,}）与 Decepticon（+{third[4]:,}）'
        f'合计 +{trio:,}；{len(repos)} 个仓库中 <b>{n_over_1k} 席单日破千</b>，'
        f'长尾由 {repos[-1][0].split("/")[-1]} 仅 +{repos[-1][4]} 收尾，头尾差距约 {ratio} 倍。</li>'
    )

    change = round((total - PREV_TOTAL) / PREV_TOTAL * 100)
    ins.append(
        f'<li><b>热度回升约 {change}%，仓库数收窄至 {len(repos)} 席</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 {PREV_DATE}（+{PREV_TOTAL:,} / 13 个仓库）继续升温，创近一周新高。'
        f'近期走势 12-10 +6,331 → 12-11 +9,548 → 12-14 +6,605 → {PREV_DATE} +10,033 → 今日 +{total:,}。'
        f'{len(repos)} 条为完整 HTML（以 &lt;/html&gt; 结尾、{len(repos)} 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>榜单换血：新面孔 6、延续 5、掉榜 8</b>：相对 {PREV_DATE}，'
        f'新入榜的是 Decepticon、mattpocock/skills、rusty-teams、superpowers、openai/plugins、Kronos；'
        f'延续项目为 hyperframes、Hentai-Park、horizon、context-mode、hermes-agent；'
        f'libredesk、shannon、llmfit、free-claude-code、scrcpy、openai/skills、openai-cookbook、qBittorrent 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + 简介核验）</b>：'
        f'{ai_list}。非 AI 的 {len(non_ai)} 个为 {non_ai_txt}。'
        f'Decepticon 经 README 核验为需书面授权的自主红队渗透测试智能体（非规避访问类）并计入 AI；'
        f'Hentai-Park 为 18+ 内容聚合客户端，不属于规避访问类工具，按既定口径正常收录并以中性技术口径介绍。</li>'
    )

    ins.append(
        '<li><b>主题观察：编码智能体技能治理 + 官方 AI 工具 + 安全红队三线并行</b>——'
        '<b>superpowers / mattpocock/skills / context-mode</b> 分别从技能框架、技能集与上下文治理切入编码智能体；'
        '<b>hyperframes / openai/plugins</b> 代表官方与大厂 AI 应用/插件；'
        '<b>Decepticon / shannon（昨日）</b> 延续 AI 安全红队热度；'
        '<b>hermes-agent / Kronos</b> 覆盖成长型智能体与金融基础模型。'
        '值得注意：今日涨幅第二仍是低星高增的 18+ 内容聚合客户端，非 AI 项目再度占据高位。</li>'
    )

    m300k = [r for r in repos if r[3] >= 100000]
    m300k_txt = "、".join(f"{r[0].split('/')[-1]}（{r[3]:,}）" for r in m300k)
    near = [r for r in repos if 35000 <= r[3] < 100000]
    near_txt = "、".join(f"{r[0].split('/')[-1]}（{r[3]:,}）" for r in near)
    ins.append(
        f'<li><b>里程碑观察</b>：今日有 <b>{len(m300k)} 座 10 万+ 星仓库</b>：{m300k_txt}；'
        f'{near_txt} 紧随其后。'
        f'低星高增集中在 rusty-teams（1,976 星单日 +{repos[7][4]:,}）与 Decepticon（16,451 星 +{third[4]:,}）。'
        f'无 100 万+ 星项目。</li>'
    )

    ins.append(
        f'<li><b>数据可信度说明</b>：原始页面 550,009 字节、完整闭合、{len(repos)} 个 Box-row，'
        f'本地文件 mtime 12:32 CST（抓取于本轮运行开始后）；WebFetch 独立视图给出相同的 {len(repos)} 个仓库、'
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
    base.TODAY = date(2026, 12, 16)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: TypeScript / Python / Rust / JavaScript / Shell
    # are all covered by v26's LANG_COLORS.

    assert len(REPOS) == 11
    assert sum(r[4] for r in REPOS) == 12732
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

    print("\nSummary: 11 repos, +12,732 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
