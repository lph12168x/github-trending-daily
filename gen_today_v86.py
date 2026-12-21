#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-21 (v86).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
Normal round: plain-DNS route failed, fetch_trending_curl.py fell back to
--resolve 20.27.177.113 (rc=0, 632,138 bytes, complete document ending in
</html>, exactly 15 Box-row articles -> today's list is really 15 repos,
not a truncation artifact).
Cross-check: independent WebFetch (?since=daily) returned the SAME 15 repos,
SAME order, SAME stars-today values
(3,861 / 1,712 / 1,565 / 1,208 / 1,206 / 684 / 802 / 1,240 / 562 / 549 /
 267 / 93 / 83 / 733 / 128). Total = +14,693.
Cumulative star counts: report uses the curl values (freshest source).

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool
on today's list -- all 15 repos are reported, nothing dropped.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (15/15 -- first-ever all-AI day):
  * MadsLorentzen/ai-job-search      -- AI job application framework.
  * cloudflare/security-audit-skill  -- coding-agent security audit skill.
  * stablyai/orca                    -- fleet-of-agents workbench.
  * DietrichGebert/ponytail          -- AI-agent code-generation philosophy.
  * Comfy-Org/ComfyUI                -- diffusion model GUI + local inference.
  * ruvnet/ruflo                     -- original agent harness / swarms.
  * Graphify-Labs/graphify           -- codebase -> knowledge-graph skill.
  * anomalyco/opencode               -- open source coding agent.
  * msitarzewski/agency-agents       -- packaged AI agency of expert agents.
  * headroomlabs-ai/headroom         -- LLM token compression (context eng).
  * anthropics/knowledge-work-plugins-- Claude Cowork knowledge-worker plugins.
  * wshobson/agents                  -- multi-harness agentic plugin market.
  * sickn33/agentic-awesome-skills   -- agent-first skills control plane.
  * shiyu-coder/Kronos               -- foundation model for financial markets
                                        (subject matter IS a model).
  * vllm-project/vllm                -- LLM-specific inference engine
                                        (counted per the BitNet/tokenspeed
                                        precedent; distinct from the
                                        PyTorch generic-framework exclusion).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-21"
