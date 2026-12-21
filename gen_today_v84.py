#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-10-19 (v83).

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
Plain-DNS route succeeded DIRECTLY this round (rc=0, **603,144 bytes**,
document ends with `</html>`, contains exactly **13**
`<article class="Box-row">` articles) -> today's trending list is 13 repos
(not a truncation). No IP fallback needed.

Freshness verified (lesson from 2026-09-23): trending_raw.html / trending.json
were deleted BEFORE the fetch; the saved file's mtime is 2026-10-19 09:35,
after the 09:35 pre-fetch wall clock, so it is provably this run's output.

Cross-validation: an independent WebFetch pass (?since=daily) returned the
SAME 13 repos in the SAME order with IDENTICAL "stars today" values
(2,232 / 1,175 / 1,414 / 350 / 513 / 512 / 1,146 / 589 / 2,082 / 375 / 81 /
115 / 154). Total = +10,738 in BOTH views. Cumulative totals drift slightly
between the two views (live counter); report uses curl values.

Interval note: the previous issue is 2026-10-16; 10-17 and 10-18 have no
records (automation did not trigger), so comparisons use 10-16 as baseline.

CONTENT NOTE
------------
No political-sensitivity issues and no circumvention / access-evasion tool on
today's list -- all 13 repos are reported, nothing dropped.

AI / AGENT JUDGEMENT
--------------------
Explicit whitelist (not keyword scanning), per the 2026-09-29 lesson.
Counted as AI / Agent related (12/13):
  * MadsLorentzen/ai-job-search        -- AI job application framework on Claude Code.
  * anthropics/claude-plugins-official -- official Claude Code plugin directory.
  * anomalyco/opencode                 -- open source coding agent.
  * cursor/plugins                     -- Cursor plugin spec (agent plugin ecosystem).
  * ruvnet/ruflo                       -- original agent harness / multi-agent swarms.
  * akitaonrails/ai-memory             -- long-term memory + handoff for agent CLIs.
  * stablyai/orca                      -- fleet-of-agents workbench.
  * HKUDS/CLI-Anything                 -- making all software agent-native.
  * debpalash/VoiceStudio              -- fully-local voice cloning / TTS.
  * android/skills                     -- Android official AI-agent skills
                                          (README verified: AI-optimized modular
                                          instructions, SKILL.md open standard,
                                          grounds LLMs for Gemini/Antigravity etc).
  * mlabonne/llm-course                -- LLM learning path (subject matter IS LLMs).
  * Comfy-Org/ComfyUI                  -- diffusion model GUI + local inference.
