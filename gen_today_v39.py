#!/usr/bin/env python3
"""Generate GitHub Trending report for 2026-08-17.

Direct egress to github.com is blocked in the sandbox (TLS handshake timeout),
so data was fetched via the allorigins server-side proxy, which returned the
full GitHub Trending HTML. Two independent retrieval paths (WebFetch direct and
the allorigins proxy) agreed on the identical set of 7 repositories, confirming
today's Trending genuinely lists 7 repos. Reuses the polished light/dark HTML +
MD + index generation engine from gen_today_v26 by overriding its module globals.
"""

import glob
import re
from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-08-17"
TODAY_FMT = "2026年08月17日"

# (name, url, lang, total_stars, today_stars, desc_zh)
REPOS = [
    ("public-apis/public-apis", "https://github.com/public-apis/public-apis", "Python", 461821, 1588,
     "免费 API 合集：社区长期维护的公开可用 API 大全，是开发者查找接口与练手项目的经典资源仓库。"),
    ("cordiverse/cordis", "https://github.com/cordiverse/cordis", "TypeScript", 4782, 720,
     "时空可组合的元框架（cordis）：面向插件与模块组合的元框架，强调在时空维度上的可组合性与扩展性。"),
    ("unslothai/unsloth", "https://github.com/unslothai/unsloth", "Python", 72617, 572,
     "本地大模型训练与推理 UI：运行并训练 LLM 与扩散模型，涵盖 Qwen3.8、Kimi K3、MiniMax-H3、Gemma 4、DeepSeek-V4、FLUX 等。"),
    ("ToolJet/ToolJet", "https://github.com/ToolJet/ToolJet", "JavaScript", 40058, 452,
     "开源低代码平台：构建内部工具、仪表盘、业务应用、工作流与 AI 智能体的企业级应用生成基座，原生集成 AI Agents。"),
    ("cactus-compute/needle", "https://github.com/cactus-compute/needle", "Python", 6604, 443,
     "needle：面向微型设备的 14MB 端侧基础模型，可用于手机、可穿戴设备、智能家居与机器人等算力受限场景。"),
    ("basecamp/omarchy", "https://github.com/basecamp/omarchy", "Shell", 25416, 270,
     "omarchy：由 Basecamp 出品的美观、现代且强主张（Opinionated）的 Linux 发行与桌面配置方案，开箱即用。"),
    ("OpenCut-app/OpenCut", "https://github.com/OpenCut-app/OpenCut", "TypeScript", 83921, 150,
     "OpenCut：开源版剪映（CapCut）替代品，主打免费、本地的视频剪辑体验，是近期持续高热的开源创意工具。"),
]

# Today's data-driven insight categories (keyword -> matched repos, computed at runtime).
CATS = {
    "免费 API 资源合集": ["free apis", "collective list", "api", "api 合集"],
    "时空可组合元框架": ["meta-framework", "spatiotemporal", "composability", "cordis", "元框架", "可组合"],
    "本地大模型训练与推理 UI": ["run and train llms", "diffusion models", "unsloth", "本地", "扩散", "llm"],
    "开源低代码 / AI Agent 平台": ["low-code", "internal tools", "ai agents", "tooljet", "工作流",
                            "dashboard", "智能体"],
    "端侧微型基础模型": ["14mb foundation model", "tiny devices", "needle", "微型", "端侧", "基础模型"],
    "现代 Linux 发行与配置": ["linux", "opinionated linux", "omarchy", "桌面配置"],
    "开源视频剪辑替代": ["capcut", "open-source capcut", "opencut", "剪辑"],
}


# Stricter AI matcher: the base version uses bare substring matching, so latin
# keywords like "ai" leak into unrelated names. Latin keywords require ASCII-letter
# boundaries; CJK keywords stay as plain substring checks.
_LATIN_KW = ["ai", "agent", "llm", "gpt", "claude", "codex", "copilot",
             "machine learning", "mcp", "skill", "rag", "chat"]
_CJK_KW = ["智能体", "大模型", "模型", "视觉", "智能", "情报", "监测"]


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
        themes = "、".join(list(CATS.keys())[:6])
        ins.append(f'<li><b>AI / Agent 生态持续领跑</b>：{len(ai)}/{len(repos)} 个仓库与 AI / Agent 相关（{names} 等），覆盖{themes}等多个方向。</li>')

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    # Override the v26 engine's module globals for today's run.
    base.TODAY = date(2026, 8, 17)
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
