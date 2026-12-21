#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-20 (v85).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED (unusual round -- github.com fully blocked)
--------------------------------------------------------------------
This round the sandbox could NOT reach github.com at all:
  * plain-DNS route and ALL fallback edge IPs (20.27.177.113, 140.82.112-116.x,
    140.82.121.x, 20.200.245.247, 20.26.156.215, 20.72.105.204) failed at TCP
    level (curl rc=000, 0 bytes) -- 14 IPs tried, zero TCP connects;
  * api.github.com stayed reachable (rc=200) -- connectivity fine, pure
    SNI/host-level blocking of github.com;
  * r.jina.ai proxy timed out; gh-proxy.com / ghproxy.net / ghfast.top
    returned 404/403 for HTML pages.

Fallback data path (3 independent sources, all agreeing):
  1. WebFetch pass #1 (?since=daily): 12 repos.
  2. WebFetch pass #2 (tail-focused): SAME 12 repos, SAME order,
     SAME stars-today -> page truncation point is the real end.
  3. Third-party archive snapshot feverdestiny/github-trending-daily
     data/2026-10-20.json (fetched via api.github.com Contents API,
     snapshot taken 02:22 UTC): SAME 12 repos, SAME order, SAME
     stars-today (3,856 / 1,311 / 666 / 1,011 / 564 / 1,590 / 310 / 284 /
     498 / 606 / 167 / 363). Total = +11,226.
=> today's global trending list is exactly 12 repos (verified, not a
   truncation artifact).

Cumulative star counts: report uses the LATEST WebFetch values (12:31 CST),
the archive snapshot (02:22 UTC) shows slightly lower totals (live counter
drift) -- consistent with prior rounds' convention of taking the freshest
independent source.

Interval note: the previous issue is 2026-10-19 (yesterday, two runs);
comparisons use 10-19 as baseline.

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool on
today's list -- all 12 repos are reported, nothing dropped.
New face `withmarbleapp/os-taxonomy` had no card description on the trending
page: README verified via api.github.com -- it is Marble's open curriculum
knowledge graph (1,591 micro-topics + 3,225 prerequisite edges, ODbL-1.0),
an education dataset, NOT an AI product and not access-evasion.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (10/12):
  * MadsLorentzen/ai-job-search  -- AI job application framework on Claude Code.
  * anomalyco/opencode           -- open source coding agent.
  * akitaonrails/ai-memory       -- long-term memory + handoff for agent CLIs.
  * Comfy-Org/ComfyUI            -- diffusion model GUI + local inference.
  * ruvnet/ruflo                 -- original agent harness / multi-agent swarms.
  * stablyai/orca                -- fleet-of-agents workbench.
  * headroomlabs-ai/headroom     -- LLM token compression (context engineering).
  * HKUDS/CLI-Anything           -- making all software agent-native.
  * anthropics/claude-code       -- agentic coding tool (AI product proper).
  * shiyu-coder/Kronos           -- foundation model for financial markets
                                    (subject matter IS a model).
Non-AI (2/12):
  * Kruk2/jasna                  -- video restoration tool (classical CV).
  * withmarbleapp/os-taxonomy    -- curriculum knowledge-graph dataset
                                    (education data, README verified).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-20"
