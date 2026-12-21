#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-04.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox: SSL handshake timeout on all urllib
retries). Two independent WebFetch calls returned an identical, consistent set
of 16 repos (WebFetch output truncation caps the list near ~16, consistent with
prior runs). Reuses the polished light/dark HTML + MD + index generation engine
from gen_today_v26 by overriding its module globals.
"""

import glob
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-04"
TODAY_FMT = "2026年08月04日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("zhaoxuya520/reverse-skill", "https://github.com/zhaoxuya520/reverse-skill", "PowerShell", 15789, 2446,
     "逆向工程 / 授权渗透测试 / 安全研究技能路由包：AI 自动路由 + 按需自举工具链 + 自动进化经验库，支持 Claude Code、Kiro、Cursor、Cline 等编码 AI 客户端。"),
    ("microsoft/AI-For-Beginners", "https://github.com/microsoft/AI-For-Beginners", "Jupyter Notebook", 60742, 1902,
     "微软官方 AI 入门课程：12 周 24 节课，人人都能学的人工智能公开课。"),
    ("firecrawl/pdf-inspector", "https://github.com/firecrawl/pdf-inspector", "Rust", 8243, 1699,
     "Firecrawl 出品的高性能 Rust PDF 库：智能检测扫描件与文本型 PDF，自动分类与文本提取，支撑智能路由决策。"),
    ("Panniantong/Agent-Reach", "https://github.com/Panniantong/Agent-Reach", "Python", 65715, 1057,
     "给你的 AI 智能体一双看遍全网的眼睛：一个 CLI 即可读取与搜索 Twitter、Reddit、YouTube、GitHub、B 站、小红书，零 API 费用。"),
    ("TencentCloud/TencentDB-Agent-Memory", "https://github.com/TencentCloud/TencentDB-Agent-Memory", "TypeScript", 12091, 1090,
     "腾讯云团队级 AI 智能体记忆中枢：把对话、文档与代码沉淀为对话记忆、技能、LLM-Wiki、代码图谱四类可复用记忆资产，跨智能体与框架进行治理、共享与装配。"),
    ("lyogavin/airllm", "https://github.com/lyogavin/airllm", "Jupyter Notebook", 27110, 1085,
     "AirLLM：仅用单张 4GB 显存的 GPU 即可完成 70B 大模型推理。"),
    ("usekaneo/kaneo", "https://github.com/usekaneo/kaneo", "TypeScript", 6862, 665,
     "🎯 只保留你需要的功能，为你所用而不是与你作对 —— 开源项目管理工具。"),
    ("microsoft/generative-ai-for-beginners", "https://github.com/microsoft/generative-ai-for-beginners", "Jupyter Notebook", 115553, 775,
     "21 节课，带你从零开始用生成式 AI 构建应用。"),
    ("esengine/DeepSeek-Reasonix", "https://github.com/esengine/DeepSeek-Reasonix", "Go", 29935, 883,
     "DeepSeek 原生的终端 AI 编码智能体，围绕前缀缓存（prefix-cache）稳定性设计，可长期常驻运行。"),
    ("iv-org/invidious", "https://github.com/iv-org/invidious", "Crystal", 22272, 402,
     "Invidious：YouTube 的开源替代前端，隐私优先、无广告无追踪。"),
    ("jamiepine/voicebox", "https://github.com/jamiepine/voicebox", "TypeScript", 48677, 412,
     "开源 AI 语音工作室：声音克隆、听写与创作。"),
    ("antirez/ds4", "https://github.com/antirez/ds4", "C", 20363, 384,
     "Redis 作者 antirez 出品：DeepSeek 4 Flash 与 PRO 的本地大模型推理引擎，支持 Metal、CUDA 与 ROCm。"),
    ("Alishahryar1/free-claude-code", "https://github.com/Alishahryar1/free-claude-code", "Python", 44047, 278,
     "像 OpenClaw 一样，在终端、App、IDE 或手机上免费使用 Claude Code、Codex 与 Pi（支持语音）。"),
    ("donnemartin/system-design-primer", "https://github.com/donnemartin/system-design-primer", "Python", 360526, 237,
     "学习如何设计大规模系统，备战系统设计面试，内含 Anki 记忆卡片。"),
    ("shiyu-coder/Kronos", "https://github.com/shiyu-coder/Kronos", "Python", 35824, 200,
     "Kronos：面向金融市场语言的基础模型，为量化与金融 AI 提供统一表征。"),
    ("livekit/agents", "https://github.com/livekit/agents", "Python", 11986, 148,
     "构建实时语音 AI 智能体的框架 🤖🎙️📹。"),
]

# Today's data-driven insight categories.
CATS = {
    "安全逆向与渗透技能": ["逆向工程", "渗透测试", "安全研究"],
    "AI 入门与生成式 AI 课程": ["ai 入门", "生成式 ai", "12 周", "21 节课"],
    "大模型本地推理": ["大模型推理", "推理引擎", "70b", "4gb"],
    "智能体记忆与 AI 客户端整合": ["记忆中枢", "智能体", "claude code", "codex", "看遍全网"],
    "DeepSeek 本地生态": ["deepseek"],
    "金融基础模型": ["金融", "kronos"],
    "语音 AI 与实时智能体": ["语音", "voice", "实时"],
    "隐私优先开源前端": ["替代前端", "无广告", "invidious"],
    "开源项目管理": ["项目管理", "project management"],
    "系统设计自学": ["系统设计", "面试"],
    "PDF 智能处理": ["pdf"],
}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    max_cnt = max(lang_stats.values())
    top_langs = sorted([l for l, c in lang_stats.items() if c == max_cnt])
    top = repos[0]
    ins = [f'<li><b>{top[0]} 领跑今日榜单</b>：单日新增 <b>+{top[4]:,}</b> Stars，以「{top[2]}」项目强势登顶今天的热度榜。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:8])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:8])} 等）。</li>')

    ai = sorted([r for r in repos if base._ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），在 AI 教育、安全技能、本地推理、智能体记忆、语音智能体、金融基础模型等方向多点开花。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 4)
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
