#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-14.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Two independent WebFetch passes
(detailed / tail-focused) both returned an identical, consistent set of 19
repos; numbers cross-validated (format: language | total_stars | forks | ...
"XXX stars today"). No politically-sensitive repos present.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-14"
TODAY_FMT = "2026年09月14日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("JustVugg/colibri", "https://github.com/JustVugg/colibri", "C", 29842, 868,
     "在你已有的硬件上运行前沿 MoE 模型——纯 C、零依赖、专家层从磁盘流式加载，引擎极小、模型极大。"),
    ("ever-co/ever-gauzy", "https://github.com/ever-co/ever-gauzy", "TypeScript", 5084, 191,
     "Ever® Gauzy™ 开源商业管理平台，集 ERP/CRM/HRM/ATS/PM 于一体。"),
    ("bilawalsidhu/gods-eye-view", "https://github.com/bilawalsidhu/gods-eye-view", "JavaScript", 31914, 2680,
     "浏览器里的间谍卫星模拟器，但数据是真实的：在写实 3D 地球上呈现开源空间情报。"),
    ("tech-leads-club/agent-skills", "https://github.com/tech-leads-club/agent-skills", "TypeScript", 5658, 265,
     "面向专业 AI 编码智能体的安全、经校验的技能注册表，可扩展 Antigravity、Claude Code、Cursor、Copilot 等。"),
    ("melgarafael/DeskcommCRM", "https://github.com/melgarafael/DeskcommCRM", "TypeScript", 2194, 432,
     "开源 AI 销售操作系统——自托管 CRM，内置原生 AI 智能体与 WhatsApp（WAHA）；MCP 就绪、多租户、合规（LGPD），是 Kommo/Octadesk/Intercom 的开源替代。"),
    ("calesthio/OpenMontage", "https://github.com/calesthio/OpenMontage", "Python", 58443, 380,
     "全球首个开源智能体视频生产系统：12 条生产流水线、100+ 工具、700+ 智能体技能与生产知识文件，把 AI 编码助手变成完整视频制片厂。"),
    ("asgeirtj/system_prompts_leaks", "https://github.com/asgeirtj/system_prompts_leaks", "JavaScript", 66034, 706,
     "汇总并定期更新的各厂商系统提示词：Anthropic（Claude Fable 5.1、Opus 5、Claude Design、Claude Code）、OpenAI（GPT-6-Astra、Codex）、Google（Gemini）、xAI（Grok、Cursor、Kimi 等）。"),
    ("vxcontrol/pentagi", "https://github.com/vxcontrol/pentagi", "Go", 23978, 590,
     "全自主 AI 智能体系统，可执行复杂的渗透测试任务。"),
    ("multimodal-art-projection/YuE", "https://github.com/multimodal-art-projection/YuE", "Python", 7751, 487,
     "YuE2：前沿音乐生成，具备符号化规划、零样本翻唱与智能体式音乐编辑能力。"),
    ("yuliskov/SmartTube", "https://github.com/yuliskov/SmartTube", "Java", 33452, 233,
     "在 Android TV 上按自己的规则浏览媒体内容（去广告增强版 YouTube 客户端）。"),
    ("alphaXiv/OpenResearch", "https://github.com/alphaXiv/OpenResearch", "Rust", 2070, 289,
     "用任意模型并行运行多个研究智能体。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 26850, 2632,
     "开源、完全本地运行的 ElevenLabs 替代方案——支持 646 种语言的语音克隆、声音设计、视频配音、听写、转录与有声书制作。"),
    ("SnailSploit/Claude-Red", "https://github.com/SnailSploit/Claude-Red", "Python", 4146, 506,
     "claude-red 是面向 Claude skills 系统的进攻性安全技能库，每个技能都是结构化 SKILL.md，注入专家级攻防方法论（从 SQLi 到 shellcode、EDR 绕过到漏洞利用开发）。"),
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 23525, 443,
     "阿里巴巴开源、经大规模实战验证的高效代码审查工具：确定性流水线 + LLM Agent 混合架构，行级精准评论，内置多语言规则集（NPE、线程安全、XSS、SQL 注入），兼容 OpenAI 与 Anthropic。"),
    ("jihe520/MathModelAgent", "https://github.com/jihe520/MathModelAgent", "Python", 5352, 408,
     "专为数学建模设计的 Agent & skills，自动完成数学建模并生成一份可直接提交的完整论文。"),
    ("tonhowtf/omniget", "https://github.com/tonhowtf/omniget", "Rust", 11669, 507,
     "下载 Udemy、Hotmart 课程，YouTube 视频、音乐与书籍——覆盖 1,800+ 站点、无需终端的免费开源桌面应用（Windows/macOS/Linux），内置课程播放器、PDF/EPUB 阅读器与音乐库，由 yt-dlp 驱动。"),
    ("jiji262/douyin-downloader", "https://github.com/jiji262/douyin-downloader", "Python", 11363, 452,
     "实用的抖音下载工具，支持单条与主页批量下载，带进度显示、重试、SQLite 去重与浏览器兜底；去水印，支持视频、图集、合集、音乐原声。"),
    ("Swordfish90/cool-retro-term", "https://github.com/Swordfish90/cool-retro-term", "QML", 26228, 57,
     "一款精致复古的终端模拟器，模拟老式阴极射线管（CRT）显示效果。"),
    ("huggingface/transformers", "https://github.com/huggingface/transformers", "Python", 165525, 152,
     "🤗 Transformers：覆盖文本、视觉、音频与多模态的最先进机器学习模型定义框架，支持推理与训练。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "本地硬件 MoE 模型推理": ["colibri", "moe", "纯 c", "硬件", "moE"],
    "开源 ERP/CRM 商业平台": ["ever-gauzy", "erp", "crm", "deskcommcrm", "销售", "sales os"],
    "浏览器间谍卫星 / 空间情报": ["gods-eye-view", "spy satellite", "spatial intelligence", "空间情报"],
    "AI 编码智能体技能注册表": ["agent-skills", "skill registry", "技能注册表", "coding agents"],
    "智能体视频生产系统": ["openmontage", "agentic video", "视频生产", "video production"],
    "系统提示词泄露存档": ["system_prompts_leaks", "system prompts", "系统提示词", "leaks"],
    "全自主渗透测试智能体": ["pentagi", "penetration testing", "渗透测试", "autonomous ai agents"],
    "前沿音乐生成": ["yue", "music generation", "音乐生成", "music editing"],
    "Android TV 媒体客户端": ["smarttube", "android tv", "媒体内容"],
    "并行研究智能体": ["openresearch", "research agents", "研究智能体", "parallel"],
    "本地语音 / 配音工作室": ["voicestudio", "voice cloning", "语音克隆", "配音", "elevenlabs"],
    "进攻性安全技能库": ["claude-red", "offensive security", "进攻性安全", "skills"],
    "AI 代码审查": ["open-code-review", "code review", "代码审查", "llm agent"],
    "数学建模智能体": ["mathmodelagent", "数学建模", "math modeling"],
    "多媒体下载器": ["omniget", "douyin-downloader", "下载", "downloader", "yt-dlp"],
    "复古终端模拟器": ["cool-retro-term", "terminal", "终端模拟器", "crt"],
    "ML 模型框架": ["transformers", "machine learning", "模型框架", "transformers"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v58).
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "machine learning", "mcp",
             "skill", "skills", "rag", "trading", "model", "voice", "music", "research"]