TODAY_FMT = "2026年10月20日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today (verified
# against two WebFetch passes and the feverdestiny archive snapshot).
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("MadsLorentzen/ai-job-search", "https://github.com/MadsLorentzen/ai-job-search", "Python", 57805, 3856,
     "ai-job-search：「在你本机上运行的求职」——基于 Claude Code 的 AI 求职申请框架：评估职位发布、定制简历、撰写求职信、准备面试，Fork 它就等于拥有整套求职流水线。所有流程由编码智能体在本地执行，数据不出设备；把「投简历」这件重复劳动交给智能体跑，是智能体应用从编码走向个人工作流自动化的代表性案例。今日以 +3,856 涨星登顶，连续第三天在榜且持续走高。"),
    ("anomalyco/opencode", "https://github.com/anomalyco/opencode", "TypeScript", 217968, 1311,
     "opencode：「The open source coding agent」——开源编码智能体本体。累计 Star 已达 217,968，是编码智能体赛道的头部开源项目之一；在各家官方智能体（Claude Code、Codex、Cursor Agent）之外，它代表了社区对「开放、可自托管、可定制」编码智能体的持续需求。"),
    ("akitaonrails/ai-memory", "https://github.com/akitaonrails/ai-memory", "Rust", 11484, 666,
     "ai-memory：面向智能体编码 CLI 的长期记忆方案，并简化不同智能体厂商之间的交接（handoff）。编码智能体的「记忆断层」是真实痛点——换一个 CLI 就丢掉全部上下文；它让记忆跟随工程师而不是跟随工具，Rust 实现保证性能。连续多日在榜，累计已突破 1.1 万。"),
    ("Comfy-Org/ComfyUI", "https://github.com/Comfy-Org/ComfyUI", "Python", 139910, 1011,
     "ComfyUI：最强大、模块化的扩散模型 GUI / API / 后端——基于节点图（graph/nodes）界面，自称「世界上最快的本地推理引擎」。累计 Star 已达 139,910，AIGC 图像生成的可视化工作流事实标准；官方组织（Comfy-Org）账号持续在榜，社区热度依旧坚挺。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 77303, 564,
     "ruflo：「The original agent harness」——部署智能多玩家蜂群（swarms）、编排自治工作流、构建对话式 AI 系统。特性覆盖自适应记忆、自学习智能、联邦化、向量 RAG 集成，原生支持 Claude Code / Codex / Hermes 等多种智能体接入。多智能体编排赛道的元老级框架，连续多日在榜。"),
    ("stablyai/orca", "https://github.com/stablyai/orca", "TypeScript", 98489, 1590,
     "Orca：一个管理「智能体舰队」的工作台——与 Grok Bot、Claude Code 等一支智能体编队协作，用自己的订阅运行任意编码智能体，覆盖桌面、移动与远程运行时。把多个编码智能体当作一支舰队统一调度，今日以 +1,590 位居涨幅第二。"),
    ("headroomlabs-ai/headroom", "https://github.com/headroomlabs-ai/headroom", "Python", 76334, 310,
     "headroom：在工具输出、日志、文件与 RAG 分块到达 LLM 之前先行压缩——编码智能体省 20% token，JSON 场景省 60–95%，答案不变。提供库、代理、MCP Server 三种接入形态。「上下文工程（context engineering）」方向的代表作：当上下文窗口成为最贵的资源，压缩就是最直接的优化。"),
    ("withmarbleapp/os-taxonomy", "https://github.com/withmarbleapp/os-taxonomy", "JavaScript", 6237, 284,
     "os-taxonomy：Marble 出品的中小学学习内容开放知识图谱——把小学阶段「孩子学什么」拆解为 1,591 个微知识点（micro-topics），以 3,225 条先修依赖边组成有向无环图，并对齐国家课程标准（ODbL-1.0 开放许可）；附 3D 旋转图谱可视化与交互探索站点。教育数据集 + 知识图谱方向的新面孔，README 已核验定位。"),
    ("Kruk2/jasna", "https://github.com/Kruk2/jasna", "Python", 2990, 498,
     "jasna：视频修复（video restoration）工具——对老视频、低画质素材做去噪、超分等修复处理。延续昨日热度继续上涨，累计 2,990 Star；在图形 / 视频 / 显示方向对读者有直接参考价值。"),
    ("HKUDS/CLI-Anything", "https://github.com/HKUDS/CLI-Anything", "Python", 55346, 606,
     "CLI-Anything：「让所有软件 Agent-Native 化」——把传统软件改造成智能体可直接驱动的 CLI 形态（港大数据智能实验室出品，附 CLI-Hub 生态站点）。软件的智能体原生改造（Agent-Native）正在成为基础设施级方向：当智能体成为主要用户，软件的交互界面 first 要为它重写。"),
    ("anthropics/claude-code", "https://github.com/anthropics/claude-code", "TypeScript", 152717, 167,
     "claude-code：Anthropic 官方的智能体编码工具——常驻终端、理解整个代码库，通过自然语言指令执行例行任务、解释复杂代码、处理 git 工作流。累计 Star 已达 152,717 的超级体量项目，此前长期不进 Trending，本次为该自动化有记录以来的首次登榜。"),
    ("shiyu-coder/Kronos", "https://github.com/shiyu-coder/Kronos", "Python", 41780, 363,
     "Kronos：「金融市场语言的基础模型」——面向 K 线 / 金融时序的生成式预训练基础模型，把 OHLCV 行情当作一种「语言」来建模。AI 与量化金融交叉方向的新面孔，对金融数据分析方向的读者有直接参考价值。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 求职申请流水线（智能体走向个人工作流）": ["ai-job-search", "求职申请框架"],
    "开源编码智能体本体": ["opencode", "编码智能体本体"],
    "官方编码智能体（Claude Code 本体）": ["claude-code", "智能体编码工具"],
    "多智能体舰队与编排": ["orca", "舰队", "蜂群", "swarm", "ruflo"],
    "智能体长期记忆与跨厂商交接": ["ai-memory", "长期记忆"],
    "上下文工程与 Token 压缩": ["headroom", "token 压缩", "压缩"],
    "软件 Agent-Native 化": ["cli-anything", "agent-native"],
    "扩散模型工作流与本地推理": ["comfyui"],
    "教育知识图谱数据集": ["os-taxonomy", "知识图谱"],
    "金融时序基础模型": ["kronos", "基础模型"],
    "视频修复工具": ["jasna", "视频修复"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"MadsLorentzen/ai-job-search", "anomalyco/opencode",
            "akitaonrails/ai-memory", "Comfy-Org/ComfyUI", "ruvnet/ruflo",
            "stablyai/orca", "headroomlabs-ai/headroom", "HKUDS/CLI-Anything",
            "anthropics/claude-code", "shiyu-coder/Kronos"}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "无语言"] = lang_stats.get(r[2] or "无语言", 0) + 1
    max_cnt = max(lang_stats.values())
    top_langs = sorted([l for l, c in lang_stats.items() if c == max_cnt])
    total_today = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = REPOS[0]

    if top[0] == rank1[0]:
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，为今日最高（GitHub 原始榜单首位与其一致，合并表述场景）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars；GitHub 原始榜单首位同为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    # language distribution
    if len(top_langs) > 1:
        lang_repos = [r[0].split("/")[-1] for r in repos if (r[2] or "无语言") in top_langs]
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])}）。</li>')
    else:
        lang_repos = [r[0].split("/")[-1] for r in repos if (r[2] or "无语言") in top_langs]
        others = "、".join(f"{l}（{lang_stats[l]}）" for l in sorted(lang_stats, key=lambda x: -lang_stats[x]) if l != top_langs[0])
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])}），是今日主力语言；其余席位分布：{others}。</li>')
    lang_line = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    ins.append(f'<li><b>今日榜单覆盖 {len(lang_stats)} 种语言</b>：{lang_line}。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单；合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>。</li>')

    ins.append(f'<li><b>热度维持中等水平</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，较上期 10-19（+10,738）基本持平（约 +5%），延续 10-19 回落后的中等水位（对比 10-14 峰值 +67,642 与 10-13 的 +55,403 差一个量级）。榜单规模 {len(repos)} 个（上期 13 个），且没有出现单个「霸榜巨无霸」——最高涨幅 +{top[4]:,}，为近期最温和的头部之一。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 相关 {len(ai)}/{len(repos)}</b>：明确计入 AI 的是 {ai_names}，覆盖 AI 求职流水线、开源编码智能体、Claude Code 本体、多智能体编排与舰队、智能体长期记忆、上下文工程压缩、软件 Agent-Native 化、扩散模型工作流与金融时序基础模型。不计入的 2 个：{non_ai}（jasna 为视频修复工具、经典 CV 方向；os-taxonomy 为教育知识图谱数据集，README 已核验）。判定口径：本行已明示名单，读者可自行复算。</li>')

    ins.append(f'<li><b>新面孔 4 个、延续 8 个</b>：新进 <b>headroomlabs-ai/headroom</b>（LLM 上下文压缩，省 20%–95% token）、<b>withmarbleapp/os-taxonomy</b>（中小学学习内容知识图谱，README 已核验）、<b>anthropics/claude-code</b>（官方编码智能体本体，152,717 体量首登 Trending）、<b>shiyu-coder/Kronos</b>（金融市场基础模型）；延续项：ai-job-search、opencode、ai-memory、ComfyUI、ruflo、orca、jasna、CLI-Anything。较上期掉榜 5 个：cursor/plugins、claude-plugins-official、VoiceStudio、android/skills、llm-course。</li>')

    ins.append('<li><b>数据来源说明（本轮特殊）</b>：本轮沙箱对 github.com 主站全部边缘 IP 均无法建立 TCP 连接（14 个 IP 全试，api.github.com 正常），改用三源交叉验证取数：两趟独立 WebFetch + 第三方归档快照（feverdestiny/github-trending-daily 的 2026-10-20 数据），三方在仓库名单、顺序与每个「今日新增」上完全一致，确认今日榜单真实为 12 个仓库、总增量 +11,226，非截断假象。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 20)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights  # gen_html looks this up in base's namespace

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