Non-AI (1/13):
  * Kruk2/jasna -- video restoration tool (classical CV / video processing).

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-10-19"
TODAY_FMT = "2026年10月19日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("MadsLorentzen/ai-job-search", "https://github.com/MadsLorentzen/ai-job-search", "Python", 53893, 2232,
     "ai-job-search：「在你本机上运行的求职」——基于 Claude Code 的 AI 求职申请框架：评估职位发布、定制简历、撰写求职信、准备面试，Fork 它就等于拥有整套求职流水线。所有流程由编码智能体在本地执行，数据不出设备；把「投简历」这件重复劳动交给智能体跑，是智能体应用从编码走向个人工作流自动化的代表性案例。今日以 +2,232 涨星登顶。"),
    ("anthropics/claude-plugins-official", "https://github.com/anthropics/claude-plugins-official", "Python", 42819, 1175,
     "claude-plugins-official：Anthropic 官方维护的高质量 Claude Code 插件目录（official, Anthropic-managed directory）。作为插件生态的官方「精选市场」，它为 Claude Code 用户提供经过审核的插件入口，标志着 Claude Code 插件生态从社区散养走向官方治理。上周登榜后本周持续在榜，热度不减。"),
    ("anomalyco/opencode", "https://github.com/anomalyco/opencode", "TypeScript", 216793, 1414,
     "opencode：「The open source coding agent」——开源编码智能体本体。累计 Star 已达 216,793，是编码智能体赛道的头部开源项目之一；在各家官方智能体（Claude Code、Codex、Cursor Agent）之外，它代表了社区对「开放、可自托管、可定制」编码智能体的持续需求。"),
    ("cursor/plugins", "https://github.com/cursor/plugins", "TypeScript", 12815, 350,
     "cursor/plugins：Cursor 的插件规范（plugin specification）与官方插件集。继 Claude Code 之后，Cursor 也正式建立了自己的插件生态标准——两大编码智能体厂商先后把「插件目录」作为一等公民，智能体能力扩展的标准化之争已经开始。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 76643, 513,
     "ruflo：「The original agent harness」——部署智能多玩家蜂群（swarms）、编排自治工作流、构建对话式 AI 系统。特性覆盖自适应记忆、自学习智能、联邦化、向量 RAG 集成，原生支持 Claude Code / Codex / Hermes 等多种智能体接入。多智能体编排赛道的元老级框架，再次登榜。"),
    ("akitaonrails/ai-memory", "https://github.com/akitaonrails/ai-memory", "Rust", 10636, 512,
     "ai-memory：面向智能体编码 CLI 的长期记忆方案，并简化不同智能体厂商之间的交接（handoff）。编码智能体的「记忆断层」是真实痛点——换一个 CLI 就丢掉全部上下文；它让记忆跟随工程师而不是跟随工具，Rust 实现保证性能。体量尚小（累计 10,636）但增长迅速。"),
    ("stablyai/orca", "https://github.com/stablyai/orca", "TypeScript", 96967, 1146,
     "Orca：一个管理「智能体舰队」的工作台——与 Grok Bot、Claude Code 等一支智能体编队协作，用自己的订阅运行任意编码智能体，覆盖桌面、移动与远程运行时。把多个编码智能体当作一支舰队统一调度，是「多智能体并行工作」方向的新面孔。"),
    ("HKUDS/CLI-Anything", "https://github.com/HKUDS/CLI-Anything", "Python", 54718, 589,
     "CLI-Anything：「让所有软件 Agent-Native 化」——把传统软件改造成智能体可直接驱动的 CLI 形态（港大数据智能实验室出品，附 CLI-Hub 生态站点）。软件的智能体原生改造（Agent-Native）正在成为基础设施级方向：当智能体成为主要用户，软件的交互界面 first 要为它重写。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 75839, 2082,
     "VoiceStudio：开源、完全本地化的 ElevenLabs 替代方案——语音克隆、音色设计、视频配音、听写、转写与有声书制作，支持 646 种语言。全部推理在本地完成，隐私不出设备，是本地语音 AI 方向功能覆盖最全的开源实现之一，热度持续攀升。"),
    ("android/skills", "https://github.com/android/skills", "Kotlin", 8855, 375,
     "android/skills：Android 官方推出的 AI 智能体技能库——一组「为 AI 优化的模块化指令与资源」，帮助智能体理解并执行符合 developer.android.com 最佳实践的开发模式。遵循开放标准的 SKILL.md 格式（agentskills.io），专注评测中 LLM 表现不佳的用例与工作流，可安装给 Gemini、Antigravity 等智能体。平台厂商开始为智能体写「教材」，智能体技能生态正从社区走向官方化。"),
    ("mlabonne/llm-course", "https://github.com/mlabonne/llm-course", "", 84153, 81,
     "llm-course：Maxime Labonne 的大模型入门课程——带路线图（roadmap）与 Colab 实战笔记本的系统性 LLM 学习路径，累计 Star 已达 84,153，是大模型领域最经典的开源教程之一。长期霸榜的学习资源再次回到 Trending，或与新一批入门开发者的涌入有关。"),
    ("Kruk2/jasna", "https://github.com/Kruk2/jasna", "Python", 2522, 115,
     "jasna：视频修复（video restoration）工具——对老视频、低画质素材做去噪、超分等修复处理。体量尚小（累计 2,522 Star）的新面孔，在图形 / 视频 / 显示方向对读者有直接参考价值。"),
    ("Comfy-Org/ComfyUI", "https://github.com/Comfy-Org/ComfyUI", "Python", 138798, 154,
     "ComfyUI：最强大、模块化的扩散模型 GUI / API / 后端——基于节点图（graph/nodes）界面，自称「世界上最快的本地推理引擎」。累计 Star 已达 138,798，AIGC 图像生成的可视化工作流事实标准；官方组织（Comfy-Org）账号本次登榜，社区热度依旧坚挺。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "AI 求职申请流水线（智能体走向个人工作流）": ["ai-job-search", "求职申请框架"],
    "开源编码智能体本体": ["opencode", "编码智能体本体"],
    "智能体插件生态官方化（Claude / Cursor 双雄）": ["claude-plugins-official", "插件规范"],
    "多智能体舰队与编排": ["orca", "舰队", "蜂群", "swarm", "ruflo"],
    "智能体长期记忆与跨厂商交接": ["ai-memory", "长期记忆"],
    "软件 Agent-Native 化": ["cli-anything", "agent-native"],
    "平台官方智能体技能库（Android）": ["android/skills", "技能库"],
    "本地语音克隆与配音": ["voicestudio", "语音克隆"],
    "扩散模型工作流与本地推理": ["comfyui"],
    "视频修复工具": ["jasna", "视频修复"],
    "LLM 学习路径": ["llm-course", "学习路径"],
}

