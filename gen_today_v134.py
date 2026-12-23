"""Generate GitHub Trending report for 2026-12-23 (v134).

Two raw snapshots were byte-identical: 646,014 UTF-8 chars / 646,023 bytes,
complete </html>, 20 Box-row articles, +15,238 stars today. The independent
WebFetch since=daily view matched all 20 repos/order/today stars. A default-view
WebFetch briefly showed one additional repo (reverse-api-engineer) that was
absent from both raw snapshots and is not included.

All 20 repos are included. AI whitelist is explicit: 17/20. Non-AI: 3FS,
Bootstrap, Vite. Financial tooling is included as technology only, not advice.
Deep-Live-Cam is included with an consent/ethics note.
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-23"
TODAY_FMT = "2026年12月23日"
PREV_TOTAL = 11915
PREV_DATE = "12-22"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("NVIDIA/NOCA", "https://github.com/NVIDIA/NOCA", "Python", 9220, 2518,
     "NVIDIA 实验性计算机使用智能体工具包，可跨多台隔离桌面、浏览器与终端环境并行执行任务，提供沙箱控制、工具审批、模型配置与操作记录分析；今日涨幅第一。"),
    ("google/GNM", "https://github.com/google/GNM", "Python", 8379, 2312,
     "Google 开源的参数化人体模型与感知栈生态，以高保真 3D 头部统计模型 GNM Head 为起点，服务计算机视觉、图形学与生成式 AI；今日涨幅第二。"),
    ("Leonxlnx/cinetic", "https://github.com/Leonxlnx/cinetic", "TypeScript", 10642, 1949,
     "面向编码智能体的电影感开场片与动态设计工具，用代码驱动分镜、动画、配乐与导出，由智能体执导并交付可继续修改的源码；今日涨幅第三。"),
    ("openhackai/OpenHack", "https://github.com/openhackai/OpenHack", "TypeScript", 5129, 1089,
     "开源渗透测试 harness，可进行源码安全审查，并在 Docker 沙箱中对已授权 Web 应用执行渗透测试，由独立智能体复现发现并生成概念验证；今日单日新增破千。"),
    ("NVIDIA/garak", "https://github.com/NVIDIA/garak", "Python", 12601, 1025,
     "NVIDIA 开源的大语言模型漏洞扫描器，对模型与聊天机器人执行自动化安全探测，系统化评估提示注入、越狱、数据泄露等风险；今日单日新增破千。"),
    ("MengTo/Skills", "https://github.com/MengTo/Skills", "HTML", 13248, 920,
     "面向设计师与开发者的智能体技能集，服务 Codex、Claude、Cursor 等 AI 编码工具，结合 DesignCode 的课程实践帮助用智能体构建应用与游戏。"),
    ("HKUDS/Vibe-Trading", "https://github.com/HKUDS/Vibe-Trading", "Python", 42558, 838,
     "面向个人交易者的智能体系统，以多源信息、量化分析与自动化工作流辅助市场研究和交易决策；仅作技术项目收录，不构成投资建议。"),
    ("sickn33/agentic-awesome-skills", "https://github.com/sickn33/agentic-awesome-skills", "Python", 54283, 828,
     "收录 3,913+ 个可复用 AI 智能体技能的资源库，覆盖 Claude Code、Codex、Cursor 与 Gemini CLI；AAS Core 提供本地目录发现、智能体自主选择和计划预览，支持 CLI、MCP 与插件。"),
    ("fastrepl/anarlog", "https://github.com/fastrepl/anarlog", "Rust", 13346, 802,
     "开源、本地优先的 AI 会议记事本，无机器人、本地 SQLite、自带密钥（BYOK），以 Rust + GPUI 实现，提供 Granola 的本地替代方案。"),
    ("deepseek-ai/3FS", "https://github.com/deepseek-ai/3FS", "C++", 12226, 568,
     "DeepSeek 开源的高性能分布式文件系统，面向 AI 训练与推理工作负载设计，注重大规模吞吐、低延迟与高效存储访问；本体为存储基础设施，不计入 AI 产品。"),
    ("google-research/harness2", "https://github.com/google-research/harness2", "Python", 32566, 510,
     "Google Research 开源的递归智能体编排框架 Harness²，在模型权重固定的前提下连接任务级与 harness 级递归，让智能体应对设计时未见过的新任务，支持 OpenCode 与 Codex 执行器。"),
    ("nextlevelbuilder/ui-ux-pro-max-skill", "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill", "Python", 167540, 432,
     "面向专业 UI/UX 设计的 AI 技能，为跨平台应用提供设计规范、组件选型与界面生成能力，把设计智能接入编码智能体工作流。"),
    ("hacksider/Deep-Live-Cam", "https://github.com/hacksider/Deep-Live-Cam", "Python", 100819, 417,
     "仅凭单张图片即可实时换脸并生成深度伪造视频的开源工具；技术研究应取得被替换者明确授权，并做好合成内容标识与防滥用控制。"),
    ("1jehuang/jcode", "https://github.com/1jehuang/jcode", "Rust", 23785, 338,
     "用 Rust 编写的高性能编码智能体 harness，面向重型多智能体开发工作流优化。"),
    ("earendil-works/pi", "https://github.com/earendil-works/pi", "TypeScript", 128625, 321,
     "AI 智能体工具包，统一 LLM API、智能体循环、终端界面与编码智能体 CLI，提供可组合的模型接入和交互运行时。"),
    ("Jakubantalik/transitions.dev", "https://github.com/Jakubantalik/transitions.dev", "HTML", 7552, 127,
     "可复用 CSS 交互动效库与智能体技能，提供 43+ 种卡片、弹窗、文本与页面过渡片段，可通过 CLI 直接注入 Cursor、Claude Code、Codex 等项目。"),
    ("google/skills", "https://github.com/google/skills", "Python", 26795, 117,
     "面向 Google 产品与技术的官方 Agent Skills 集合，把产品能力整理为可被智能体发现、加载和执行的技能包。"),
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 60074, 63,
     "阿里巴巴开源的混合架构代码审查工具，将确定性流水线与 LLM 智能体结合，提供精确行级评论、多语言规则集，并兼容 OpenAI 与 Anthropic 接口。"),
    ("vitejs/vite", "https://github.com/vitejs/vite", "TypeScript", 84841, 42,
     "下一代前端构建工具，以原生 ESM、按需编译和快速热更新著称，为现代 Web 项目提供开发与构建基础设施；本体非 AI 产品。"),
    ("twbs/bootstrap", "https://github.com/twbs/bootstrap", "JavaScript", 175452, 22,
     "广泛使用的前端框架，提供响应式网格、组件与实用工具类，用于快速构建移动优先 Web 页面；经典基础设施项目，本体非 AI。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {r[0] for r in REPOS} - {"deepseek-ai/3FS", "vitejs/vite", "twbs/bootstrap"}
NON_AI_REASON = {
    "deepseek-ai/3FS": "分布式文件系统（服务 AI 负载，但本体为存储基础设施）",
    "vitejs/vite": "前端开发与构建工具",
    "twbs/bootstrap": "响应式 Web 前端框架",
}


def build_insights(repos):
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
        f'<li><b>NVIDIA NOCA 涨星登顶，同时位居原始榜单首位</b>：NOCA（+{top[4]:,}）、GNM（+{second[4]:,}）与 Cinetic（+{third[4]:,}）分列今日新增前三位。NOCA 是今日唯一单日新增超过 2,500 的项目，本报告按今日新增 Star 降序重排。</li>',
        f'<li><b>热度较上一期回升约 {change}%，榜单扩至 {len(repos)} 席</b>：今日合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 16 仓库）回升约 {change}%，为 12-16 以来最高。近期走势：12-16 +12,732 → 12-17 +10,066 → 12-18 +8,143 → 12-21 +6,955 → 12-22 +11,915 → 今日 +{total:,}。</li>',
        f'<li><b>头部三强贡献 {round(trio / total * 100)}% 增量</b>：NOCA、GNM、Cinetic 合计 +{trio:,} Stars；今日 5 席单日破千（2,518 / 2,312 / 1,949 / 1,089 / 1,025）。尾仓 Bootstrap 为 +{repos[-1][4]:,}，头尾差距约 {round(top[4] / repos[-1][4], 1)} 倍，热度由头部项目与经典基础设施共同贡献。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 9 席明显居首，TypeScript 4 席，HTML 与 Rust 各 2 席，C++、Go、JavaScript 各 1 席，全部语言均已配置卡片色，无灰色回退。</li>',
        f'<li><b>榜单换血：新面孔 10、延续 10、掉榜 6</b>：相对 12-22，NOCA、google/skills、Harness²、open-code-review、Bootstrap、ui-ux-pro-max-skill、pi、transitions.dev、Vite、Deep-Live-Cam 为新面孔；GNM、3FS、agentic-awesome-skills、Vibe-Trading、garak、OpenHack、MengTo/Skills、jcode、anarlog、Cinetic 延续在榜；VoiceStudio、ECC、knolo-core、daily_stock_analysis、techo5、scenario-labs/skills 退出。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI 的 3 个为 {non_ai}。Vibe-Trading 仅作技术实现收录，不构成投资建议；Deep-Live-Cam 仅作技术讨论，使用须获得被替换者明确授权并标识合成内容。</li>',
        f'<li><b>主题观察：计算机使用智能体、技能生态与安全扫描同榜</b>：NVIDIA NOCA 把桌面、浏览器和终端工作流放进隔离环境；google/skills、agentic-awesome-skills、MengTo/Skills、ui-ux-pro-max-skill 与 transitions.dev 构成技能与设计层；Harness²、jcode、pi 提供编排与运行时；OpenHack、garak、open-code-review 从应用、模型和代码三侧补上安全验证。</li>',
        f'<li><b>里程碑与低星高增</b>：Bootstrap 175,452、ui-ux-pro-max-skill 167,540、pi 128,625、Deep-Live-Cam 100,819 为今日四座 10 万+ 星仓库；NOCA 9,220 星 +2,518、GNM 8,379 星 +2,312、Cinetic 10,642 星 +1,949 属低星高增。无 100 万+ 星项目。</li>',
        f'<li><b>数据可信度</b>：两次原始抓取均为 646,023 字节、以 &lt;/html&gt; 完整闭合、含 {len(repos)} 个 Box-row，内容完全一致；WebFetch 的 since=daily 独立视图逐项匹配全部仓库、顺序和今日新增，合计同为 +{total:,}。另一个默认视图曾短暂出现 raw 快照中不存在的 reverse-api-engineer，未纳入本报告。累计 Star 以原始 HTML 为准。</li>',
    ]


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 23)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 20
    assert sum(r[4] for r in REPOS) == 15238
    assert all(REPOS[i][4] >= REPOS[i + 1][4] for i in range(len(REPOS) - 1))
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
    print("Summary: 20 repos, +15,238 stars today")