_CJK_KW = ["智能体", "大模型", "模型", "视觉", "智能", "情报", "监测", "强化学习", "语音", "音乐", "安全", "研究"]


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
    ins = [f'<li><b>{top[0]} 领跑今日榜单</b>：单日新增 <b>+{top[4]:,}</b> Stars，以「{top[2]}」项目强势登顶今天的热度榜。</li>']

    lang_repos = [r[0].split("/")[-1] for r in repos if r[2] in top_langs]
    if len(top_langs) > 1:
        ins.append(f'<li><b>多语言并驾齐驱</b>：{"、".join(top_langs)} 各占据 {max_cnt} 个 Trending 席位，并列第一（{"、".join(lang_repos[:8])} 等）。</li>')
    else:
        ins.append(f'<li><b>{top_langs[0]} 最为活跃</b>：占据 {max_cnt}/{len(repos)} 个 Trending 席位（{"、".join(lang_repos[:8])} 等）。</li>')

    ai = sorted([r for r in repos if _ai_match(r)], key=lambda r: (r[4], r[3]), reverse=True)
    if len(ai) >= 2:
        names = "、".join(r[0].split("/")[-1] for r in ai[:10])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖浏览器间谍卫星空间情报、本地 MoE 模型推理、智能体视频生产、系统提示词存档、全自主渗透测试、本地语音工作室、AI 代码审查、数学建模智能体、并行研究智能体等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.LANG_COLORS["QML"] = "#41CD52"
    base.TODAY = date(2026, 9, 14)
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
