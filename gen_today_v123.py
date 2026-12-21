"""Generate GitHub Trending report for 2026-12-08 (v123).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 608,910 chars / 608,921 bytes, complete document
ending in </html>, exactly 16 Box-row articles; raw file mtime
2026-12-08 13:19:11 CST while the run started ~13:18:40 CST -> freshness
confirmed. WebFetch cross-check: SAME 16 repos, SAME display order, SAME
stars-today values (1293/2852/573/1306/582/523/1026/483/305/1780/270/124/
432/219/712/684); both views +13,164. WebFetch's cumulative-star values lag
by a few stars; the raw HTML is authoritative for totals.

CONTENT JUDGMENT
----------------
Relative to 12-07 (12 repos): 10 carry-overs, 6 new faces, 2 drop-offs.
No circumvention/VPN tool, no political sensitivity. AI / Agent whitelist
verified per README: 11/16 (new entries magnitude / OpenCLI checked this
run; awesome-remote-job / flectar/mail / awesome-go are non-AI by README).
Non-AI 5: bitcoin, infisical, awesome-remote-job, flectar/mail, awesome-go.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-08"
TODAY_FMT = "2026年12月8日"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("Niko1221/Strata", "https://github.com/Niko1221/Strata", "C++", 56591, 2852,
     "可在消费级硬件上一键安装并运行大模型的本地推理引擎，覆盖 Intel、AMD、NVIDIA 与 Apple 平台；今日涨幅第一，同时也是累计 Star 56,591 的高增长头部项目。"),
    ("lukasz-madon/awesome-remote-job", "https://github.com/lukasz-madon/awesome-remote-job", "", 54583, 1780,
     "远程工作资源与职位精选清单，涵盖远程岗位平台、协作工具与各国社区；今日涨幅第二，累计 Star 54,583，为今日唯一未标注主语言的榜单项目。"),
    ("thesysdev/openui", "https://github.com/thesysdev/openui", "TypeScript", 20849, 1306,
     "生成式 UI 的开放标准，让模型直接输出可渲染的界面组件；今日涨幅第三，累计 Star 20,849，已突破 2 万。"),
    ("RinDig/icm-architect", "https://github.com/RinDig/icm-architect", "Python", 9144, 1293,
     "把流程、想法或问题设计成 ICM 工作区的 Agent 技能：用编号目录表达步骤顺序、层级表达上下文边界、Markdown 文件承载状态，可被 Claude Code、Codex、Cursor 等智能体读取；今日涨幅第四，同时是 GitHub 原始榜单首位，累计 Star 9,144。"),
    ("magnitudedev/magnitude", "https://github.com/magnitudedev/magnitude", "Rust", 12042, 1026,
     "开源本地推理引擎，把模型切分到 GPU、内存与 SSD 上运行，让普通 Mac 与 PC 也能承载大模型，支持 Apple Silicon、NVIDIA、AMD、Intel 乃至纯 CPU；今日涨幅第五，累计 Star 12,042。"),
    ("tt-a1i/archify", "https://github.com/tt-a1i/archify", "JavaScript", 105713, 712,
     "把想法、计划或代码库转成交互式示意图与单页答案的 Agent 技能，提供 10 种图表类型、架构诊断、故事视频与 PR 走查，适配 Claude Code、Codex、Cursor；今日涨幅第六，累计 Star 105,713。"),
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 8680, 684,
     "面向红队安全评估的自主渗透测试智能体，把攻击链发现与验证交给 Agent 执行；今日涨幅第七，累计 Star 8,680。"),
    ("Infisical/infisical", "https://github.com/Infisical/infisical", "TypeScript", 33160, 582,
     "开源安全基础设施平台，统一管理密钥、证书、访问权限与 AI Agent 凭据；今日涨幅第八，累计 Star 33,160。"),
    ("bitcoin/bitcoin", "https://github.com/bitcoin/bitcoin", "C++", 92119, 573,
     "Bitcoin Core 的集成与预发布代码树，负责 P2P 网络区块与交易的全量验证，并附带可选钱包与图形界面；今日涨幅第九，累计 Star 92,119。"),
    ("jesdga95/basalt", "https://github.com/jesdga95/basalt", "C++", 4158, 523,
     "面向 NVIDIA Blackwell 显卡的本地大模型推理引擎，兼容 OpenAI 与 Anthropic API；今日涨幅第十，累计 Star 4,158，属典型低星高增项目。"),
    ("unslothai/unsloth", "https://github.com/unslothai/unsloth", "Python", 82204, 483,
     "本地运行与训练大模型及扩散模型的 UI，支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、MiniMax-H3、Gemma 4、FLUX 等模型；今日涨幅第十一，累计 Star 82,204。"),
    ("ChromeDevTools/chrome-devtools-mcp", "https://github.com/ChromeDevTools/chrome-devtools-mcp", "TypeScript", 61855, 432,
     "把 Chrome DevTools 暴露为 MCP Server 与 CLI，让编码智能体调试真实浏览器的性能、网络与控制台；今日涨幅第十二，累计 Star 61,855。"),
    ("jundot/omlx", "https://github.com/jundot/omlx", "Python", 25057, 305,
     "为 Apple Silicon 优化的 LLM 推理服务器，支持连续批处理、分层 KV 缓存与 SSD 缓存，可从 macOS 菜单栏管理；今日涨幅第十三，累计 Star 25,057。"),
    ("flectar/mail", "https://github.com/flectar/mail", "Rust", 3196, 270,
     "从零构建的原生邮件客户端，主打极速启动与低资源占用，空闲时私有内存约 20 MB；今日涨幅第十四，累计 Star 3,196。"),
    ("avelino/awesome-go", "https://github.com/avelino/awesome-go", "Go", 198279, 219,
     "Go 语言框架、库与软件的经典精选清单，长期作为 Go 生态入口；今日涨幅第十五，累计 Star 198,279，逼近 20 万。"),
    ("jackwener/OpenCLI", "https://github.com/jackwener/OpenCLI", "JavaScript", 32344, 124,
     "把任意网站转换为 CLI，并让 AI 智能体复用已登录的浏览器会话执行确定性操作，也支持在页面上直接做浏览器自动化；今日涨幅末位，累计 Star 32,344。"),
]

AI_NAMES = {
    "Niko1221/Strata",
    "thesysdev/openui",
    "RinDig/icm-architect",
    "magnitudedev/magnitude",
    "tt-a1i/archify",
    "BitterSecurity/Decepticon",
    "unslothai/unsloth",
    "ChromeDevTools/chrome-devtools-mcp",
    "jundot/omlx",
    "jackwener/OpenCLI",
    "jesdga95/basalt",
}

NON_AI_REASON = {
    "lukasz-madon/awesome-remote-job": "远程工作资源清单",
    "Infisical/infisical": "密钥与访问管理平台",
    "bitcoin/bitcoin": "P2P 数字货币节点与钱包",
    "flectar/mail": "原生邮件客户端",
    "avelino/awesome-go": "Go 生态资源清单",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[3]  # GitHub original #1 = RinDig/icm-architect
    ins = []

    ins.append(
        f'<li><b>{top[0].split("/")[-1]} 今日涨星最快，但 GitHub 原始榜单首位另有其人</b>：'
        f'单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
        f'累计 Star {top[3]:,}；而原始榜单第 1 位是 <b>{rank1[0]}</b>（+{rank1[4]:,}），'
        f'按今日涨幅重排后列第 4。GitHub 榜单并非按当日涨幅排序，本报告统一按新增 Star 重排。</li>'
    )

    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "—"] = lang_stats.get(r[2] or "—", 0) + 1
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])) if l != "Python")
    ins.append(
        f'<li><b>Python 以 {lang_stats.get("Python", 0)}/{len(repos)} 席居首</b>：'
        f'覆盖 icm-architect、Decepticon、unsloth、omlx；'
        f'其余为 {others}，共 {len(lang_stats)} 类（含 1 个未标注主语言的项目）。'
        f'全部语言均在 v26 色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    ins.append(
        f'<li><b>头部三强贡献约 {round(trio / total * 100)}% 增量</b>：'
        f'Strata（+{top[4]:,}）、awesome-remote-job（+{second[4]:,}）与 openui（+{third[4]:,}）合计 '
        f'+{trio:,}；16 个仓库中有 5 席单日破千，长尾由 OpenCLI +{repos[-1][4]:,} 收尾。</li>'
    )

    rise = round((total - 8275) / 8275 * 100)
    ins.append(
        f'<li><b>热度大幅回升约 {rise}%，仓库数由 12 增至 16</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 12-07（+8,275 / 12 个仓库）显著上升，为 12-04 以来最高。'
        f'近期走势 12-04 +9,603 → 12-05 +2,211 → 12-06 +6,931 → 12-07 +8,275 → 今日 +13,164。'
        f'16 条为完整 HTML（以 &lt;/html&gt; 结尾、16 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>榜单换血：新面孔 6、延续 10、掉榜 2</b>：相对 12-07，'
        f'新入榜的是 magnitude、awesome-remote-job、flectar/mail、OpenCLI、awesome-go、archify；'
        f'延续项目为 Strata、openui、icm-architect、Decepticon、infisical、bitcoin、basalt、unsloth、'
        f'chrome-devtools-mcp、omlx；openworker 与 wacrm 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 5 个为 {non_ai_txt}。'
        f'Infisical 虽管理 AI Agent 凭据，但本体是密钥/证书平台，按 09-29 的 dbx 口径不计入 AI；'
        f'magnitude 与 OpenCLI 的 README 已于本次抓取后逐项核验。</li>'
    )

    ins.append(
        '<li><b>主题观察：本地推理五席、Agent 工具链六席</b>——'
        '<b>Strata / magnitude / basalt / unsloth / omlx</b> 覆盖消费级硬件、跨 GPU-内存-SSD 分层、'
        'Blackwell 专用、本地训练与 Apple Silicon 服务端；'
        '<b>icm-architect / openui / archify / OpenCLI / chrome-devtools-mcp / Decepticon</b> '
        '串起技能架构、生成式 UI、图示技能、网站 CLI 化、浏览器调试与红队评估；'
        '另有 awesome-remote-job 与 awesome-go 两份清单及 bitcoin、infisical、flectar/mail 三点支撑。</li>'
    )

    ins.append(
        '<li><b>里程碑观察</b>：今日有 <b>2 座 10 万+ 星仓库</b>——'
        '<b>awesome-go 198,279</b> 距 20 万仅 1,721 星、<b>archify 105,713</b>；'
        'bitcoin 92,119、unsloth 82,204、chrome-devtools-mcp 61,855、Strata 56,591、awesome-remote-job 54,583 紧随其后。'
        'Strata 单日 +2,852 为近两周最高；awesome-remote-job 以 +1,780 冲到第二，'
        'basalt 仅 4,158 星却单日 +523、flectar/mail 3,196 星 +270，属低星高增。无 100 万+。</li>'
    )

    ins.append(
        '<li><b>数据可信度说明</b>：原始页面 608,910 字符 / 608,921 字节、完整闭合、16 个 Box-row，'
        '本地文件 mtime 13:19:11（抓取于 13:18:40 后启动）；WebFetch 独立视图给出相同的 16 个仓库、'
        '相同展示顺序与相同涨幅序列，两侧合计均为 +13,164，故榜单条数与增量真实可靠。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 8)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: Python / TypeScript / C++ / Rust / JavaScript / Go / (none)
    # are all covered by v26's LANG_COLORS ("" is rendered via the "—" branch).

    assert len(REPOS) == 16
    assert sum(r[4] for r in REPOS) == 13164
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

    print("\nSummary: 16 repos, +13,164 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
