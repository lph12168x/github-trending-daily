"""Generate GitHub Trending report for 2026-12-06 (v121).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 584,733 bytes, complete document ending in </html>,
exactly 14 Box-row articles; raw file mtime 2026-12-06 12:31:57 CST, while
the run started 12:31:40 CST -> freshness confirmed. WebFetch cross-check:
SAME 14 repos, SAME display order, SAME stars-today values
(499/81/181/1125/307/804/173/274/964/397/14/345/1600/167); both views +6,931.

CONTENT JUDGMENT
----------------
Relative to 12-05 (11 repos): 8 new faces, 6 carry-overs, 5 drop-offs.
No circumvention/VPN tool, no political sensitivity. AI / Agent whitelist
verified per README: 11/14. Non-AI 3: bitcoin, infisical (secrets platform),
wacrm (WhatsApp CRM). awesome-design-md has no primary language on GitHub,
displayed as "—" which is present in v26's LANG_COLORS.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-06"
TODAY_FMT = "2026年12月6日"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("VoltAgent/awesome-design-md", "https://github.com/VoltAgent/awesome-design-md", "—", 134998, 1600,
     "面向 AI 编码智能体的 DESIGN.md 设计系统合集，收录 134 份主流网站设计语言的模式、令牌与规则分析，放入项目根目录即可让 Agent 生成风格一致的界面；今日涨幅第一，GitHub 原榜未标注主语言。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 340614, 1125,
     "工程师日常使用的 Agent 技能集，直接从作者的 .agents 目录整理而来，强调小巧、可组合并适配真实工程流程；今日涨幅第二、原始榜单第 4 位，累计 Star 340,614 已突破 34 万。"),
    ("thesysdev/openui", "https://github.com/thesysdev/openui", "TypeScript", 18381, 964,
     "生成式 UI 开放标准与全栈框架，让模型输出可直接渲染的界面组件；今日涨幅第三，累计 Star 18,381。"),
    ("Niko1221/Strata", "https://github.com/Niko1221/Strata", "C++", 52160, 804,
     "可在消费级硬件上一键运行大模型的本地推理引擎，覆盖 Intel、AMD、NVIDIA 与 Apple 芯片，支持聊天、编码与图像工作流；今日涨幅第四，累计 Star 52,160。"),
    ("Infisical/infisical", "https://github.com/Infisical/infisical", "TypeScript", 32064, 499,
     "开源安全基础设施平台，统一管理密钥、证书、特权访问与 AI Agent 凭据；今日涨幅第五，同时是 GitHub 原始榜单首位，累计 Star 32,064。"),
    ("Alishahryar1/free-claude-code", "https://github.com/Alishahryar1/free-claude-code", "Python", 77409, 397,
     "把 Claude Code、Codex、OpenCode 等 12 种编码 Harness 路由到多个模型提供商的开源工具，支持终端、IDE、手机与浏览器会话；今日涨幅第六，累计 Star 77,409。"),
    ("ChromeDevTools/chrome-devtools-mcp", "https://github.com/ChromeDevTools/chrome-devtools-mcp", "TypeScript", 61050, 345,
     "把 Chrome DevTools 暴露为 MCP Server 与 CLI，让编码智能体操控真实浏览器，完成性能追踪、网络与控制台调试及自动化；今日涨幅第七，累计 Star 61,050。"),
    ("bitcoin/bitcoin", "https://github.com/bitcoin/bitcoin", "C++", 91340, 307,
     "Bitcoin Core 的集成与预发布代码树，负责 P2P 网络区块与交易的全量验证，并附带可选钱包与图形界面；今日涨幅第八，累计 Star 91,340。"),
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 21942, 274,
     "Cursor 官方插件规范与插件集合，覆盖教学、持续学习、团队工作流与深度代码审查，每个插件自带清单文件；今日涨幅第九，累计 Star 21,942。"),
    ("unslothai/unsloth", "https://github.com/unslothai/unsloth", "Python", 81290, 181,
     "本地运行与训练大模型及扩散模型的 UI，支持 GGUF、MLX、Qwen、DeepSeek、Gemma、FLUX 等模型；今日涨幅第十，累计 Star 81,290，为新上榜项目中唯一 8 万+ 仓库。"),
    ("ggml-org/llama.cpp", "https://github.com/ggml-org/llama.cpp", "C++", 137696, 173,
     "以 C/C++ 实现的大模型推理引擎，面向本地与边缘设备提供高效推理；今日涨幅第十一，累计 Star 137,696。"),
    ("ArnasDon/wacrm", "https://github.com/ArnasDon/wacrm", "TypeScript", 3305, 167,
     "可自托管的 WhatsApp CRM 模板，提供共享收件箱、联系人、销售管道、群发与无代码自动化；今日涨幅第十二，累计 Star 3,305。"),
    ("jundot/omlx", "https://github.com/jundot/omlx", "Python", 24527, 81,
     "为 Apple Silicon 优化的 LLM 推理服务器，支持连续批处理、分层 KV 缓存与 SSD 缓存，可从 macOS 菜单栏管理；今日涨幅第十三，累计 Star 24,527。"),
    ("figma/mcp-server-guide", "https://github.com/figma/mcp-server-guide", "Python", 2426, 14,
     "Figma 官方 MCP Server 使用指南与技能示例，把设计文件信息提供给 AI Agent 以生成代码，并支持从 MCP 客户端回写画布；今日涨幅末位，累计 Star 2,426。"),
]

AI_NAMES = {
    "VoltAgent/awesome-design-md",
    "mattpocock/skills",
    "thesysdev/openui",
    "Niko1221/Strata",
    "Alishahryar1/free-claude-code",
    "ChromeDevTools/chrome-devtools-mcp",
    "cursor/plugins",
    "unslothai/unsloth",
    "ggml-org/llama.cpp",
    "jundot/omlx",
    "figma/mcp-server-guide",
}

NON_AI_REASON = {
    "Infisical/infisical": "密钥与访问管理平台",
    "bitcoin/bitcoin": "P2P 数字货币节点与钱包",
    "ArnasDon/wacrm": "WhatsApp 客户关系管理系统",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[4]  # GitHub original #1 = Infisical/infisical
    ins = []

    ins.append(
        f'<li><b>{top[0].split("/")[-1]} 今日涨星最快，但 GitHub 原始榜单首位另有其人</b>：'
        f'单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
        f'累计 Star {top[3]:,}；而原始榜单第 1 位是 <b>{rank1[0]}</b>（+{rank1[4]:,}），'
        f'按今日涨幅重排后仅列第 5。GitHub 榜单并非按当日涨幅排序，本报告统一按新增 Star 重排。</li>'
    )

    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "—"] = lang_stats.get(r[2] or "—", 0) + 1
    top_langs = [l for l, c in lang_stats.items() if c == max(lang_stats.values())]
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])) if l not in top_langs)
    ins.append(
        f'<li><b>{"与".join(top_langs)} 以 {max(lang_stats.values())}/{len(repos)} 席居首</b>：'
        f'TypeScript 覆盖 openui、infisical、chrome-devtools-mcp、cursor/plugins、wacrm 五席；'
        f'其余分布：{others}，共 {len(lang_stats)} 类。'
        f'awesome-design-md 原榜未标注主语言，以“—”展示；全部语言均在色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    ins.append(
        f'<li><b>头部三强贡献约 {round(trio / total * 100)}% 增量</b>：'
        f'awesome-design-md（+{top[4]:,}）、skills（+{second[4]:,}）与 openui（+{third[4]:,}）合计 '
        f'+{trio:,}；14 个仓库中有 2 席单日破千，长尾由 figma/mcp-server-guide +{repos[-1][4]:,} 收尾。</li>'
    )

    rise = round((total - 2211) / 2211 * 100)
    ins.append(
        f'<li><b>热度回升约 {rise}%，仓库数由 11 增至 14</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 12-05（+2,211 / 11 个仓库）显著反弹；近期走势 12-02 +10,386 → 12-03 +9,686 → '
        f'12-04 +9,603 → 12-05 +2,211 → 今日 +6,931。'
        f'14 条为完整 HTML（以 &lt;/html&gt; 结尾、14 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>周末榜单继续换血：新面孔 8、延续 6、掉榜 5</b>：相对 12-05，'
        f'新入榜的是 awesome-design-md、Strata、free-claude-code、unsloth、llama.cpp、wacrm、omlx、figma/mcp-server-guide；'
        f'延续项目为 skills、bitcoin、openui、infisical、cursor/plugins、chrome-devtools-mcp；'
        f'openworker、葡语 CS 课程、Droidspaces-OSS、Decepticon、TradingAgents 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 3 个为 {non_ai_txt}。'
        f'Infisical 虽管理 AI Agent 凭据，但本体是密钥/证书平台，按 09-29 的 dbx 口径不计入 AI；'
        f'free-claude-code 是模型/Harness 路由工具，不属翻墙或规避访问类工具，按 09-30 口径保留。</li>'
    )

    ins.append(
        '<li><b>主题观察：本地推理 + 设计上下文，双线并行</b>——'
        '<b>awesome-design-md</b> 把 134 份 DESIGN.md 变成 Agent 可直读的设计上下文，'
        '<b>Strata / oMLX / llama.cpp / unsloth</b> 四席聚焦消费级硬件上的本地推理，'
        '<b>free-claude-code</b> 将 12 种编码 Harness 路由到多提供商模型，'
        '<b>openui / figma-mcp-server-guide / chrome-devtools-mcp / cursor plugins</b> 则串起设计到代码的工作流。</li>'
    )

    ins.append(
        '<li><b>里程碑观察</b>：今日三座 10 万+ 星仓库——'
        '<b>mattpocock/skills 340,614</b> 突破 34 万、<b>llama.cpp 137,696</b>、'
        '<b>awesome-design-md 134,998</b> 逼近 13.5 万；'
        'bitcoin 91,340 逼近 9.2 万、unsloth 81,290 站上 8 万、free-claude-code 77,409、'
        'chrome-devtools-mcp 61,050、Strata 52,160 构成中坚梯队；'
        'figma/mcp-server-guide 仅 2,426 星且 +14，为典型低增量长尾。今日无 100 万+ 仓库。</li>'
    )

    ins.append(
        '<li><b>数据可信度说明</b>：原始页面 584,733 字节、完整闭合、14 个 Box-row，'
        '本地文件 mtime 12:31:57（抓取于 12:31:40 启动）；WebFetch 独立视图给出相同的 14 个仓库、'
        '相同展示顺序与相同涨幅序列，两侧合计均为 +6,931，故榜单条数与增量真实可靠。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 6)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: TypeScript / Python / C++ / Shell / —
    # all present in v26's LANG_COLORS, no patch needed.

    assert len(REPOS) == 14
    assert sum(r[4] for r in REPOS) == 6931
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

    print("\nSummary: 14 repos, +6,931 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
