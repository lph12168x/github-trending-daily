"""Generate GitHub Trending report for 2026-12-09 (v124).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 659,476 chars / 659,498 bytes, complete document
ending in </html>, exactly 21 Box-row articles; raw file mtime
2026-12-09 13:18 CST while the run started 13:17:57 CST -> freshness
confirmed. WebFetch cross-check: SAME 21 repos, SAME display order, SAME
stars-today values (398/23/1709/129/19/13/219/1187/18/45/1409/714/465/
14/24/27/618/43/29/575/247); WebFetch's own prose count/sum was wrong
("20 then 21", 10,671/11,691), but every per-repo value matches the raw
page. The raw HTML is authoritative: 21 repos, +7,925 today.

CONTENT JUDGMENT
----------------
Relative to 12-08 (16 repos): 8 carry-overs, 13 new faces, 8 drop-offs.
No circumvention/VPN tool, no political sensitivity. AI / Agent whitelist
verified per README: 11/21 (new entries ruflo, ai-engineering-from-scratch,
openworker checked this run). Non-AI 10: helm, prettier, flux2, elasticsearch,
node, rancher, harbor, meshoptimizer, prometheus, loki.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-09"
TODAY_FMT = "2026年12月9日"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("RinDig/icm-architect", "https://github.com/RinDig/icm-architect", "Python", 10175, 1709,
     "把流程、想法或问题设计成 ICM 工作区的 Agent 技能：用编号目录表达步骤顺序、层级表达上下文边界、Markdown 文件承载状态，可被 Claude Code、Codex、Cursor 等智能体读取；今日涨幅第一，占今日总增量约 22%，累计 Star 10,175，在原始榜单列第 3。"),
    ("magnitudedev/magnitude", "https://github.com/magnitudedev/magnitude", "Rust", 13467, 1409,
     "开源本地推理引擎，把模型切分到 GPU、内存与 SSD 上运行，让普通 Mac 与 PC 也能承载大模型，支持 Apple Silicon、NVIDIA、AMD、Intel 乃至纯 CPU；今日涨幅第二，累计 Star 13,467。"),
    ("thesysdev/openui", "https://github.com/thesysdev/openui", "TypeScript", 21707, 1187,
     "生成式 UI 的开放标准，让模型直接输出可渲染的界面组件；今日涨幅第三，累计 Star 21,707，站稳 2 万档。"),
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 9311, 714,
     "面向红队安全评估的自主渗透测试智能体，把攻击链发现与验证交给 Agent 执行；今日涨幅第四，累计 Star 9,311。"),
    ("jesdga95/basalt", "https://github.com/jesdga95/basalt", "C++", 4694, 618,
     "面向 NVIDIA Blackwell 显卡的本地大模型推理引擎，兼容 OpenAI 与 Anthropic API；今日涨幅第五，累计 Star 4,694，属典型低星高增项目。"),
    ("jackwener/OpenCLI", "https://github.com/jackwener/OpenCLI", "JavaScript", 32872, 575,
     "把任意网站转换为 CLI，并让 AI 智能体复用已登录的 Chrome 会话执行确定性操作，内置 170+ 站点适配器与通用浏览器原语；今日涨幅第六，累计 Star 32,872。"),
    ("unslothai/unsloth", "https://github.com/unslothai/unsloth", "Python", 82599, 465,
     "本地运行与训练大模型及扩散模型的 UI，支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、MiniMax-H3、Gemma 4、FLUX 等模型；今日涨幅第七，累计 Star 82,599。"),
    ("ChromeDevTools/chrome-devtools-mcp", "https://github.com/ChromeDevTools/chrome-devtools-mcp", "TypeScript", 62362, 398,
     "把 Chrome DevTools 暴露为 MCP Server 与 CLI，让编码智能体调试真实浏览器的性能、网络与控制台；今日涨幅第八，同时是 GitHub 原始榜单首位，累计 Star 62,362。"),
    ("andrewyng/openworker", "https://github.com/andrewyng/openworker", "Python", 22277, 247,
     "本地优先的 AI 同事桌面应用，可调研、写作、审代码并跨工具执行任务，同时提供 Harness SDK 供开发者构建智能体应用，带权限审批、审计轨迹与沙箱隔离；今日涨幅第九，累计 Star 22,277。"),
    ("rohitg00/ai-engineering-from-scratch", "https://github.com/rohitg00/ai-engineering-from-scratch", "Python", 82524, 219,
     "从零学习 AI 工程的开源教程库，覆盖课程、手册、速查表、认证、练习项目与多语言翻译，内容从基础模型延伸到 Agent、推理服务与生产运行时；今日涨幅第十，累计 Star 82,524。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 83491, 129,
     "面向 AI 智能体的编排与运行框架：部署多智能体集群、协调自主工作流，内置自适应记忆、自学习、联邦与向量 RAG 集成，并原生对接 Claude Code、Codex、Hermes；今日涨幅第十一，累计 Star 83,491。"),
    ("nodejs/node", "https://github.com/nodejs/node", "JavaScript", 123765, 45,
     "Node.js JavaScript 运行时，基于 V8 引擎把 JavaScript 带到服务端与命令行；今日涨幅第十二，累计 Star 123,765，是今日唯一 10 万+ 星仓库。"),
    ("prometheus/prometheus", "https://github.com/prometheus/prometheus", "Go", 68441, 43,
     "Prometheus 监控系统与时序数据库，以拉取式采集和 PromQL 查询著称，是云原生可观测性的事实标准之一；今日涨幅第十三，累计 Star 68,441。"),
    ("grafana/loki", "https://github.com/grafana/loki", "Go", 29566, 29,
     "受 Prometheus 启发的日志聚合系统，按标签存储与检索日志，常与 Grafana 搭配构成可观测性栈；今日涨幅第十四，累计 Star 29,566。"),
    ("zeux/meshoptimizer", "https://github.com/zeux/meshoptimizer", "C++", 9354, 27,
     "网格优化库，通过顶点缓存重排、简化与压缩让 3D 模型更小、渲染更快，广泛用于图形与游戏管线；今日涨幅第十五，累计 Star 9,354。"),
    ("goharbor/harbor", "https://github.com/goharbor/harbor", "Go", 30086, 24,
     "CNCF 毕业的开源容器镜像仓库，统一管理 OCI 制品，提供策略、权限控制、漏洞扫描与签名；今日涨幅第十六，累计 Star 30,086。"),
    ("helm/helm", "https://github.com/helm/helm", "Go", 30769, 23,
     "Kubernetes 包管理器，用 Chart 封装、版本化并部署集群应用；今日涨幅第十七，累计 Star 30,769。"),
    ("prettier/prettier", "https://github.com/prettier/prettier", "JavaScript", 52741, 19,
     "固执己见的代码格式化工具，统一团队在 JavaScript、TypeScript、CSS、Markdown 等语言上的代码风格；今日涨幅第十八，累计 Star 52,741。"),
    ("elastic/elasticsearch", "https://github.com/elastic/elasticsearch", "Java", 79134, 18,
     "免费开源的分布式 RESTful 搜索引擎，提供近实时检索、聚合与水平扩展能力；今日涨幅第十九，累计 Star 79,134。"),
    ("rancher/rancher", "https://github.com/rancher/rancher", "Go", 26250, 14,
     "完整的容器管理平台，集中管理多集群与工作负载，并提供统一的部署与运维入口；今日涨幅第二十，累计 Star 26,250。"),
    ("fluxcd/flux2", "https://github.com/fluxcd/flux2", "Go", 8739, 13,
     "基于 GitOps Toolkit 的 Kubernetes 持续交付方案，以 Git 仓库为期望状态自动同步集群；今日涨幅末位，累计 Star 8,739。"),
]

AI_NAMES = {
    "RinDig/icm-architect",
    "magnitudedev/magnitude",
    "thesysdev/openui",
    "BitterSecurity/Decepticon",
    "jesdga95/basalt",
    "jackwener/OpenCLI",
    "unslothai/unsloth",
    "ChromeDevTools/chrome-devtools-mcp",
    "andrewyng/openworker",
    "rohitg00/ai-engineering-from-scratch",
    "ruvnet/ruflo",
}

NON_AI_REASON = {
    "nodejs/node": "JavaScript 运行时",
    "prometheus/prometheus": "监控与时序数据库",
    "grafana/loki": "日志聚合系统",
    "zeux/meshoptimizer": "3D 网格优化库",
    "goharbor/harbor": "容器镜像仓库",
    "helm/helm": "Kubernetes 包管理器",
    "prettier/prettier": "代码格式化工具",
    "elastic/elasticsearch": "分布式搜索引擎",
    "rancher/rancher": "容器管理平台",
    "fluxcd/flux2": "GitOps 持续交付工具",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = next(r for r in repos if r[0] == "ChromeDevTools/chrome-devtools-mcp")
    ins = []

    ins.append(
        f'<li><b>{top[0].split("/")[-1]} 今日涨星最快，但 GitHub 原始榜单首位另有其人</b>：'
        f'单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
        f'累计 Star {top[3]:,}；而原始榜单第 1 位是 <b>{rank1[0]}</b>（+{rank1[4]:,}），'
        f'按今日涨幅重排后列第 8。GitHub 榜单并非按当日涨幅排序，本报告统一按新增 Star 重排。</li>'
    )

    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "—"] = lang_stats.get(r[2] or "—", 0) + 1
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])) if l != "Go")
    ins.append(
        f'<li><b>Go 以 {lang_stats.get("Go", 0)}/{len(repos)} 席居首</b>：'
        f'覆盖 helm、flux2、rancher、harbor、prometheus、loki 六个云原生基础设施项目；'
        f'其余为 {others}，共 {len(lang_stats)} 类。全部语言均在 v26 色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    ins.append(
        f'<li><b>头部三强贡献约 {round(trio / total * 100)}% 增量</b>：'
        f'icm-architect（+{top[4]:,}）、magnitude（+{second[4]:,}）与 openui（+{third[4]:,}）合计 '
        f'+{trio:,}；21 个仓库中有 3 席单日破千，长尾由 flux2 +{repos[-1][4]:,} 收尾。</li>'
    )

    decline = round((total - 13164) / 13164 * 100)
    ins.append(
        f'<li><b>热度回落约 {abs(decline)}%，仓库数由 16 增至 21</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 12-08（+13,164 / 16 个仓库）明显降温。'
        f'近期走势 12-05 +2,211 → 12-06 +6,931 → 12-07 +8,275 → 12-08 +13,164 → 今日 +7,925。'
        f'21 条为完整 HTML（以 &lt;/html&gt; 结尾、21 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>榜单大幅换血：新面孔 13、延续 8、掉榜 8</b>：相对 12-08，'
        f'新入榜的是 helm、ruflo、prettier、flux2、ai-engineering-from-scratch、elasticsearch、node、rancher、'
        f'harbor、meshoptimizer、prometheus、loki、openworker；'
        f'延续项目为 chrome-devtools-mcp、icm-architect、openui、magnitude、Decepticon、unsloth、basalt、OpenCLI；'
        f'Strata、awesome-remote-job、archify、infisical、bitcoin、omlx、flectar/mail 与 awesome-go 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 {len(non_ai)} 个为 {non_ai_txt}。'
        f'新入榜的 ruflo、ai-engineering-from-scratch、openworker 均已逐项核对 README 后纳入 AI 白名单；'
        f'chrome-devtools-mcp 的 MCP 服务仍按既有口径计入 Agent 工具链。</li>'
    )

    ins.append(
        '<li><b>主题观察：云原生基础设施十席集中回归</b>——'
        '<b>helm / flux2 / rancher / harbor / prometheus / loki / elasticsearch / node / prettier / meshoptimizer</b> '
        '覆盖 Kubernetes 打包与交付、镜像仓库、监控日志、搜索、运行时、格式化与 3D 图形；'
        '<b>icm-architect / magnitude / openui / Decepticon / OpenCLI / chrome-devtools-mcp / ruflo / openworker / ai-engineering-from-scratch / basalt / unsloth</b> '
        '则串起技能架构、本地推理、生成式 UI、红队评估、浏览器自动化与智能体框架。</li>'
    )

    ins.append(
        '<li><b>里程碑观察</b>：今日仅 <b>node 123,765</b> 一座 10 万+ 星仓库；'
        'ruflo 83,491、unsloth 82,599、ai-engineering-from-scratch 82,524 三座 8 万+ 并列第二梯队，'
        'chrome-devtools-mcp 62,362、prettier 52,741 紧随其后。'
        'icm-architect 单日 +1,709 为今日唯一破 1,700 的项目；basalt 仅 4,694 星却单日 +618，'
        'flux2 8,739 星 +13，低星低增与低星高增并存。无 100 万+。</li>'
    )

    ins.append(
        '<li><b>数据可信度说明</b>：原始页面 659,476 字符 / 659,498 字节、完整闭合、21 个 Box-row，'
        '本地文件 mtime 13:18 CST（抓取于 13:17:57 后启动）；WebFetch 独立视图给出相同的 21 个仓库、'
        '相同展示顺序与相同涨幅序列，但其文字汇总先称 20 席、后把合计写成 11,691，逐项求和实为 +7,925，'
        '与原始 HTML 一致，故最终数据以原始 HTML 为准。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 9)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: Python / TypeScript / JavaScript / Rust / Go / C++ / Java
    # are all covered by v26's LANG_COLORS.

    assert len(REPOS) == 21
    assert sum(r[4] for r in REPOS) == 7925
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

    print("\nSummary: 21 repos, +7,925 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
