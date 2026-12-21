#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-30 (v72).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
The plain-DNS route worked on the first attempt this time:
curl rc=0, 613,790 bytes, document ends with </html>, contains exactly
14 `<article class="Box-row">` articles -> today's trending list is 14 repos
(not a truncation). No IP fallback was needed.

Freshness was verified (lesson from 2026-09-23): trending_raw.html /
trending.json were deleted BEFORE the fetch and the result checked with
`stat` afterwards -- mtime 12:31:22 vs wall clock 12:31:23.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 14 repos in the SAME order with IDENTICAL "stars today" values. Total
stars drift by a couple of dozen units between the two views (live counter);
this report uses the curl values.

CONTENT NOTE
------------
Reviewed the one borderline entry: averygan/reclip is a self-hosted
yt-dlp-based media downloader utility (the same category as yt-dlp and as
NanmiCoder/MediaCrawler, which has been included before), with an explicit
personal-use / respect-copyright disclaimer. It is NOT a circumvention or
access-evasion tool (unlike the PipePipe / fanqiang entries dropped on
2026-09-28 and 2026-09-04), so it is reported. No political-sensitivity
issues on today's list -- all 14 repos are reported, nothing dropped.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals. TeX is not yet in the
LANG_COLORS table (v71 patched it only at runtime), so it is added here.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-30"
TODAY_FMT = "2026年09月30日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 48597, 4758,
     "VoiceStudio：开源、完全本地运行的 ElevenLabs 替代品——语音克隆、音色设计、视频配音、听写、转写与有声书制作，覆盖 646 种语言。"),
    ("NVIDIA/OpenShell", "https://github.com/NVIDIA/OpenShell", "Rust", 10796, 990,
     "NVIDIA 官方开源的自主 AI 智能体安全运行时（Rust，Apache-2.0）：让智能体能够读写文件、安装软件包、调用 API、使用凭据，同时又不给它对数据、密钥与网络的无限访问权。两道防线——内核级强制执行（每个智能体跑在隔离沙箱里，文件访问、系统调用与每一条网络连接都先过策略检查）与形式化验证（策略变更生效前先算出会新开放哪些权限，高风险改动转人工复核）；智能体永远拿不到真实凭据，密钥只由运行时注入到发往白名单端点的请求里。"),
    ("vectorize-io/hindsight", "https://github.com/vectorize-io/hindsight", "Python", 43077, 2575,
     "Hindsight：会「学习」的智能体记忆系统。多数记忆方案只做对话历史召回，Hindsight 的目标是让智能体真正习得而非仅仅记住，并声称在 LongMemEval 长期记忆基准上取得当前最优成绩。核心是 retain / recall / reflect 三种操作，配合记忆银行、心智模型与知识页面；接入方式包括两行代码的 LLM 包装器、MCP 服务器与多种框架集成。"),
    ("paperclipai/paperclip", "https://github.com/paperclipai/paperclip", "TypeScript", 94656, 2458,
     "面向团队的 AI 智能体编排开源平台（Node.js 服务 + React 控制台）：把一群智能体当成一家公司来管理——先定义业务目标，再「招聘」团队（CEO、CTO、工程师、设计、市场，任意机器人、任意模型厂商），然后在同一个仪表盘里跟踪任务进度与成本。官方定位一语道破：「OpenClaw 是员工，Paperclip 是公司。」兼容 Claude Code、Codex、Cursor 等。"),
    ("t8y2/dbx", "https://github.com/t8y2/dbx", "Rust", 22308, 232,
     "DBX：仅 25 MB 的轻量级跨平台数据库客户端，支持 MySQL、PostgreSQL、SQLite、Redis、MongoDB、DuckDB、SQL Server 及达梦等 100+ 种数据库；提供桌面端、Docker、CLI 三种形态，并内置 AI 助手与 MCP Server，方便智能体直连数据库取数。"),
    ("mvschwarz/openrig", "https://github.com/mvschwarz/openrig", "TypeScript", 2526, 737,
     "OpenRig：多智能体 harness 编排器。用 YAML 定义你的智能体团队，一条命令即可拉起——让 Claude Code 与 Codex 同处一个 rig，作为一个系统统一管理。官方定位是「harness 包装模型，rig 包装你的 harness」，目标是把编码智能体从一堆凌乱的终端会话，变成一支常驻、有组织的团队。"),
    ("oblien/openship", "https://github.com/oblien/openship", "TypeScript", 13939, 437,
     "Openship：开源、可自托管的部署平台，内置 CI/CD。指向一个仓库（或本地目录、预构建产物），它就替你完成构建、发布、路由与 TLS 终结：自动探测技术栈（Node / Python / Go / Rust / PHP / Ruby / Java / .NET / Docker / monorepo）而无需配置文件，支持 Push-to-Deploy 与预览环境、回滚、自动 Let's Encrypt 证书、CDN、内置邮件服务器（DKIM/SPF/DMARC）、备份与实时监控。提供桌面应用、Web 控制台、CLI 与 SDK 四种入口，并额外暴露 MCP 端点供智能体调用；代码以 Apache-2.0 开源。"),
    ("averygan/reclip", "https://github.com/averygan/reclip", "HTML", 10266, 113,
     "ReClip：自托管的开源音视频下载器，带清爽的网页界面。基于 yt-dlp + ffmpeg 引擎，粘贴链接即可从 YouTube、TikTok、Instagram、X（Twitter）等 1000+ 站点下载，支持 MP4 / MP3 输出、画质选择、多链接批量下载与自动去重；后端仅约 150 行 Python，可直接 Docker 一键起。官方声明仅供个人使用，请遵守版权与平台条款。"),
    ("cs341-illinois/coursebook", "https://github.com/cs341-illinois/coursebook", "TeX", 3173, 572,
     "伊利诺伊大学 CS 341（系统编程）开源教材：把课程讲义、实验与作业整理成一本可自由使用的系统编程入门教科书，采用 LaTeX 撰写、可自行编译，覆盖进程、并发、内存与系统调用等核心主题。"),
    ("rohitg00/ai-engineering-from-scratch", "https://github.com/rohitg00/ai-engineering-from-scratch", "Python", 61605, 786,
     "系统化 AI 工程学习路径：20 个阶段、523 节课、52 个动手项目的开源课程（MIT 许可），主线是「学懂它、做出来、交付给别人」——覆盖智能体、RAG、MCP 协议、评测与成本控制、多模态等方向，并提供简体中文等 12 种语言的翻译入口。"),
    ("VectifyAI/PageIndex", "https://github.com/VectifyAI/PageIndex", "Python", 37548, 835,
     "PageIndex：不做向量、不做切块的「基于推理」RAG 文档索引。作者认为相似度 ≠ 相关性，而相关性需要推理——于是用层级树索引替代向量库，让 LLM 像人类专家翻阅长报告那样在索引树上推理定位。检索分两步：先为每篇文档生成树结构索引，再由智能体在树上做推理式检索，结果可溯源、可解释；官方称在金融文档问答基准 FinanceBench 上达到 98.7% 的当前最优准确率，适合财报、法律文书、监管文件与技术手册等长篇专业文档。"),
    ("willfaust/Madeira", "https://github.com/willfaust/Madeira", "C", 1127, 81,
     "Madeira：在未越狱（jailed）的 iOS 上运行 x86-64 Windows PC 游戏——通过 FEX-Emu（x86-64 → ARM64 指令转译）+ Wine（Windows API 兼容层）+ DXMT（Direct3D → Metal 图形翻译）三层兼容栈实现，全程无需越狱。"),
    ("dream-num/univer", "https://github.com/dream-num/univer", "TypeScript", 21941, 696,
     "面向 AI 智能体的「Office Harness」：把电子表格、文档、幻灯片、画布、关系表与 PDF 统一收敛到同一个运行时中。"),
    ("rakyll/hey", "https://github.com/rakyll/hey", "Go", 20525, 34,
     "hey：Go 编写的 HTTP 负载压测工具，ApacheBench（ab）的现代替代品。可指定并发级别与总请求数、用 -q 压制 QPS、发送自定义 POST/PUT 请求体，并输出延迟分布与状态码统计。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体内核级安全运行时": ["openshell", "沙箱"],
    "智能体长期记忆（会学习）": ["hindsight"],
    "智能体团队编排与企业级管控": ["paperclip"],
    "多智能体 Harness 统一编排": ["openrig"],
    "本地语音克隆与 646 语种配音": ["voicestudio", "646 种语言"],
    "无向量、推理式 RAG 文档检索": ["pageindex", "向量"],
    "Office 文档智能体运行时": ["univer", "office harness"],
    "AI 工程系统化学习路径（20 阶段 523 课）": ["523 节课", "ai 工程"],
    "非 AI：自托管部署平台（内置 CI/CD）": ["openship"],
    "非 AI：25 MB 跨平台数据库客户端": ["dbx"],
    "非 AI：自托管媒体下载器": ["reclip"],
    "非 AI：大学系统编程开源教材": ["coursebook", "系统编程"],
    "非 AI：未越狱 iOS 上跑 Windows 游戏": ["madeira", "fex-emu"],
    "非 AI：HTTP 压测工具": ["rakyll/hey"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword:
# dbx and openship both advertise AI/MCP features, but their core products are a
# database client and a deployment platform respectively, so keyword matching
# would over-count them. Use an explicit whitelist instead.
AI_NAMES = {"debpalash/VoiceStudio", "NVIDIA/OpenShell", "vectorize-io/hindsight",
            "paperclipai/paperclip", "mvschwarz/openrig",
            "rohitg00/ai-engineering-from-scratch", "VectifyAI/PageIndex",
            "dream-num/univer"}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    max_cnt = max(lang_stats.values())
    top_langs = sorted([l for l, c in lang_stats.items() if c == max_cnt])
    total_today = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[0]

    if top[0] == rank1[0]:
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，是本轮唯一突破四千的涨幅冠军。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])} 等），是今日主力语言。</li>')

    ins.append(f'<li><b>三强合计约占六成半增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）三者均突破两千 Stars，合计占今日总增量（+{total_today:,}）的 <b>{int((top[4]+second[4]+third[4])/total_today*100)}%</b>。</li>')

    ins.append(f'<li><b>热度继续走高</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，高于 9-29 的 +13,492 与 9-28 的 +11,991，为近期最高的一天；榜单规模也从昨日的 8 个回升至 {len(repos)} 个。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 生态继续主导榜单</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{ai_names}），覆盖智能体安全运行时、智能体长期记忆、团队级编排、多智能体 harness、语音克隆、推理式 RAG 与 Office 文档运行时；非 AI 项目 {len(repos)-len(ai)} 个（{non_ai}），分属部署平台、数据库客户端、媒体下载器、大学教材、iOS 兼容层与压测工具。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 30)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace
    # Languages first seen today; keep the palette authoritative (GitHub linguist).
    base.LANG_COLORS.update({"TeX": "#3D6117"})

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

    total_stars = sum(r[4] for r in REPOS)
    print(f"\nSummary: {len(REPOS)} repos, +{total_stars:,} stars today")
    print("Top 3 by today stars:")
    for i, r in enumerate(sorted(REPOS, key=lambda x: -x[4])[:3], 1):
        print(f"  #{i} {r[0]} (+{r[4]:,} stars)")

    print("\nPushing to GitHub...")
    base.git_push([html_path, md_path, "index.html"])
    print("\nDone! Published at: https://github.com/lph12168x/GitHub-Trending-Daily")
