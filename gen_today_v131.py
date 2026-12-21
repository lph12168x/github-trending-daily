"""Generate GitHub Trending report for 2026-12-18 (v131).
Raw HTML: 550,795 bytes, complete </html>, 11 Box-row articles, mtime 12:31 CST.
WebFetch independently confirmed the same 11 repos/order/today stars; +8,143.
All repos included. AI whitelist 6/11; gemini-skills is an official AI SDK skill
set, openpilot is a robotics/ADAS system (not an AI product), superpowers is an
agent skills framework. Reuses gen_today_v26's light/dark HTML and MD engine.
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-18"
TODAY_FMT = "2026年12月18日"
PREV_TOTAL = 10066
PREV_DATE = "12-17"

# name, url, language, total stars, today stars, Chinese description
REPOS = [
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 351069, 1347,
     "面向工程师的 AI 编码智能体技能集，以可复用技能定义沉淀软件工程方法论，直接来自作者日常使用的 .agents 目录；今日涨幅第二，累计 Star 351,069，为今日最高。"),
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 19345, 1419,
     "面向红队的自主 AI 渗透测试智能体，以 LangGraph 编排专职智能体模拟侦察、利用、提权与横向移动，在 Kali 沙箱运行并明确要求取得系统所有者书面授权；今日涨幅第一，累计 Star 19,345。"),
    ("openai/plugins", "https://github.com/openai/plugins", "JavaScript", 11430, 1248,
     "OpenAI 官方插件仓库，展示如何将外部工具与数据接入 ChatGPT；今日新增 1,248 Stars，位列 GitHub 原始榜单首位，重排第四，累计 Star 11,430。"),
    ("shanraisshan/claude-code-best-practice", "https://github.com/shanraisshan/claude-code-best-practice", "HTML", 72713, 1265,
     "从氛围编码走向智能体工程实践的 Claude Code 最佳实践笔记，沉淀可复用技能、命令与编排工作流，强调练习成就熟练；今日涨幅第三，累计 Star 72,713。"),
    ("danieldaeschle/rusty-teams", "https://github.com/danieldaeschle/rusty-teams", "Rust", 3101, 670,
     "用 Rust 与 GPUI 编写的原生 Microsoft Teams 客户端，支持 Windows、Linux 与 macOS，提供离线全文搜索、原生通话和本地缓存，MCP 智能体仅为附属能力；今日涨幅第六，累计 Star 3,101。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 339897, 571,
     "智能体技能框架与软件开发方法论，提供覆盖设计、测试、调试和协作的工作流技能；今日回归榜单，累计 Star 339,897，为今日第二座 30 万+ 星仓库。"),
    ("Zaneris/passenger", "https://github.com/Zaneris/passenger", "C#", 2193, 386,
     "基于 Avalonia 的开源 C#/.NET 集成开发环境，内置 Roslyn 编辑器、热重载调试器、CPU 与内存分析器及 XAML 工具，并提供 MCP 服务器；今日涨幅第七，累计 Star 2,193。"),
    ("gofiber/fiber", "https://github.com/gofiber/fiber", "Go", 41014, 385,
     "受 Express 启发的 Go 语言 Web 框架，以高性能和低内存开销著称；今日新增 385 Stars，累计 Star 41,014。"),
    ("aquasecurity/trivy", "https://github.com/aquasecurity/trivy", "Go", 40872, 369,
     "Aqua Security 开源的综合性安全扫描工具，可发现容器、Kubernetes、代码仓库与云环境中的漏洞、错误配置和密钥泄露，并生成 SBOM；今日新增 369 Stars，累计 Star 40,872。"),
    ("google-gemini/gemini-skills", "https://github.com/google-gemini/gemini-skills", "Python", 6103, 265,
     "Google Gemini 官方技能集，面向 Gemini API、SDK 以及模型和智能体交互提供可复用能力；今日新入榜，累计 Star 6,103。"),
    ("commaai/openpilot", "https://github.com/commaai/openpilot", "Python", 65445, 218,
     "面向机器人技术的开源操作系统，为 300 多款受支持车辆提供驾驶辅助系统升级；今日新入榜，累计 Star 65,445。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {
    "mattpocock/skills", "openai/plugins", "BitterSecurity/Decepticon",
    "shanraisshan/claude-code-best-practice", "obra/superpowers",
    "google-gemini/gemini-skills",
}
NON_AI_REASON = {
    "danieldaeschle/rusty-teams": "原生 Teams 客户端，MCP 为附属功能",
    "Zaneris/passenger": "原生 C#/.NET IDE，MCP 为附属功能",
    "gofiber/fiber": "Go Web 框架",
    "aquasecurity/trivy": "容器与云环境安全扫描工具",
    "commaai/openpilot": "机器人与驾驶辅助系统",
}

def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[:3]
    change = round((total - PREV_TOTAL) / PREV_TOTAL * 100)
    trio = top[4] + second[4] + third[4]
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    langs = "、".join(f"{k}（{v}）" for k, v in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])))
    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON[r[0]]}）" for r in repos if r[0] not in AI_NAMES)
    return [
        f'<li><b>涨星冠军 Decepticon，原始榜单首位为 OpenAI Plugins</b>：Decepticon（+{top[4]:,}）、mattpocock/skills（+{second[4]:,}）与 claude-code-best-practice（+{third[4]:,}）分列今日新增前三位；OpenAI Plugins（+1,248）同时是 GitHub 原始榜单首位，按新增重排后列第四。本报告按今日新增 Star 降序重排。</li>',
        f'<li><b>热度回落约 {abs(change)}%，榜单收窄至 {len(repos)} 席</b>：今日合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 12 仓库）回落。近期走势：12-14 +6,605 → 12-15 +10,033 → 12-16 +12,732 → 12-17 +10,066 → 今日 +{total:,}。完整 HTML 与独立 WebFetch 视图确认均为 {len(repos)} 个仓库，非抓取截断。</li>',
        f'<li><b>头部三强贡献 {round(trio / total * 100)}% 增量</b>：Decepticon、skills、claude-code-best-practice 合计 +{trio:,} Stars；今日仅这 3 席单日破千，长尾 openpilot 为 +218，头尾差距约 {round(top[4] / repos[-1][4], 1)} 倍。</li>',
        f'<li><b>语言分布：{langs}</b>：Shell 以 2 席居首，Go 同样占 2 席；Python、Rust、C#、HTML、JavaScript 各 1 席，全部语言均已配置卡片色，无灰色回退。</li>',
        '<li><b>榜单换血：新面孔 3、延续 8、掉榜 3</b>：google-gemini/gemini-skills、commaai/openpilot、obra/superpowers 新入榜；skills、plugins、Decepticon、claude-code-best-practice、rusty-teams、passenger、fiber、trivy 继续在榜；horizon、production-agentic-rag-course、vllm-ascend 今日退出。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI 的 5 个为 {non_ai}。Gemini Skills 为官方模型 API 技能集，superpowers 为智能体技能框架；openpilot 是机器人/驾驶辅助系统，沿用平台型项目口径不计入。</li>',
        f'<li><b>主题观察：官方插件与智能体技能治理双线领跑</b>：OpenAI Plugins 与 Gemini Skills 代表官方生态能力入口，mattpocock/skills、superpowers 与 Claude Code 最佳实践聚焦可复用工程方法；Decepticon 延续自主红队方向。经典工具 trivy、fiber、rusty-teams、passenger 全部延续，显示基础设施项目持续保持热度。</li>',
        f'<li><b>里程碑与低星项目</b>：skills 351,069 与 superpowers 339,897 为今日两座 30 万+ 星仓库；plugins 11,430、gemini-skills 6,103、passenger 2,193、rusty-teams 3,101 为中小体量项目。无 100 万+ 星项目。</li>',
        f'<li><b>数据可信度</b>：原始页面 550,795 字节、以 &lt;/html&gt; 完整闭合、含 {len(repos)} 个 Box-row，文件 mtime 12:31 CST 且在本轮抓取后写入；WebFetch 独立视图给出相同仓库、顺序和涨幅序列，逐项求和同为 +{total:,}。累计 Star 以原始 HTML 为准。</li>',
    ]

if __name__ == "__main__":
    base.TODAY = date(2026, 12, 18)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 11
    assert sum(r[4] for r in REPOS) == 8143
    assert all(REPOS[i][4] >= REPOS[i+1][4] for i in range(len(REPOS)-1))
    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(base.gen_html(REPOS))
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(base.gen_md(REPOS))
    import glob
    days = []
    for fname in glob.glob("github-trending-*.html"):
        ds = fname.replace("github-trending-", "").replace(".html", "")
        if ds == "index" or "-" not in ds:
            continue
        repos = base.parse_generic_for_index(open(fname, encoding="utf-8").read())
        if repos:
            days.append((ds, repos))
    days.sort(key=lambda x: x[0], reverse=True)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(base.render_index(days))
    nav_utils.inject_nav()
    print(f"Generated {html_path}, {md_path}, index.html ({len(days)} issues), nav injected")
    print("Summary: 11 repos, +8,143 stars today")
