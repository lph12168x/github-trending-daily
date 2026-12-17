"""Generate GitHub Trending report for 2026-12-17 (v130).

DATA SOURCE (verified this run)
-------------------------------
curl via --resolve 140.82.114.3: rc=0, 559,120 bytes, complete document
ending in </html>, exactly 12 Box-row articles; raw file mtime 2026-12-17
12:38:45 CST, written after the run started (12:31:19) -> freshness confirmed.
WebFetch cross-check: SAME 12 repos, SAME display order, SAME stars-today
(620/825/2118/753/1313/2614/523/1040/173/6/48/33), summing to +10,066 in
both views. WebFetch cumulative-star counts lag by a few stars; the raw HTML
is authoritative.

CONTENT JUDGMENT
----------------
Relative to 12-16 (11 repos): 6 carry-overs, 6 new faces, 5 drop-offs.
No circumvention/VPN tool and no political sensitivity. AI / Agent whitelist:
7/12. Non-AI 5 (rusty-teams/horizon/passenger/trivy/fiber -- passenger's MCP
server and rusty-teams' optional MCP agents are side features, dbx precedent;
vllm-ascend counted as AI, LLM-dedicated inference plugin, BitNet precedent).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-17"
TODAY_FMT = "2026年12月17日"
PREV_TOTAL = 12732   # 12-16, the immediately preceding issue (denominator for trend %)
PREV_DATE = "12-16"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 18177, 2614,
     "面向红队的自主 AI 渗透测试智能体，以 LangGraph 编排多个专职智能体模拟完整攻击链（侦察、利用、提权、横向移动与 C2），在 Kali 沙箱中运行并明确要求须获系统所有者书面授权；今日涨幅第一，累计 Star 18,177。"),
    ("heygen-com/hyperframes", "https://github.com/heygen-com/hyperframes", "TypeScript", 108846, 2118,
     "HeyGen 开源的 AI 视频编辑器，可剪辑自有素材，也能借助 Claude Code、Codex 或免费 Studio 应用创作与二创视频，通过编写 HTML 渲染 MP4；今日涨幅第二，累计 Star 108,846，是今日两座 10 万+ 之一。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 349855, 1313,
     "面向工程师的 AI 编码智能体技能集，以可复用的技能定义沉淀软件工程方法论，直接来自作者日常使用的 .agents 目录；今日涨幅第三，累计 Star 349,855，是今日累计星数最高的仓库。"),
    ("horizon-rust/horizon", "https://github.com/horizon-rust/horizon", "Rust", 14916, 1040,
     "用 Rust 重写的 Minecraft 26.3 版本实现；今日涨幅第四，累计 Star 14,916，为今日非 AI 项目中涨幅最高者。"),
    ("danieldaeschle/rusty-teams", "https://github.com/danieldaeschle/rusty-teams", "Rust", 2694, 825,
     "用 Rust 与 GPUI 编写的原生 Microsoft Teams 客户端，登录工作账号即可在 Windows、Linux 与 macOS 使用，提供离线全文搜索、原生通话与本地缓存，本地 MCP 智能体默认关闭仅作附属能力；今日涨幅第五，累计 Star 仅 2,694，延续低星高增特征。"),
    ("shanraisshan/claude-code-best-practice", "https://github.com/shanraisshan/claude-code-best-practice", "HTML", 71533, 753,
     "从氛围编码走向智能体工程实践的 Claude Code 最佳实践笔记，沉淀大量可复用的技能、命令与编排工作流，强调「练习成就熟练」；今日涨幅第六，累计 Star 71,533。"),
    ("openai/plugins", "https://github.com/openai/plugins", "JavaScript", 10323, 620,
     "OpenAI 官方插件仓库，展示如何将外部工具与数据接入 ChatGPT；今日涨幅第七且为 GitHub 原始榜单首位，累计 Star 10,323。"),
    ("Zaneris/passenger", "https://github.com/Zaneris/passenger", "C#", 1943, 523,
     "基于 Avalonia 构建的开源 C#/.NET 集成开发环境，内置 Roslyn 编辑器、热重载调试器、CPU 与内存分析器、XAML 工具，并提供 MCP 服务器供编码智能体调用；今日涨幅第八，累计 Star 仅 1,943，是今日典型的低星高增新面孔。"),
    ("jamwithai/production-agentic-rag-course", "https://github.com/jamwithai/production-agentic-rag-course", "Python", 10994, 173,
     "面向学习者的生产级智能体 RAG 系统实战课程，以 FastAPI、OpenSearch 与 Docker Compose 从零搭建可自动抓取论文、理解内容的研究助手；今日涨幅第九，累计 Star 10,994。"),
    ("aquasecurity/trivy", "https://github.com/aquasecurity/trivy", "Go", 40557, 48,
     "Aqua Security 开源的综合性安全扫描工具，可在容器、Kubernetes、代码仓库与云环境中发现漏洞、错误配置与密钥泄露，并生成 SBOM 软件物料清单；今日涨幅第十，累计 Star 40,557。"),
    ("gofiber/fiber", "https://github.com/gofiber/fiber", "Go", 40746, 33,
     "受 Express 启发的 Go 语言 Web 框架，以高性能与低内存开销著称；今日涨幅第十一，累计 Star 40,746。"),
    ("vllm-project/vllm-ascend", "https://github.com/vllm-project/vllm-ascend", "Python", 3400, 6,
     "社区维护的 vLLM 华为昇腾硬件插件，让 vLLM 推理引擎可运行在昇腾 NPU 上；今日涨幅末位，仅 +6 Stars，累计 Star 3,400。"),
]

AI_NAMES = {
    "BitterSecurity/Decepticon",
    "heygen-com/hyperframes",
    "mattpocock/skills",
    "shanraisshan/claude-code-best-practice",
    "openai/plugins",
    "jamwithai/production-agentic-rag-course",
    "vllm-project/vllm-ascend",
}

NON_AI_REASON = {
    "horizon-rust/horizon": "Minecraft Rust 重写（游戏实现）",
    "danieldaeschle/rusty-teams": "原生 Teams 客户端（MCP 智能体为可选附属功能）",
    "Zaneris/passenger": "原生 C#/.NET IDE（MCP 服务器为附属功能）",
    "aquasecurity/trivy": "容器与云环境安全扫描工具",
    "gofiber/fiber": "Go Web 框架",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    original_first = "openai/plugins（今日 +620，重排第七）"

    ins = []

    ins.append(
        f'<li><b>涨星冠军 Decepticon ≠ 原始榜单首位</b>：'
        f'<b>Decepticon</b> 单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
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
        f'Decepticon（+{top[4]:,}）、hyperframes（+{second[4]:,}）与 skills（+{third[4]:,}）'
        f'合计 +{trio:,}；{len(repos)} 个仓库中 <b>{n_over_1k} 席单日破千</b>，'
        f'长尾由 {repos[-1][0].split("/")[-1]} 仅 +{repos[-1][4]} 收尾，头尾差距约 {ratio} 倍。</li>'
    )

    change = round((total - PREV_TOTAL) / PREV_TOTAL * 100)
    ins.append(
        f'<li><b>热度回落约 {abs(change)}%，仓库数回升至 {len(repos)} 席</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 {PREV_DATE}（+{PREV_TOTAL:,} / 11 个仓库）有所降温。'
        f'近期走势 12-11 +9,548 → 12-14 +6,605 → 12-15 +10,033 → {PREV_DATE} +12,732 → 今日 +{total:,}。'
        f'{len(repos)} 条为完整 HTML（以 &lt;/html&gt; 结尾、{len(repos)} 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>榜单换血：新面孔 6、延续 6、掉榜 5</b>：相对 {PREV_DATE}，'
        f'新入榜的是 claude-code-best-practice、passenger、production-agentic-rag-course、trivy、fiber、vllm-ascend；'
        f'延续项目为 Decepticon、hyperframes、skills、horizon、rusty-teams、openai/plugins；'
        f'Hentai-Park、context-mode、hermes-agent、superpowers、Kronos 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 {len(non_ai)} 个为 {non_ai_txt}。'
        f'Decepticon 经 README 核验为需书面授权的自主红队渗透测试智能体（非规避访问类）并计入 AI；'
        f'vllm-ascend 为 LLM 专用推理框架的昇腾硬件插件，按 BitNet / llama.cpp 先例计入 AI；'
        f'passenger 与 rusty-teams 的 MCP 能力均为可选附属功能，按 dbx 先例不计 AI。</li>'
    )

    ins.append(
        '<li><b>主题观察：红队智能体登顶 + AI 编码实践 + 经典基础设施回归三线并行</b>——'
        '<b>Decepticon / claude-code-best-practice / skills</b> 分别从自主渗透测试、智能体工程实践与技能集切入编码与安全工作流；'
        '<b>hyperframes / openai/plugins / vllm-ascend / production-agentic-rag-course</b> 覆盖 AI 视频、官方插件、昇腾推理插件与 RAG 教学；'
        '<b>trivy / fiber / passenger / horizon</b> 则是安全扫描、Web 框架、原生 IDE 与游戏移植等经典开源项目回归。'
        '值得注意：今日涨幅前四中有两席为非 AI 项目（horizon、rusty-teams），且榜首与原始榜单首位不一致。</li>'
    )

    m300k = [r for r in repos if r[3] >= 100000]
    m300k_txt = "、".join(f"{r[0].split('/')[-1]}（{r[3]:,}）" for r in m300k)
    near = [r for r in repos if 35000 <= r[3] < 100000]
    near_txt = "、".join(f"{r[0].split('/')[-1]}（{r[3]:,}）" for r in near)
    ins.append(
        f'<li><b>里程碑观察</b>：今日有 <b>{len(m300k)} 座 10 万+ 星仓库</b>：{m300k_txt}；'
        f'{near_txt} 紧随其后。'
        f'低星高增集中在 passenger（1,943 星单日 +{repos[7][4]:,}）与 rusty-teams（2,694 星 +{repos[4][4]:,}）。'
        f'无 100 万+ 星项目。</li>'
    )

    ins.append(
        f'<li><b>数据可信度说明</b>：原始页面 559,120 字节、完整闭合、{len(repos)} 个 Box-row，'
        f'本地文件 mtime 12:38 CST（抓取于本轮运行开始后，经 140.82.114.3 回退路由获取）；'
        f'WebFetch 独立视图给出相同的 {len(repos)} 个仓库、相同展示顺序与相同涨幅序列，逐项求和同为 +{total:,}，'
        f'两侧一致，仅累计星数存在数星缓存滞后，故累计 Star 以原始 HTML 为准。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 17)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: Python / TypeScript / Shell / Rust / HTML /
    # JavaScript / C# / Go are all covered by v26's LANG_COLORS.

    assert len(REPOS) == 12
    assert sum(r[4] for r in REPOS) == 10066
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

    print("\nSummary: 12 repos, +10,066 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
