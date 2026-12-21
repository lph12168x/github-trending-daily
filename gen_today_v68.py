#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-24.

Data source: https://github.com/trending.

HOW THE DATA WAS OBTAINED
-------------------------
2026-09-24 was a good egress day: the very FIRST route (plain DNS) worked.
curl rc=0, 645,588 bytes, document ends with </html> and contains exactly
17 `<article class="Box-row">` articles -> today's trending list really is
17 repos (not a truncation).

Freshness was explicitly verified this run (lesson from 2026-09-23): the old
trending_raw.html / trending.json were deleted BEFORE the fetch, and the
result was checked afterwards with `stat` -- mtime 12:31:10 vs wall clock
12:31:16, i.e. the file was unambiguously written by this run.

Cross-validation: two independent WebFetch passes (global view and
?since=daily) both returned the SAME 17 repos in the SAME order with
IDENTICAL "stars today" values on every single repo. No politically
sensitive repos.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-24"
TODAY_FMT = "2026年09月24日"

# (name, url, lang, total_stars, today_stars, desc_zh)
# Raw order below == order shown on github.com/trending today.
# The report itself is regenerated sorted by today's star gain.
REPOS = [
    ("anthropics/financial-services", "https://github.com/anthropics/financial-services", "Python", 37039, 664,
     "Claude for Financial Services：面向金融服务工作流的参考智能体、技能与数据连接器，覆盖投资银行、股票研究、私募股权与财富管理。同一份源码两种用法——装成 Claude Cowork 插件，或经 Claude Managed Agents API 部署到自有工作流引擎之上。"),
    ("google/ax", "https://github.com/google/ax", "Go", 9298, 1543,
     "Google 开源的智能体编排（agentic orchestration）运行时。"),
    ("davila7/claude-code-templates", "https://github.com/davila7/claude-code-templates", "Python", 31564, 389,
     "用于配置与监控 Claude Code 的命令行工具。"),
    ("BuilderIO/agent-native", "https://github.com/BuilderIO/agent-native", "TypeScript", 6619, 87,
     "用于构建智能体原生应用（agentic apps）的开发框架。"),
    ("obra/superpowers", "https://github.com/obra/superpowers", "Shell", 290783, 474,
     "一套真正管用的智能体技能框架与软件开发方法论。"),
    ("dream-num/univer", "https://github.com/dream-num/univer", "TypeScript", 16464, 1142,
     "面向 AI 智能体的「Office Harness」：把电子表格、文档、幻灯片、画布、关系表与 PDF 统一收敛到同一个运行时中。"),
    ("Open-Dev-Society/OpenStock", "https://github.com/Open-Dev-Society/OpenStock", "TypeScript", 18920, 344,
     "开源行情平台的替代方案：实时报价追踪、个性化提醒与公司深度洞察，完全开放、永久免费。"),
    ("agent-substrate/substrate", "https://github.com/agent-substrate/substrate", "Go", 3561, 558,
     "面向自主智能体的开源执行运行时（由 Google 生态贡献者主导，README 声明非 Google 官方支持产品）。为运行数百万个沙箱而生，密度达标准容器运行时的 10 倍；支持 microVM 与 gVisor 等多种沙箱、零信任内核与网络隔离，actor→worker 多路复用实现亚 500ms 恢复、每秒 500+ 次挂起/恢复，并复用 Kubernetes 做基础设施供给与 worker 生命周期管理。"),
    ("strands-agents/harness-sdk", "https://github.com/strands-agents/harness-sdk", "Python", 7929, 115,
     "用于构建智能体 harness（执行编排层）并端到端掌控它：面向生产级 AI 智能体的开源 SDK，支持 Python 与 TypeScript、任意模型、任意云。"),
    ("HKUDS/CLI-Anything", "https://github.com/HKUDS/CLI-Anything", "Python", 50010, 57,
     "CLI-Anything：让所有软件都变成智能体原生（Agent-Native）。配套 CLI-Hub 工具目录。"),
    ("superdesigndev/treg", "https://github.com/superdesigndev/treg", "Python", 2794, 506,
     "面向智能体工具的「OpenRouter」：把各类 agent 工具聚合起来统一调度与路由。"),
    ("pbakaus/impeccable", "https://github.com/pbakaus/impeccable", "JavaScript", 70439, 304,
     "一套设计语言，让 AI harness 在设计任务上表现更好。"),
    ("mvt-project/mvt", "https://github.com/mvt-project/mvt", "Python", 14515, 543,
     "Mobile Verification Toolkit：移动设备取证工具包，用于检测手机是否已被入侵或被监听的迹象。"),
    ("DeusData/codebase-memory-mcp", "https://github.com/DeusData/codebase-memory-mcp", "C", 44652, 190,
     "高性能代码智能 MCP 服务器：把代码库索引成持久化知识图谱，毫秒级完成整仓索引、支持 158 种语言、亚毫秒查询、Token 消耗减少 99%。单一静态二进制、零依赖。"),
    ("harry7557558/spirula-studio", "https://github.com/harry7557558/spirula-studio", "C++", 781, 69,
     "跨厂商 3D 高斯泼溅（Gaussian Splatting）训练器：视频 → 泼溅 → 网格，支持 Vulkan 与 CUDA。"),
    ("browser-use/video-use", "https://github.com/browser-use/video-use", "Python", 26588, 746,
     "用编码智能体（coding agents）来剪辑视频。"),
    ("TNT-Likely/PanWatch", "https://github.com/TNT-Likely/PanWatch", "Python", 1604, 95,
     "盯盘侠 PanWatch：自托管 AI 盯盘助手，集成 TradingAgents 多智能体投资决策，支持 A股 / 港股 / 美股实时监控、持仓管理、智能分析与全渠道推送。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "智能体运行时与沙箱基础设施": ["substrate", "执行运行时", "编排"],
    "智能体 Harness 与技能框架": ["harness-sdk", "superpowers", "技能框架"],
    "AI 编码智能体工具链": ["claude-code-templates", "cli-anything", "命令行工具"],
    "Office 文档智能体运行时": ["univer", "office harness"],
    "智能体原生应用与工具路由": ["agent-native", "treg", "openrouter"],
    "代码知识图谱 / MCP 服务": ["codebase-memory-mcp", "知识图谱"],
    "AI 视频剪辑": ["video-use", "剪辑视频"],
    "金融与投资智能体": ["financial-services", "panwatch", "盯盘"],
    "3D 图形重建与神经渲染": ["spirula", "泼溅"],
    "非 AI 项目": ["openstock", "mvt", "取证", "spirula"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks. "agentic" is kept so
# google/ax is counted, while mvt / OpenStock / spirula-studio are excluded.
_LATIN_KW = ["ai", "agent", "agentic", "llm", "gpt", "claude", "codex",
             "machine learning", "mcp", "skill", "skills", "rag", "model",
             "voice", "research", "decompiler", "generative ui"]
_CJK_KW = ["智能体", "大模型", "模型", "智能", "语音"]


def _ai_match(r):
    hay = (r[5] or "").lower() + " " + r[0].lower()
    if any(k in hay for k in _CJK_KW):
        return True
    return any(re.search(r"(?<![a-z])" + re.escape(k) + r"(?![a-z])", hay)
               for k in _LATIN_KW)


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    max_cnt = max(lang_stats.values())
    top_langs = sorted([l for l, c in lang_stats.items() if c == max_cnt])
    top = repos[0]
    rank1 = REPOS[0]
    if top[0] == rank1[0]:
        ins = [f'<li><b>{top[0]} 今日涨星最快、同时位居榜单首位</b>：单日新增 <b>+{top[4]:,}</b> Stars，为本轮涨幅冠军。</li>']
    else:
        ins = [f'<li><b>{top[0]} 今日涨星最快</b>：单日新增 <b>+{top[4]:,}</b> Stars，是榜单上唯一突破一千的项目；GitHub 原始榜单首位为 {rank1[0]}（+{rank1[4]:,}）。注意 GitHub 的榜单排序并非按当日涨幅，本报告统一按「今日新增 Star」重新排序。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:10])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:10])} 等），是今日绝对主力。</li>')

    runner = repos[1]
    ins.append(f'<li><b>涨势第二、三名</b>：{runner[0]}（+{runner[4]:,}）与 {repos[2][0]}（+{repos[2][4]:,}）紧随其后，与涨星冠军共同构成今日第一梯队。</li>')

    ai = sorted([r for r in repos if _ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态继续统治榜单</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖智能体执行运行时与沙箱基础设施、智能体编排运行时、智能体 Harness 与技能框架、Office 文档智能体运行时、AI 编码智能体工具链、代码知识图谱 / MCP 服务、AI 视频剪辑、金融投资智能体等方向；非 AI 项目仅有开源行情平台 OpenStock、移动取证工具 mvt 与 3D 高斯泼溅训练器 spirula-studio。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 24)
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

    print("\nPushing to GitHub...")
    base.git_push([html_path, md_path, "index.html"])
    print("\nDone! Published at: https://github.com/lph12168x/GitHub-Trending-Daily")
