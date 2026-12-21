#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-09-15.

Data fetched from https://github.com/trending via WebFetch (direct egress to
github.com is blocked in the sandbox). Three independent WebFetch passes
(detailed / tail-focused / head-tail confirm) all returned an identical,
consistent set of 20 repos; numbers cross-validated. No politically-sensitive
repos present.
Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-09-15"
TODAY_FMT = "2026年09月15日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("JustVugg/colibri", "https://github.com/JustVugg/colibri", "C", 32076, 2173,
     "在你已有的硬件上运行前沿 MoE 模型——纯 C、零依赖、专家层从磁盘流式加载，引擎极小、模型极大。"),
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 25724, 1571,
     "阿里巴巴开源、经大规模实战验证的高效代码审查工具：确定性流水线 + LLM Agent 混合架构，行级精准评论，内置多语言规则集（NPE、线程安全、XSS、SQL 注入），兼容 OpenAI 与 Anthropic。"),
    ("multimodal-art-projection/YuE", "https://github.com/multimodal-art-projection/YuE", "Python", 8336, 559,
     "YuE2：前沿音乐生成，具备符号化规划、零样本翻唱与智能体式音乐编辑能力。"),
    ("debpalash/VoiceStudio", "https://github.com/debpalash/VoiceStudio", "Python", 29192, 2776,
     "开源、完全本地运行的 ElevenLabs 替代方案——支持 646 种语言的语音克隆、声音设计、视频配音、听写、转录与有声书制作。"),
    ("666ghj/MiroFish", "https://github.com/666ghj/MiroFish", "Python", 73146, 560,
     "简洁通用的群体智能引擎，预测万物（A Simple and Universal Swarm Intelligence Engine, Predicting Anything）。"),
    ("Panniantong/Agent-Reach", "https://github.com/Panniantong/Agent-Reach", "Python", 81251, 651,
     "为你的 AI 智能体装上「看见全网」的眼睛：一条 CLI、零 API 费用即可读取并搜索 Twitter、Reddit、YouTube、GitHub、B 站、小红书等。"),
    ("asgeirtj/system_prompts_leaks", "https://github.com/asgeirtj/system_prompts_leaks", "JavaScript", 66759, 764,
     "汇总并定期更新的各厂商系统提示词：Anthropic（Claude Fable 5.1、Opus 5、Claude Design、Claude Code）、OpenAI（GPT-6-Astra、Codex）、Google（Gemini）、xAI（Grok、Cursor、Kimi 等）。"),
    ("rlaope/oh-my-hermes", "https://github.com/rlaope/oh-my-hermes", "Python", 2040, 77,
     "Hermes Agent 的一体化插件：编码智能体、长期记忆系统与模型优化的工作流包。"),
    ("localsend/localsend", "https://github.com/localsend/localsend", "Dart", 91321, 251,
     "开源、跨平台的 AirDrop 替代方案，在设备间轻松互传文件。"),
    ("dani-garcia/vaultwarden", "https://github.com/dani-garcia/vaultwarden", "Rust", 67526, 115,
     "用 Rust 编写的非官方 Bitwarden 兼容服务器（前身 bitwarden_rs）。"),
    ("TauricResearch/TradingAgents", "https://github.com/TauricResearch/TradingAgents", "Python", 106124, 745,
     "TradingAgents：基于多智能体 LLM 的金融交易框架。"),
    ("ruvnet/RuView", "https://github.com/ruvnet/RuView", "Rust", 93838, 383,
     "RuView 把普通 WiFi 信号实时转化为空间智能、生命体征监测与存在检测——全程无需一帧视频画面。"),
    ("tech-leads-club/agent-skills", "https://github.com/tech-leads-club/agent-skills", "TypeScript", 6057, 512,
     "面向专业 AI 编码智能体的安全、经校验的技能注册表，可扩展 Antigravity、Claude Code、Cursor、Copilot 等。"),
    ("OpenBMB/VoxCPM", "https://github.com/OpenBMB/VoxCPM", "Python", 37366, 216,
     "VoxCPM2：无需分词器的多语种语音生成 TTS、创意声音设计与逼真语音克隆。"),
    ("huggingface/transformers", "https://github.com/huggingface/transformers", "Python", 165971, 536,
     "🤗 Transformers：覆盖文本、视觉、音频与多模态的最先进机器学习模型定义框架，支持推理与训练。"),
    ("ever-co/ever-gauzy", "https://github.com/ever-co/ever-gauzy", "TypeScript", 5980, 1130,
     "Ever® Gauzy™ 开源商业管理平台，集 ERP/CRM/HRM/ATS/PM 于一体。"),
    ("Crosstalk-Solutions/project-nomad", "https://github.com/Crosstalk-Solutions/project-nomad", "TypeScript", 36906, 40,
     "Project NOMAD 是离线优先的知识与教育服务器：维基百科、数千本书籍、课程、地图与可选的本地 AI，全部运行在你自己的硬件上，无需联网。"),
    ("reconurge/flowsint", "https://github.com/reconurge/flowsint", "TypeScript", 8340, 280,
     "面向网络安全分析师与调查人员的现代可视化、灵活、可扩展的图式调查平台。"),
    ("peetzweg/opendisplay", "https://github.com/peetzweg/opendisplay", "Swift", 3570, 229,
     "免费开源的 Sidecar/Duet 替代方案——通过 USB 或 WiFi 把 iPhone/iPad 当作 Mac 的真正第二屏，低延迟 H.264、Retina HiDPI、支持触摸输入。"),
    ("SnailSploit/Claude-Red", "https://github.com/SnailSploit/Claude-Red", "Python", 4729, 579,
     "claude-red 是面向 Claude skills 系统的进攻性安全技能库，每个技能都是结构化 SKILL.md，注入专家级攻防方法论（从 SQLi 到 shellcode、EDR 绕过到漏洞利用开发）。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "本地硬件 MoE 模型推理": ["colibri", "moe", "纯 c", "硬件", "moE"],
    "AI 代码审查工具": ["open-code-review", "code review", "代码审查", "llm agent"],
    "前沿音乐生成": ["yue", "music generation", "音乐生成", "music editing"],
    "本地语音 / 配音工作室": ["voicestudio", "voice cloning", "语音克隆", "配音", "elevenlabs"],
    "群体智能预测引擎": ["mirofish", "swarm intelligence", "群体智能", "预测"],
    "AI 智能体全网访问": ["agent-reach", "agent", "智能体", "看见全网", "internet"],
    "系统提示词泄露存档": ["system_prompts_leaks", "system prompts", "系统提示词", "leaks"],
    "智能体编码插件 / 记忆": ["oh-my-hermes", "hermes", "记忆", "agent"],
    "多智能体 LLM 交易框架": ["tradingagents", "trading", "交易", "multi-agent", "多智能体"],
    "WiFi 空间智能监测": ["ruview", "wifi", "空间智能", "监测", "生命体征"],
    "AI 编码技能注册表": ["agent-skills", "skill registry", "技能注册表", "coding agents"],
    "多语种 TTS 语音克隆": ["voxcpm", "tts", "语音生成", "声音设计", "克隆"],
    "ML 模型框架": ["transformers", "machine learning", "模型框架"],
    "离线优先知识服务器": ["project-nomad", "离线", "knowledge", "知识", "local ai"],
    "进攻性安全技能库": ["claude-red", "offensive security", "进攻性安全", "skills"],
}

# Stricter AI matcher: latin keywords require ASCII-letter boundaries;
# CJK keywords stay as plain substring checks (consistent with v32/v39-v59).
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
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖本地 MoE 模型推理、AI 代码审查、前沿音乐生成、本地语音工作室、群体智能预测、智能体全网访问、多智能体交易、WiFi 空间智能、多语种 TTS、离线知识服务器、进攻性安全技能等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 9, 15)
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
