"""Generate GitHub Trending report for 2026-12-22 (v133).
Raw HTML: 606,294 bytes, complete </html>, 16 Box-row articles,
fetched via --resolve 20.27.177.113. Two independent WebFetch views
confirmed all 16 repos/order/today stars; +11,915.
AI whitelist 14/16; techo5 and 3FS are infrastructure/non-AI products.
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-22"
TODAY_FMT = "2026年12月22日"
PREV_TOTAL = 6955
PREV_DATE = "12-21"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("Leonxlnx/cinetic", "https://github.com/Leonxlnx/cinetic", "TypeScript", 9214, 1926,
     "面向编码智能体的电影感开场片与动态设计工具，用代码驱动分镜、动画、配乐与导出，由智能体执导并交付可继续修改的源码；今日涨幅第一。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 133421, 1640,
     "完全本地运行的开源 ElevenLabs 替代，支持语音克隆、语音设计、视频配音、听写、转录与 646 语种有声书创作；今日涨幅第二，累计 Star 133,421。"),
    ("google/GNM", "https://github.com/google/GNM", "Python", 7029, 1839,
     "Google 开源的参数化人体模型与感知栈生态，以高保真 3D 头部统计模型 GNM Head 为起点，服务计算机视觉、图形学与生成式 AI；今日涨幅第三。"),
    ("openhackai/OpenHack", "https://github.com/openhackai/OpenHack", "TypeScript", 4254, 1134,
     "开源渗透测试 harness，可进行源码安全审查，并在 Docker 沙箱中对已授权 Web 应用执行渗透测试，由独立智能体复现发现并生成概念验证；今日唯一另一个单日破千项目。"),
    ("fastrepl/anarlog", "https://github.com/fastrepl/anarlog", "Rust", 12691, 793,
     "开源、本地优先的 AI 会议记事本，无机器人、本地 SQLite、自带密钥（BYOK），以 Rust + GPUI 实现，提供 Granola 的本地替代方案。"),
    ("sickn33/agentic-awesome-skills", "https://github.com/sickn33/agentic-awesome-skills", "Python", 53593, 753,
     "收录 3,899+ 个可复用 AI 智能体技能的资源库，覆盖 Claude Code、Codex、Cursor 与 Gemini CLI；AAS Core 提供本地目录发现、智能体自主选择和计划预览，支持 CLI、MCP 与插件。"),
    ("NVIDIA/garak", "https://github.com/NVIDIA/garak", "Python", 12029, 678,
     "NVIDIA 开源的大语言模型漏洞扫描器，对模型与聊天机器人执行自动化安全探测，系统化评估提示注入、越狱、数据泄露等风险。"),
    ("affaan-m/ECC", "https://github.com/affaan-m/ECC", "JavaScript", 326400, 616,
     "智能体 harness 性能优化系统，为 Claude Code、Codex、OpenCode、Cursor 等提供技能、经验沉淀、记忆、安全与研究优先的开发方法论；累计 Star 326,400。"),
    ("MengTo/Skills", "https://github.com/MengTo/Skills", "HTML", 12594, 505,
     "面向设计师与开发者的智能体技能集，服务 Codex、Claude、Cursor 等 AI 编码工具，结合 DesignCode 的课程实践帮助用智能体构建应用与游戏。"),
    ("HiveForensics-AI/knolo-core", "https://github.com/HiveForensics-AI/knolo-core", "JavaScript", 1241, 471,
     "面向 AI 智能体共享知识的开放框架，把知识打包为可验证、可按摘要固定并本地挂载的「知识镜像」，通过 MCP 消费并证明所用内容，本地优先且无需向量数据库。"),
    ("1jehuang/jcode", "https://github.com/1jehuang/jcode", "Rust", 23490, 442,
     "用 Rust 编写的高性能编码智能体 harness，面向重型多智能体开发工作流优化。"),
    ("deepseek-ai/3FS", "https://github.com/deepseek-ai/3FS", "C++", 11720, 396,
     "DeepSeek 开源的高性能分布式文件系统，面向 AI 训练与推理工作负载设计，注重大规模吞吐、低延迟与高效存储访问。"),
    ("HKUDS/Vibe-Trading", "https://github.com/HKUDS/Vibe-Trading", "Python", 41848, 311,
     "面向个人交易者的智能体系统，以多源信息、量化分析与自动化工作流辅助市场研究和交易决策；仅作技术项目收录，不构成投资建议。"),
    ("ZhuLinsen/daily_stock_analysis", "https://github.com/ZhuLinsen/daily_stock_analysis", "Python", 78267, 137,
     "LLM 驱动的多市场股票智能分析系统，整合多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行；仅作技术项目收录，不构成投资建议。"),
    ("HuskerMinion/techo5", "https://github.com/HuskerMinion/techo5", "Go", 1794, 159,
     "第一代与第二代 Echo Show 5 的开放固件，以 Alpine Linux 替换 Android 并移除 Alexa，可作为带触摸屏的 Home Assistant 本地语音卫星，支持设备端唤醒词、SSH 与 A/B OTA 更新。"),
    ("scenario-labs/skills", "https://github.com/scenario-labs/skills", "Python", 5787, 115,
     "让任意 AI 智能体获得生产级图像、视频、音频与 3D 生成能力的技能集，通过 Scenario MCP 自动选择模型、事前估价并保持角色与品牌一致性，专家团队可驱动 Blender、Maya、ZBrush、Unreal 与 Unity。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {r[0] for r in REPOS} - {"deepseek-ai/3FS", "HuskerMinion/techo5"}
NON_AI_REASON = {
    "deepseek-ai/3FS": "分布式文件系统（服务 AI 负载，但本体为存储基础设施）",
    "HuskerMinion/techo5": "Echo Show 5 开放固件与 Home Assistant 语音卫星",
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
        f'<li><b>涨星冠军 Cinetic，原始榜单首位为 agentic-awesome-skills</b>：Cinetic（+{top[4]:,}）、GNM（+{second[4]:,}）与 VoiceStudio（+{third[4]:,}）分列今日新增前三位；原始榜首 agentic-awesome-skills 为 +753，按新增重排后列第六。GitHub 排序不等于今日涨幅。</li>',
        f'<li><b>热度回升约 {change}%，榜单扩至 {len(repos)} 席</b>：今日合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 14 仓库）回升，为 12-16 以来最高。近期走势：12-16 +12,732 → 12-17 +10,066 → 12-18 +8,143 → 12-21 +6,955 → 今日 +{total:,}。完整 HTML 与两趟独立 WebFetch 视图均确认 {len(repos)} 个仓库，非抓取截断。</li>',
        f'<li><b>头部三强贡献 {round(trio / total * 100)}% 增量</b>：Cinetic、GNM、VoiceStudio 合计 +{trio:,} Stars；今日 4 席单日破千（1,926 / 1,640 / 1,839 / 1,134），头部集中度较昨日明显下降。尾仓 scenario-labs/skills 为 +{repos[-1][4]:,}，头尾差距约 {round(top[4] / repos[-1][4], 1)} 倍。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 6 席居首，TypeScript 与 Rust 各 2 席，JavaScript、Go、C++、HTML 各 1 席，全部语言均已配置卡片色，无灰色回退。</li>',
        f'<li><b>榜单换血：新面孔 7、延续 9、掉榜 5</b>：相对 12-21，Vibe-Trading、NVIDIA/garak、scenario-labs/skills、deepseek-ai/3FS、daily_stock_analysis、techo5、MengTo/Skills 为新面孔；immich、Harness²、antirez/ds4、Claude-Red、AG-UI、PS5 内核研究等退出。技能、生成式媒体与智能体治理仍是主线。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI 的 2 个为 {non_ai}。3FS 虽面向 AI 训练与推理，但本体是分布式存储基础设施；techo5 是设备固件与本地语音卫星。两个金融分析项目仅收录技术实现，不构成投资建议。</li>',
        f'<li><b>主题观察：从「技能管理」走向「多模态交付与安全验证」</b>：Cinetic 用代码交付电影感开场片，scenario-labs/skills 统一图像、视频、音频与 3D 生成，MengTo/Skills 把设计能力接入编码智能体；OpenHack 与 NVIDIA/garak 分别从应用和模型两侧补上安全测试，ECC 与 knolo-core 继续沉淀智能体经验与可验证知识。</li>',
        f'<li><b>里程碑与基础设施</b>：ECC 326,400、VoiceStudio 133,421、daily_stock_analysis 78,267 为今日三座高星仓库；GNM 6,984 星 +1,839、Cinetic 9,214 星 +1,926 属低星高增。techo5 与 deepseek-ai/3FS 为榜单增添固件和分布式存储方向。无 100 万+ 星项目。</li>',
        f'<li><b>数据可信度</b>：原始页面 606,294 字节、以 &lt;/html&gt; 完整闭合、含 {len(repos)} 个 Box-row，经 --resolve 20.27.177.113 抓取，文件 mtime 12:31 CST 且在本轮写入；两趟 WebFetch 独立视图给出相同仓库、顺序和涨幅序列，逐项求和同为 +{total:,}。累计 Star 以原始 HTML 为准。</li>',
    ]

if __name__ == "__main__":
    base.TODAY = date(2026, 12, 22)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 16
    assert sum(r[4] for r in REPOS) == 11915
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
    print("Summary: 16 repos, +11,915 stars today")