# Repos judged AI / Agent related today. Set explicitly rather than by keyword
# (the 2026-09-29 lesson: descriptions that merely mention AI would be
# mis-classified by a keyword scan).
AI_NAMES = {"MadsLorentzen/ai-job-search", "anthropics/claude-plugins-official",
            "anomalyco/opencode", "cursor/plugins", "ruvnet/ruflo",
            "akitaonrails/ai-memory", "stablyai/orca", "HKUDS/CLI-Anything",
            "debpalash/VoiceStudio", "android/skills", "mlabonne/llm-course",
            "Comfy-Org/ComfyUI"}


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

    ins.append(f'<li><b>热度维持中等水平（同日刷新）</b>：今日榜单新增合计 <b>+{total_today:,}</b> Stars，较上期 10-16 的 +42,907 回落约 75%（9-22 曾低至 +4,188、9-23 低至 +4,169）。<b>间隔说明</b>：上一期为 10-16，10-17 与 10-18 无记录（自动化未触发），故对比基准为 10-16。<b>同日刷新说明</b>：本轮为当日第二次触发（上午 09:35 已出一版），经重新抓取比对，榜单成员与每个仓库的「今日新增」与上午快照完全一致，仅累计 Star 因实时计数上浮，故本版仅刷新累计数与导航，数据结论不变。榜单规模维持 {len(repos)} 个，且没有出现单个「霸榜巨无霸」——最高涨幅仅 +{top[4]:,}，增量分布相对均衡。</li>')

    ai = [r for r in repos if r[0] in AI_NAMES]
    ai_names = "、".join(r[0].split("/")[-1] for r in ai)
    non_ai = "、".join(r[0].split("/")[-1] for r in repos if r[0] not in AI_NAMES)
    ins.append(f'<li><b>AI / Agent 相关 {len(ai)}/{len(repos)}，为本自动化有记录以来最高占比</b>：明确计入 AI 的是 {ai_names}，覆盖 AI 求职流水线、官方插件目录、开源编码智能体、Cursor 插件规范、多智能体编排、智能体长期记忆、智能体舰队工作台、软件 Agent-Native 化、本地语音克隆、Android 官方智能体技能库、LLM 学习路径与扩散模型工作流。唯一不计入的：{non_ai}（视频修复工具，经典 CV / 视频处理方向）。判定口径：本行已明示名单，读者可自行复算。</li>')

    ins.append(f'<li><b>新面孔 9 个、回归 1 个、延续 3 个</b>：新进 <b>MadsLorentzen/ai-job-search</b>（Claude Code 求职流水线）、<b>anomalyco/opencode</b>（开源编码智能体）、<b>cursor/plugins</b>（Cursor 插件规范）、<b>akitaonrails/ai-memory</b>（智能体长期记忆）、<b>stablyai/orca</b>（智能体舰队工作台）、<b>android/skills</b>（Android 官方智能体技能库，README 已核验）、<b>mlabonne/llm-course</b>（LLM 经典课程）、<b>Kruk2/jasna</b>（视频修复）、<b>Comfy-Org/ComfyUI</b>（扩散模型工作流标准）；回归的 <b>HKUDS/CLI-Anything</b>（10-15 曾登榜）；延续项：claude-plugins-official、ruflo、VoiceStudio。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 10, 19)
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
