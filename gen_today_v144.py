"""Generate GitHub Trending report for 2027-01-02 (v144).

Raw snapshot: 595,848 bytes (curl reported), complete </html>, 15 Box-row articles,
+6,766 stars today across all 15. Independent WebFetch since=daily view matched
all 15 repos/order/today stars. No exclusions.
AI whitelist is explicit: 9/15.
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2027-01-02"
TODAY_FMT = "2027年1月2日"
PREV_TOTAL = 7981
PREV_DATE = "01-01"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("physicsdolphin/nv-uefi-unlocker", "https://github.com/physicsdolphin/nv-uefi-unlocker", "Rust", 9866, 1564,
     "面向 NVIDIA GPU 的 UEFI 预驱动解锁工具，经 SEC2 清理、FWSEC/WPR2 处理与签名 Booter 解锁 SS、ReBAR、GPC/TPC 等限制，覆盖 Windows、Linux 与 Hackintosh，已在 RTX 20/30/40 与 GTX 16 系列验证；连续第三日在榜并蝉联今日涨星第一，属硬件固件调校而非网络访问规避。"),
    ("mattpocock/skills", "https://github.com/mattpocock/skills", "Shell", 365054, 1051,
     "Matt Pocock 公开的 .agents 技能目录，收录面向真实工程场景的编码智能体技能与工作流规范；连续第四日在榜，以 365,054 星居今日 10 万+ 阵营首位，原始榜单第 2。"),
    ("firecrawl/firecrawl", "https://github.com/firecrawl/firecrawl", "TypeScript", 228499, 909,
     "面向智能体的网页知识基础设施，把网站内容转化为可供智能体调用的结构化数据，并连接其 Alexandria 全量知识库；连续第三日在榜，今日新增第 3，以 228,499 星居高星阵营第二。"),
    ("soxoj/maigret", "https://github.com/soxoj/maigret", "Python", 43877, 684,
     "开源 OSINT 用户名侦查工具，可依据单一用户名从约 3 万个网站聚合公开账户画像与线索；延续在榜，今日涨幅跃居第 4（原始榜单第 8），与 sherlock 同属公开信息收集类工具。"),
    ("KeygraphHQ/shannon", "https://github.com/KeygraphHQ/shannon", "TypeScript", 56528, 444,
     "面向 Web 应用与 API 的 AI 渗透测试智能体，分析源代码、识别攻击路径并执行真实漏洞利用以在生产前验证风险；延续在榜，用于授权安全测试（沿用 Decepticon 先例），原始榜单第 7。"),
    ("DavidHDev/react-bits", "https://github.com/DavidHDev/react-bits", "JavaScript", 56836, 397,
     "面向 React 与 Next.js 的开源动效与交互组件库，提供可定制的动画、交互与可视化组件，兼顾人类开发者与 AI 智能体调用；本自动化记录首现，今日涨幅第 6（原始榜单第 15）。"),
    ("OpenBMB/MiniCPM-o", "https://github.com/OpenBMB/MiniCPM-o", "Python", 28418, 362,
     "面壁智能开源的全模态实时交互模型，主打「边看、边听、边说、边思考与行动」，覆盖视觉、语音与文本一体化的原生全双工智能体能力；延续在榜，今日新增第 7。"),
    ("hatchet-dev/hatchet", "https://github.com/hatchet-dev/hatchet", "Go", 9198, 309,
     "面向后台任务、AI 智能体与持久化工作流的编排引擎，提供任务调度、重试、可观测性与分布式执行能力；延续在榜，今日涨星 +309 位列第 8（原始榜单第 13）。"),
    ("unslothai/unsloth", "https://github.com/unslothai/unsloth", "Python", 86658, 200,
     "面向本地的大模型与扩散模型训练/推理加速框架，支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、Gemma 4、FLUX 等模型；回归榜单（上次 12-10），以 86,658 星居今日高星阵营第三。"),
    ("huggingface/speech-to-speech", "https://github.com/huggingface/speech-to-speech", "Python", 14830, 195,
     "Hugging Face 开源的语音智能体构建套件，组合开源语音识别、语言模型与语音合成模块，实现端到端实时对话；回归榜单（上次 07-31）。"),
    ("NVIDIA/SkillEvaluator", "https://github.com/NVIDIA/SkillEvaluator", "Python", 5988, 177,
     "英伟达开源的多层级 AI 智能体技能与插件评估框架，提供质量门禁、安全扫描、运行框架兼容性检查、语义重叠检测、合成评测集生成及真实智能体行为评测，并附带可复用 CI 模板；回归榜单（上次 11-19）。"),
    ("LadybirdBrowser/ladybird", "https://github.com/LadybirdBrowser/ladybird", "Rust", 73676, 161,
     "从零独立实现的浏览器项目（不基于 Chromium / Gecko / WebKit），自研引擎与渲染栈，以 Rust 等语言构建；回归榜单（上次 08-11），今日新增第 12。"),
    ("google/osv-scanner", "https://github.com/google/osv-scanner", "Go", 12704, 144,
     "Google 用 Go 编写的开源漏洞扫描器，基于 osv.dev 的开源漏洞数据库对依赖与容器镜像进行风险排查；本自动化记录首现，今日新增第 13。"),
    ("t8y2/motty", "https://github.com/t8y2/motty", "Go", 7022, 124,
     "基于 Go 与 Viva 构建的原生桌面远程连接客户端，把 SSH、SFTP、端口转发、VNC/RDP 与 AI 助手/MCP 集成于单一窗口（无 webview），亦可通过 Docker 在浏览器运行；本自动化记录首现，按 dbx 先例本体为远程终端工具、不计 AI。"),
    ("AlexsJones/llmfit", "https://github.com/AlexsJones/llmfit", "Rust", 42537, 45,
     "用一条命令在数百种大模型与服务提供商中匹配本机硬件可运行配置的 Rust 工具，帮助本地部署者快速选型；回归榜单（上次 12-15），今日新增仅 +45 却列原始榜单第 5，印证榜单排序不只看当日增量。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {r[0] for r in REPOS} - {
    "physicsdolphin/nv-uefi-unlocker",
    "soxoj/maigret",
    "google/osv-scanner",
    "LadybirdBrowser/ladybird",
    "DavidHDev/react-bits",
    "t8y2/motty",
}
NON_AI_REASON = {
    "physicsdolphin/nv-uefi-unlocker": "NVIDIA GPU UEFI 固件解锁工具，硬件调校本体、非 AI 产品（沿用 12-31 判定）",
    "soxoj/maigret": "OSINT 用户名公开信息聚合工具，按 sherlock 先例不计 AI",
    "google/osv-scanner": "基于 osv.dev 的开源依赖漏洞扫描器，安全工具本体、非 AI 产品",
    "LadybirdBrowser/ladybird": "独立自研浏览器引擎，基础设施本体、非 AI 产品",
    "DavidHDev/react-bits": "React/Next.js 动效与交互组件库，虽面向 AI 智能体友好但本体为前端 UI 组件库（按 astryx 先例不计 AI）",
    "t8y2/motty": "SSH/SFTP/VNC/RDP 原生远程桌面客户端，AI 助手与 MCP 为附加能力（按 dbx 先例不计 AI）",
}


def build_insights(repos):
    total = sum(r[4] for r in repos)
    top, second, third = repos[:3]
    diff = total - PREV_TOTAL
    if diff >= 0:
        trend = f"回升约 {round(diff / PREV_TOTAL * 100, 1)}%" if diff else "基本持平"
    else:
        trend = f"回落约 {round(abs(diff) / PREV_TOTAL * 100, 1)}%"
    trio = top[4] + second[4] + third[4]
    six = sum(r[4] for r in repos[:6])
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    langs = "、".join(f"{k}（{v}）" for k, v in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])))
    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON[r[0]]}）" for r in repos if r[0] not in AI_NAMES)
    return [
        f'<li><b>涨星冠军蝉联，与 GitHub 原始榜单首位一致</b>：physicsdolphin/nv-uefi-unlocker（+{top[4]:,}）连续第三日登顶今日新增，且恰好位居 GitHub 原始榜单首位（合并表述场景）；mattpocock/skills（+{second[4]:,}）与 firecrawl（+{third[4]:,}）分列第 2、3。不过原始榜单中位次与涨幅排序仍有明显错位：AlexsJones/llmfit（+{repos[-1][4]:,}）列原始第 5、按新增仅第 15，soxoj/maigret（+{repos[3][4]:,}）列原始第 8、按新增第 4，DavidHDev/react-bits（+{repos[5][4]:,}）列原始第 15、按新增第 6。本报告统一按今日新增 Star 降序呈现。</li>',
        f'<li><b>增量较上一期{trend}，但榜单席位明显扩张</b>：收录 {len(repos)} 个仓库、合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 11 仓库）{trend}，席位增加 {len(repos) - 11} 个。近期走势：12-27 +9,356 → 12-28 +9,501 → 12-29 +12,682 → 12-30 +12,696 → 12-31 +16,098 → 01-01 +7,981 → 今日 +{total:,}；假期尾声头部涨星放缓，但长尾项目集中回流，榜单规模回到 15 席。</li>',
        f'<li><b>前三贡献 {round(trio / total * 100)}%、前六占 {round(six / total * 100)}%</b>：前三（nv-uefi-unlocker、mattpocock/skills、firecrawl）合计 +{trio:,} Stars，前六再加 maigret、shannon、react-bits 合计 +{six:,}，其余 {len(repos) - 6} 个项目合计 +{total - six:,}；尾仓 AlexsJones/llmfit 为 +{repos[-1][4]:,}，头尾差约 {round(top[4] / repos[-1][4])} 倍，集中度较 01-01（头尾差约 51 倍）显著缓和。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 {lang_stats["Python"]} 席居首，Rust 与 Go 各 {lang_stats["Rust"]} 席并列第二，TypeScript {lang_stats["TypeScript"]} 席，Shell 与 JavaScript 各 1 席；全部语言色已内置于引擎，无灰色回退。</li>',
        f'<li><b>榜单换血：延续 7、回归 5、新进 3、掉榜 4</b>：相对 {PREV_DATE}，nv-uefi-unlocker、mattpocock/skills、firecrawl、MiniCPM-o、shannon、maigret、hatchet 延续在榜；回归 unsloth（上次 12-10）、speech-to-speech（上次 07-31）、NVIDIA/SkillEvaluator（上次 11-19）、ladybird（上次 08-11）与 llmfit（上次 12-15）；新面孔为 DavidHDev/react-bits、google/osv-scanner、t8y2/motty；0x0funky/agent-sprite-forge、opendatalab/MinerU、bytedance/deer-flow、shinyobjectz/raea 退出，换手率约 {round((5 + 3 + 4) / 15 * 100)}%。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI {len(repos) - len(AI_NAMES)} 项为 {non_ai}。AlexsJones/llmfit 作为本地大模型选型专用工具按 llama.cpp 先例计入 AI；NVIDIA/SkillEvaluator 面向智能体技能与插件评测，计入 AI；react-bits 与 motty 虽分别标注「Built for humans and AI agents」和附带 AI 助手/MCP，本体分别为前端组件库与远程桌面客户端，按 astryx / dbx 先例不计 AI。</li>',
        f'<li><b>主题观察：硬件调校连庄，开源基础设施与「可信护栏」集中回流</b>：nv-uefi-unlocker 以低星高增连续领跑 GPU 固件调校；技能与知识层由 mattpocock/skills、firecrawl、NVIDIA/SkillEvaluator 构成「技能供给—知识接入—质量评测」闭环；unsloth、MiniCPM-o、speech-to-speech、llmfit 覆盖本地训练、全模态交互与语音智能体；shannon 与 osv-scanner 分别代表授权渗透测试与开源依赖漏洞扫描；ladybird 与 react-bits 则是独立浏览器与前端组件生态的代表。</li>',
        f'<li><b>里程碑与高星仓库</b>：2 座 10 万+ 同榜——mattpocock/skills 365,054、firecrawl 228,499；unsloth 86,658、ladybird 73,676、shannon 56,528、react-bits 56,836 构成 5～9 万星梯队；低星高增代表为 physicsdolphin/nv-uefi-unlocker（9,866 星 +{top[4]:,}）与 NVIDIA/SkillEvaluator（5,988 星 +{repos[10][4]:,}）。无 100 万+ 星项目。</li>',
        f'<li><b>内容口径核验</b>：今日 {len(repos)} 个仓库全部收录，无政治敏感、无 VPN / 代理 / 规避访问服务类、无绕过 AI 安全防护类。KeygraphHQ/shannon 为授权渗透测试工具（沿用 Decepticon 先例），soxoj/maigret 为公开信息 OSINT 工具（沿用 sherlock 先例），physicsdolphin/nv-uefi-unlocker 沿用 12-31 硬件固件调校判定，t8y2/motty 的 SSH/端口转发属通用远程连接功能而非访问规避，均以中性技术口径收录。</li>',
        f'<li><b>数据可信度</b>：原始 HTML 为 595,848 字节、以 &lt;/html&gt; 完整闭合、含 15 个 Box-row，且 mtime 校验为本轮新写入；WebFetch 的 since=daily 独立视图逐项匹配全部 15 个仓库、顺序与今日新增，合计同为 +{total:,}。累计 Star 以原始 HTML 为准。</li>',
    ]


if __name__ == "__main__":
    base.TODAY = date(2027, 1, 2)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 15
    assert sum(r[4] for r in REPOS) == 6766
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
    print("Summary: 15 repos, +6,766 stars today (no exclusions)")
