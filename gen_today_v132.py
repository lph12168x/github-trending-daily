"""Generate GitHub Trending report for 2026-12-21 (v132).
Raw HTML: 585,710 chars / 585,723 bytes, complete </html>, 14 Box-row articles,
fetched via --resolve 140.82.114.3, mtime 09:47 CST. WebFetch independently
confirmed the same 14 repos/order/today stars; +6,955.
All repos included (PS5 kernel research = console reverse engineering, not an
access-circumvention tool, included per AnyPS5 precedent). AI whitelist 12/14.
Reuses gen_today_v26's light/dark HTML and MD engine.
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-21"
TODAY_FMT = "2026年12月21日"
PREV_TOTAL = 8143
PREV_DATE = "12-18"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("Leonxlnx/cinetic", "https://github.com/Leonxlnx/cinetic", "TypeScript", 6957, 1369,
     "面向编码智能体的电影感开场片与动态设计技能（Cinetic v3），用代码驱动脚本撰写、动画制作、配乐剪辑与导出校验，交付影片的同时保留可修改的源码；今日涨幅第一。"),
    ("google/GNM", "https://github.com/google/GNM", "Python", 4318, 1240,
     "Google 开源的参数化人体模型生态（Generative aNthropometric Model），以高保真 3D 头部统计模型 GNM Head 与单目推理拟合套件 GNM Prediction 为核心，服务计算机视觉、图形学与生成式 AI，Apache 2.0 许可；今日涨幅第二，且为 GitHub 原始榜单首位。"),
    ("immich-app/immich", "https://github.com/immich-app/immich", "TypeScript", 123006, 682,
     "高性能自托管照片与视频管理方案，提供时间线、相册、人脸聚类与多用户分享，是 Google Photos 的开源替代；今日涨幅第三，累计 Star 123,006。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 131569, 659,
     "完全本地运行的开源 ElevenLabs 替代，支持语音克隆、语音设计、视频配音、听写、转录与 646 语种有声书创作；今日涨幅第四，累计 Star 131,569 为今日最高。"),
    ("sickn33/agentic-awesome-skills", "https://github.com/sickn33/agentic-awesome-skills", "Python", 52814, 613,
     "收录 3,823+ 个可复用 AI 智能体技能的资源库，覆盖 Claude Code、Codex、Cursor 与 Gemini CLI；AAS Core 新增本地目录发现、智能体自主选择与计划预览，支持 CLI、MCP 与插件。"),
    ("fastrepl/anarlog", "https://github.com/fastrepl/anarlog", "Rust", 11823, 533,
     "开源、本地优先的 AI 会议记事本，无机器人、本地 SQLite、自带密钥（BYOK），以 Rust + GPUI 实现对标 Granola；今日涨幅第六。"),
    ("openhackai/OpenHack", "https://github.com/openhackai/OpenHack", "TypeScript", 3003, 511,
     "本地运行的 AI 安全扫描器，可对源码做审查，也可在 Docker 沙箱中对已授权的 Web 应用做渗透测试，每个发现由独立智能体复现并生成概念验证，全程留在本地工作区；今日涨幅第七。"),
    ("google-research/harness2", "https://github.com/google-research/harness2", "Python", 30972, 352,
     "Google Research 开源的「递归智能体编排」框架（Harness²），在模型权重固定的前提下连接两层递归，让智能体应对设计时未见过的新任务，开箱即用并附带 JobBench 等基准。"),
    ("HiveForensics-AI/knolo-core", "https://github.com/HiveForensics-AI/knolo-core", "JavaScript", 845, 327,
     "面向 AI 智能体共享知识的开放框架，把知识打包为可验证、可按摘要固定并本地挂载的「知识镜像」，通过 MCP 消费并证明所用内容，本地优先、确定性、无需向量数据库。"),
    ("antirez/ds4", "https://github.com/antirez/ds4", "C", 25063, 202,
     "Redis 作者 antirez 开发的 DeepSeek 4 Flash 与 PRO 本地推理引擎，支持 Metal、CUDA 与 ROCm 后端。"),
    ("SnailSploit/Claude-Red", "https://github.com/SnailSploit/Claude-Red", "Python", 12991, 188,
     "面向 Claude 技能系统的攻击性安全技能精选库，每个技能以结构化 SKILL.md 沉淀专家级方法论，覆盖 SQL 注入、shellcode、EDR 规避与漏洞利用等攻击面。"),
    ("1jehuang/jcode", "https://github.com/1jehuang/jcode", "Rust", 23086, 180,
     "用 Rust 编写的高性能编码智能体 harness，面向重型多智能体开发工作流优化。"),
    ("ag-ui-protocol/ag-ui", "https://github.com/ag-ui-protocol/ag-ui", "TypeScript", 23369, 57,
     "AG-UI 智能体与用户界面交互协议，把智能体接入前端应用，标准化 Agent 与 UI 之间的事件与状态通信。"),
    ("ZigZagBoi1/V14.00-v14.23-Research", "https://github.com/ZigZagBoi1/V14.00-v14.23-Research", "Assembly", 951, 42,
     "面向 PS5 14.00–14.23 系统的开源内核读写越狱研究，内核 R/W 已完成，可自行克隆构建；属主机逆向研究（沿用 AnyPS5 先例收录），今日涨幅末位。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {
    "Leonxlnx/cinetic", "google/GNM", "debpalash/VoiceStudio",
    "sickn33/agentic-awesome-skills", "fastrepl/anarlog", "openhackai/OpenHack",
    "google-research/harness2", "HiveForensics-AI/knolo-core", "antirez/ds4",
    "SnailSploit/Claude-Red", "1jehuang/jcode", "ag-ui-protocol/ag-ui",
}
NON_AI_REASON = {
    "immich-app/immich": "自托管照片与视频管理服务",
    "ZigZagBoi1/V14.00-v14.23-Research": "PS5 内核越狱研究（主机逆向，非规避访问类）",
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
        f'<li><b>涨星冠军 Cinetic，原始榜单首位为 Google GNM</b>：Cinetic（+{top[4]:,}）、GNM（+{second[4]:,}）与 immich（+{third[4]:,}）分列今日新增前三位；GNM 同时是 GitHub 原始榜单首位，按新增重排后列第二。本报告按今日新增 Star 降序重排。</li>',
        f'<li><b>热度回落约 {abs(change)}%，榜单扩至 {len(repos)} 席</b>：今日合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 11 仓库）回落。近期走势：12-14 +6,605 → 12-15 +10,033 → 12-16 +12,732 → 12-17 +10,066 → 12-18 +8,143 → 今日 +{total:,}。12-19/12-20 为周末无报告，今日为周一全新榜单。完整 HTML 与独立 WebFetch 视图确认均为 {len(repos)} 个仓库，非抓取截断。</li>',
        f'<li><b>头部三强贡献 {round(trio / total * 100)}% 增量</b>：Cinetic、GNM、immich 合计 +{trio:,} Stars；今日 2 席单日破千，长尾 PS5 内核研究为 +{repos[-1][4]:,}，头尾差距约 {round(top[4] / repos[-1][4], 1)} 倍，分布较前期更均衡。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 5 席居首，TypeScript 占 4 席；Rust 2 席，JavaScript、C、Assembly 各 1 席，全部语言均已配置卡片色，无灰色回退。</li>',
        '<li><b>榜单大换血：新面孔 14、延续 0、掉榜 11</b>：今日为周一全新榜单，14 个仓库相对 12-18 全部为新面孔；12-18 的 skills、Decepticon、OpenAI Plugins、claude-code-best-practice、rusty-teams、superpowers、passenger、fiber、trivy、gemini-skills、openpilot 今日全部退出。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI 的 2 个为 {non_ai}。GNM 为 3D 参数化人体模型与感知栈（生成式/视觉基础模型），DeepSeek 推理引擎按 llama.cpp/BitNet 先例计入；PS5 内核研究属主机逆向、非规避访问类工具，按 AnyPS5 先例收录。</li>',
        f'<li><b>主题观察：智能体「技能 + 编排 + 安全」三线集中登场</b>：Cinetic（动态设计技能）、agentic-awesome-skills（3,823+ 技能库）、Claude-Red（攻击性安全技能）构成技能层，Harness²（递归编排）、knolo-core（智能体知识共享）、AG-UI（交互协议）、jcode（编码 harness）构成编排基础设施，OpenHack 与 Claude-Red 主打 AI 安全；GNM 与 immich 则代表图形/视觉基础模型与自托管应用方向。</li>',
        f'<li><b>里程碑与低星项目</b>：VoiceStudio 131,569 与 immich 123,006 为今日两座 10 万+ 星仓库；knolo-core 845 星 +327、PS5 内核研究 951 星 +42、OpenHack 3,003 星 +511 属低星高增。无 100 万+ 星项目。</li>',
        f'<li><b>数据可信度</b>：原始页面 585,710 字符 / 585,723 字节、以 &lt;/html&gt; 完整闭合、含 {len(repos)} 个 Box-row，经 --resolve 140.82.114.3 抓取、文件 mtime 09:47 CST 且在本轮写入；WebFetch 独立视图给出相同仓库、顺序和涨幅序列，逐项求和同为 +{total:,}。累计 Star 以原始 HTML 为准。</li>',
    ]

if __name__ == "__main__":
    base.TODAY = date(2026, 12, 21)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 14
    assert sum(r[4] for r in REPOS) == 6955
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
    print("Summary: 14 repos, +6,955 stars today")
