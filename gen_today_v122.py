"""Generate GitHub Trending report for 2026-12-07 (v122).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 560,585 chars / 560,598 bytes, complete document
ending in </html>, exactly 12 Box-row articles; raw file mtime
2026-12-07 13:18:09 CST while the run started ~13:17:50 CST -> freshness
confirmed. WebFetch cross-check: SAME 12 repos, SAME display order, SAME
stars-today values (1170/276/427/306/304/702/405/2723/476/1056/357/73);
both views +8,275. WebFetch's cumulative-star values lag by a few stars;
the raw HTML is authoritative for totals.

CONTENT JUDGMENT
----------------
Relative to 12-06 (14 repos): 8 carry-overs, 4 new faces, 6 drop-offs.
No circumvention/VPN tool, no political sensitivity. AI / Agent whitelist
verified per README: 9/12 (new entries basalt / icm-architect / openworker
checked this run). Non-AI 3: infisical (secrets platform), wacrm (WhatsApp
CRM), bitcoin (P2P digital currency).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-07"
TODAY_FMT = "2026年12月7日"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("RinDig/icm-architect", "https://github.com/RinDig/icm-architect", "Python", 7550, 2723,
     "把流程、想法或问题设计成 ICM 工作区的 Agent 技能：用编号目录表达步骤顺序、层级表达上下文边界、Markdown 文件承载状态，遵循开放的 Agent Skills 格式，可被 Claude Code、Codex、Cursor 等智能体读取；今日涨幅第一，累计 Star 7,550。"),
    ("Niko1221/Strata", "https://github.com/Niko1221/Strata", "C++", 54523, 1170,
     "可在消费级硬件上一键安装并运行大模型的本地推理引擎，覆盖 Intel、AMD、NVIDIA 与 Apple 平台；今日涨幅第二，同时是 GitHub 原始榜单首位，累计 Star 54,523。"),
    ("thesysdev/openui", "https://github.com/thesysdev/openui", "TypeScript", 19570, 1056,
     "生成式 UI 的开放标准，让模型直接输出可渲染的界面组件；今日涨幅第三，累计 Star 19,550，逼近 2 万。"),
    ("Infisical/infisical", "https://github.com/Infisical/infisical", "TypeScript", 32693, 702,
     "开源安全基础设施平台，统一管理密钥、证书、访问权限与 AI Agent 凭据；今日涨幅第四，累计 Star 32,693。"),
    ("unslothai/unsloth", "https://github.com/unslothai/unsloth", "Python", 81764, 476,
     "本地运行与训练大模型及扩散模型的 UI，支持 GGUF、MLX、Qwen、DeepSeek、Gemma、FLUX 等模型；今日涨幅第五，累计 Star 81,764，为今日上榜仓库中星数最高者。"),
    ("andrewyng/openworker", "https://github.com/andrewyng/openworker", "Python", 21541, 427,
     "面向日常工作的桌面 AI 应用与 Harness SDK，可调研、写作、审代码并跨工具执行任务，支持本地模型与逐项操作审批；今日涨幅第六，累计 Star 21,541。"),
    ("ChromeDevTools/chrome-devtools-mcp", "https://github.com/ChromeDevTools/chrome-devtools-mcp", "TypeScript", 61439, 405,
     "把 Chrome DevTools 暴露为 MCP Server 与 CLI，让编码智能体调试真实浏览器的性能、网络与控制台；今日涨幅第七，累计 Star 61,439。"),
    ("ArnasDon/wacrm", "https://github.com/ArnasDon/wacrm", "TypeScript", 3658, 357,
     "可自托管的 WhatsApp CRM 模板，提供共享收件箱、联系人、销售管道、群发与无代码自动化；今日涨幅第八，累计 Star 3,658。"),
    ("jundot/omlx", "https://github.com/jundot/omlx", "Python", 24817, 306,
     "为 Apple Silicon 优化的 LLM 推理服务器，支持连续批处理、分层 KV 缓存与 SSD 缓存，可从 macOS 菜单栏管理；今日涨幅第九，累计 Star 24,817。"),
    ("jesdga95/basalt", "https://github.com/jesdga95/basalt", "C++", 3548, 304,
     "面向 NVIDIA Blackwell 显卡的本地大模型推理引擎，支持 Qwen、DeepSeek、Gemma 等新模型并兼容 OpenAI 与 Anthropic API；今日涨幅第十，累计 Star 3,548，为典型低星高增项目。"),
    ("bitcoin/bitcoin", "https://github.com/bitcoin/bitcoin", "C++", 91808, 276,
     "Bitcoin Core 的集成与预发布代码树，负责 P2P 网络区块与交易的全量验证，并附带可选钱包与图形界面；今日涨幅第十一，累计 Star 91,808。"),
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 7967, 73,
     "面向红队安全评估的自主渗透测试智能体，把攻击链发现与验证交给 Agent 执行；今日涨幅末位，累计 Star 7,967。"),
]

AI_NAMES = {
    "RinDig/icm-architect",
    "Niko1221/Strata",
    "thesysdev/openui",
    "andrewyng/openworker",
    "ChromeDevTools/chrome-devtools-mcp",
    "unslothai/unsloth",
    "jundot/omlx",
    "jesdga95/basalt",
    "BitterSecurity/Decepticon",
}

NON_AI_REASON = {
    "Infisical/infisical": "密钥与访问管理平台",
    "ArnasDon/wacrm": "WhatsApp 客户关系管理系统",
    "bitcoin/bitcoin": "P2P 数字货币节点与钱包",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[1]  # GitHub original #1 = Niko1221/Strata
    ins = []

    ins.append(
        f'<li><b>{top[0].split("/")[-1]} 今日涨星最快，但 GitHub 原始榜单首位另有其人</b>：'
        f'单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
        f'累计 Star {top[3]:,}；而原始榜单第 1 位是 <b>{rank1[0]}</b>（+{rank1[4]:,}），'
        f'按今日涨幅重排后列第 2。GitHub 榜单并非按当日涨幅排序，本报告统一按新增 Star 重排。</li>'
    )

    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "—"] = lang_stats.get(r[2] or "—", 0) + 1
    top_langs = [l for l, c in lang_stats.items() if c == max(lang_stats.values())]
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])) if l not in top_langs)
    ins.append(
        f'<li><b>Python 以 {lang_stats.get("Python", 0)}/{len(repos)} 席居首</b>：'
        f'覆盖 icm-architect、openworker、unsloth、omlx、Decepticon；'
        f'其余为 {others}，共 {len(lang_stats)} 类语言。'
        f'全部语言均在 v26 色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    ins.append(
        f'<li><b>头部三强贡献约 {round(trio / total * 100)}% 增量</b>：'
        f'icm-architect（+{top[4]:,}）、Strata（+{second[4]:,}）与 openui（+{third[4]:,}）合计 '
        f'+{trio:,}；12 个仓库中有 3 席单日破千，长尾由 Decepticon +{repos[-1][4]:,} 收尾。</li>'
    )

    rise = round((total - 6931) / 6931 * 100)
    ins.append(
        f'<li><b>热度继续回升约 {rise}%，但仓库数由 14 缩至 12</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 12-06（+6,931 / 14 个仓库）上升；近期走势 12-03 +9,686 → 12-04 +9,603 → '
        f'12-05 +2,211 → 12-06 +6,931 → 今日 +8,275。'
        f'12 条为完整 HTML（以 &lt;/html&gt; 结尾、12 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>榜单继续换血：新面孔 4、延续 8、掉榜 6</b>：相对 12-06，'
        f'新入榜的是 icm-architect、openworker、basalt、Decepticon（其中 openworker 与 Decepticon 曾在 12-05 出现）；'
        f'延续项目为 Strata、bitcoin、omlx、infisical、chrome-devtools-mcp、unsloth、openui、wacrm；'
        f'awesome-design-md、skills、free-claude-code、cursor/plugins、llama.cpp、figma/mcp-server-guide 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 3 个为 {non_ai_txt}。'
        f'Infisical 虽管理 AI Agent 凭据，但本体是密钥/证书平台，按 09-29 的 dbx 口径不计入 AI；'
        f'basalt、icm-architect、openworker 的 README 已于本次抓取后逐项核验。</li>'
    )

    ins.append(
        '<li><b>主题观察：本地推理占四席，Agent 工作流占五席</b>——'
        '<b>Strata / basalt / unsloth / omlx</b> 覆盖消费级显卡、Blackwell、Apple Silicon 到本地训练，'
        '<b>icm-architect / openworker / chrome-devtools-mcp / openui</b> 串起技能、桌面助手、浏览器调试与生成式 UI，'
        '<b>Decepticon</b> 则是红队安全评估智能体；另有 infisical、wacrm、bitcoin 属于基础设施与垂直应用。</li>'
    )

    ins.append(
        '<li><b>里程碑观察</b>：今日榜单<b>无 10 万+ 星仓库</b>（近期少见），最高为 '
        '<b>bitcoin 91,808</b>，其次 <b>unsloth 81,764</b>、chrome-devtools-mcp 61,439、Strata 54,523；'
        'openui 19,550 距 2 万仅 450 星、Decepticon 7,967 逼近 8 千、icm-architect 7,550 以 +2,723 成为单日冠军；'
        'basalt 仅 3,548 星却单日 +304，属低星高增。</li>'
    )

    ins.append(
        '<li><b>数据可信度说明</b>：原始页面 560,585 字符 / 560,598 字节、完整闭合、12 个 Box-row，'
        '本地文件 mtime 13:18:09（抓取于 13:17:50 后启动）；WebFetch 独立视图给出相同的 12 个仓库、'
        '相同展示顺序与相同涨幅序列，两侧合计均为 +8,275，故榜单条数与增量真实可靠。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 7)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: Python / TypeScript / C++ -- all in v26's LANG_COLORS.

    assert len(REPOS) == 12
    assert sum(r[4] for r in REPOS) == 8275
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

    print("\nSummary: 12 repos, +8,275 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