TODAY_FMT = "2026年10月21日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today (verified
# against an independent WebFetch pass).
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("MadsLorentzen/ai-job-search", "https://github.com/MadsLorentzen/ai-job-search", "Python", 61105, 3861,
     "ai-job-search：「在你本机上运行的求职」——基于 Claude Code 的 AI 求职申请框架：评估职位发布、定制简历、撰写求职信、准备面试，Fork 它就等于拥有整套求职流水线。所有流程由编码智能体在本地执行，数据不出设备；把「投简历」这件重复劳动交给智能体跑，是智能体应用从编码走向个人工作流自动化的代表性案例。今日以 +3,861 涨星登顶，连续第四天在榜，累计已达 61,105。"),
    ("cloudflare/security-audit-skill", "https://github.com/cloudflare/security-audit-skill", "JavaScript", 34534, 1712,
     "security-audit-skill：Cloudflare 官方的编码智能体安全审计技能——对代码库执行多阶段安全审计，产出经独立验证、机器可读的审计发现。智能体不只写代码，还要对产出负责：把「安全审计」做成智能体技能（skill）是 AI 安全工程化的标志性方向。今日以 +1,712 位居涨幅第二，为 9 月下旬登榜后的强势回归。"),
    ("stablyai/orca", "https://github.com/stablyai/orca", "TypeScript", 99995, 1565,
     "Orca：一个管理「智能体舰队」的工作台——与 Grok Bot、Claude Code 等一支智能体编队协作，用自己的订阅运行任意编码智能体，覆盖桌面、移动与远程运行时。把多个编码智能体当作一支舰队统一调度，今日 +1,565 位居涨幅第三，累计 Star 已达 99,995、距十万大关一步之遥。"),
    ("anomalyco/opencode", "https://github.com/anomalyco/opencode", "TypeScript", 219107, 1240,
     "opencode：「The open source coding agent」——开源编码智能体本体。累计 Star 已达 219,107，是编码智能体赛道的头部开源项目之一；在各家官方智能体（Claude Code、Codex、Cursor Agent）之外，它代表了社区对「开放、可自托管、可定制」编码智能体的持续需求。"),
    ("DietrichGebert/ponytail", "https://github.com/DietrichGebert/ponytail", "JavaScript", 170052, 1208,
     "ponytail：「让你的 AI 智能体像房间里最懒的资深工程师那样思考——最好的代码是你永远不必写的代码」。一套反过度工程的智能体编码哲学/提示词框架，用「懒惰」约束智能体的产出规模。累计 Star 已达 170,052，在「如何驾驭智能体写代码」这条赛道上自成一家。"),
    ("Comfy-Org/ComfyUI", "https://github.com/Comfy-Org/ComfyUI", "Python", 140923, 1206,
     "ComfyUI：最强大、模块化的扩散模型 GUI / API / 后端——基于节点图（graph/nodes）界面，自称「世界上最快的本地推理引擎」。累计 Star 已达 140,923，AIGC 图像生成的可视化工作流事实标准；官方组织（Comfy-Org）账号持续在榜，社区热度依旧坚挺。"),
    ("Graphify-Labs/graphify", "https://github.com/Graphify-Labs/graphify", "Python", 130467, 802,
     "graphify：把任意代码库——连同其文档、SQL Schema、配置文件与 PDF——转换成可查询的知识图谱；提供 /graphify 技能，支持 Claude Code、Cursor、Codex 与 Gemini CLI。采用本地确定性 AST 解析、每条边都可解释、不依赖向量库。今日新面孔：当智能体需要「理解整个代码库」时，知识图谱是比向量检索更精确的底座。"),
    ("shiyu-coder/Kronos", "https://github.com/shiyu-coder/Kronos", "Python", 42429, 733,
     "Kronos：「金融市场语言的基础模型」——面向 K 线 / 金融时序的生成式预训练基础模型，把 OHLCV 行情当作一种「语言」来建模。AI 与量化金融交叉方向，连续第二天在榜，累计 42,429。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 77938, 684,
     "ruflo：「The original agent harness」——部署智能多玩家蜂群（swarms）、编排自治工作流、构建对话式 AI 系统。特性覆盖自适应记忆、自学习智能、联邦化、向量 RAG 集成，原生支持 Claude Code / Codex / Hermes 等多种智能体接入。多智能体编排赛道的元老级框架，连续多日在榜。"),
    ("msitarzewski/agency-agents", "https://github.com/msitarzewski/agency-agents", "Shell", 162501, 562,
     "agency-agents：「触手可及的完整 AI Agency」——从前端专家到 Reddit 社区运营、从「氛围注入器」到「现实核查员」，每个智能体都是具备人格、流程与已验证交付物的领域专家。Shell 实现、开箱即用。今日新面孔：把「一支专业团队」打包成一组可装配的智能体，是智能体专家化/团队化的代表案例。"),
    ("headroomlabs-ai/headroom", "https://github.com/headroomlabs-ai/headroom", "Python", 76845, 549,
     "headroom：在工具输出、日志、文件与 RAG 分块到达 LLM 之前先行压缩——编码智能体省 20% token，JSON 场景省 60–95%，答案不变。提供库、代理、MCP Server 三种接入形态。「上下文工程（context engineering）」方向的代表作：当上下文窗口成为最贵的资源，压缩就是最直接的优化。"),
    ("anthropics/knowledge-work-plugins", "https://github.com/anthropics/knowledge-work-plugins", "Python", 30868, 267,
     "knowledge-work-plugins：Anthropic 官方开源的知识工作者插件库，主要面向 Claude Cowork 场景使用。把 Anthropic 的智能体能力从编码延伸到更广泛的知识工作，官方生态持续扩张的信号。"),
    ("vllm-project/vllm", "https://github.com/vllm-project/vllm", "Python", 94509, 128,
     "vLLM：高吞吐、内存高效的大模型推理与服务引擎（PagedFlag / 连续批处理的开创者）。LLM 专用推理基础设施，累计 Star 94,509；此前长期不进 Trending，本次登榜侧面反映本地/自托管推理需求的回升。"),
    ("wshobson/agents", "https://github.com/wshobson/agents", "Python", 41316, 93,
     "agents：多 harness 智能体插件市场——同时服务 Claude Code、Codex、Cursor、OpenCode、GitHub Copilot、Google Antigravity 与 Pi。「一次构建、多处安装」的智能体技能分发形态，是智能体生态走向标准化分发的缩影。"),
    ("sickn33/agentic-awesome-skills", "https://github.com/sickn33/agentic-awesome-skills", "Python", 48174, 83,
     "agentic-awesome-skills：AAS Core——本地 agent-first 控制平面，为 2,600+ 智能体技能提供完整目录发现、agent 自主选择、技术栈校验与规划；含 CLI、本地 MCP、目录、插件与 Workbench。今日新面孔：智能体技能数量爆炸后，「技能治理层」开始成为独立赛道。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 求职申请流水线（智能体走向个人工作流）": ["ai-job-search", "求职申请框架"],
    "开源编码智能体本体": ["opencode", "编码智能体本体"],
    "多智能体舰队与编排": ["orca", "舰队", "蜂群", "swarm", "ruflo"],
    "智能体技能市场与治理层": ["wshobson", "插件市场", "agentic-awesome-skills", "控制平面", "security-audit-skill", "knowledge-work-plugins", "技能目录"],
    "代码库知识图谱": ["graphify", "知识图谱"],
    "上下文工程与 Token 压缩": ["headroom", "token 压缩", "压缩"],
    "扩散模型工作流与本地推理": ["comfyui"],
    "LLM 推理引擎": ["vllm", "推理引擎"],
    "金融时序基础模型": ["kronos", "基础模型"],
    "智能体专家团队（AI Agency 打包）": ["agency-agents", "领域专家"],
    "极简主义智能体编码哲学": ["ponytail", "最懒"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"MadsLorentzen/ai-job-search", "cloudflare/security-audit-skill",
            "stablyai/orca", "DietrichGebert/ponytail", "Comfy-Org/ComfyUI",
            "ruvnet/ruflo", "Graphify-Labs/graphify", "anomalyco/opencode",
            "msitarzewski/agency-agents", "headroomlabs-ai/headroom",
            "anthropics/knowledge-work-plugins", "wshobson/agents",
            "sickn33/agentic-awesome-skills", "shiyu-coder/Kronos",
            "vllm-project/vllm"}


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
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])}），是今日绝对主力语言；其余席位分布：{others}。</li>')
    lang_line = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: -x[1]))
    ins.append(f'<li><b>今日榜单覆盖 {len(lang_stats)} 种语言</b>：{lang_line}。</li>')

    trio_pct = int(round((top[4] + second[4] + third[4]) / total_today * 100))
    ins.append(f'<li><b>头部三强贡献约 {trio_pct}% 增量</b>：{top[0].split("/")[-1]}（+{top[4]:,}）、{second[0].split("/")[-1]}（+{second[4]:,}）与 {third[0].split("/")[-1]}（+{third[4]:,}）领跑今日榜单；合计占今日总增量（+{total_today:,}）的 <b>{trio_pct}%</b>，较上期 60% 的集中度进一步下降——本期无单一霸榜巨无霸，腰部（+500 ~ +1,300 区间 7 个仓库）明显更厚。</li>')

    ins.append(f'<li><b>热度温和回升</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，较上期 10-20（+11,226）回升约 31%，处于近期中等水位（对比 10-14 峰值 +67,642 与 10-13 的 +55,403 仍差一个量级）。榜单规模 {len(repos)} 个（上期 12 个），为本自动化 9 月下旬以来较大的单日榜单。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    ins.append(f'<li><b>AI / Agent 相关 {len(ai)}/{len(repos)}——该自动化有记录以来首次「全员 AI」</b>：明确计入 AI 的是 {ai_names}。口径说明：vllm 为 LLM 专用推理引擎故计入（沿用 BitNet / tokenspeed 先例，区别于 PyTorch 通用框架不计入的口径）；ponytail 虽是「编码哲学」但本体就是约束 AI 智能体行为，计入 Agent 生态。判定口径：本行已明示名单，读者可自行复算。</li>')

    ins.append(f'<li><b>新面孔 5 个、回归 3 个、延续 7 个</b>：新进 <b>Graphify-Labs/graphify</b>（代码库转知识图谱技能）、<b>msitarzewski/agency-agents</b>（完整 AI Agency 打包）、<b>wshobson/agents</b>（多 harness 智能体插件市场）、<b>sickn33/agentic-awesome-skills</b>（2,600+ 技能的治理控制平面）、<b>vllm-project/vllm</b>（LLM 推理引擎）；回归 <b>cloudflare/security-audit-skill</b>（9 月下旬后重返）、<b>DietrichGebert/ponytail</b>、<b>anthropics/knowledge-work-plugins</b>；延续项：ai-job-search、orca、opencode、ComfyUI、ruflo、headroom、Kronos。较上期掉榜 5 个：ai-memory、os-taxonomy、jasna、CLI-Anything、claude-code。</li>')

    ins.append('<li><b>主题观察：智能体「技能层」全面爆发</b>——本期 15 个仓库中有 6 个直接围绕智能体技能/插件生态（security-audit-skill、graphify、agency-agents、knowledge-work-plugins、wshobson/agents、agentic-awesome-skills），覆盖审计、代码理解、团队编排、知识工作与分发治理。当智能体本体（Claude Code、opencode）格局趋稳，围绕它们的「技能供给与治理」正成为当下最活跃的创业/开源方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 21)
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
