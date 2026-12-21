"""Generate GitHub Trending report for 2026-12-10 (v125).

DATA SOURCE (verified this run)
-------------------------------
curl via plain DNS: rc=0, 560,346 chars / 560,510 bytes, complete document
ending in </html>, exactly 12 Box-row articles; raw file mtime
2026-12-10 13:18:27 CST while the run started 13:17:57 CST -> freshness
confirmed. WebFetch cross-check: SAME 12 repos, SAME display order, SAME
stars-today values (1598/601/344/1573/465/114/504/265/264/169/232/202),
summing to +6,331 in both views. WebFetch cumulative-star counts are
slightly stale; the raw HTML is authoritative.

CONTENT JUDGMENT
----------------
Relative to 12-09 (21 repos): 6 carry-overs, 6 new faces, 15 drop-offs.
No circumvention/VPN tool, no political sensitivity. "locally-uncensored"
is a local AI creation studio, not an access-circumvention tool, and is
included per the established rule. AI / Agent whitelist verified per
README: 10/12 (all six new entries checked this run). Non-AI 2: rancher,
elasticsearch.

Reuses the polished light/dark HTML + MD + index generation engine from
gen_today_v26 by overriding its module globals.
"""

from datetime import date

import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-10"
TODAY_FMT = "2026年12月10日"

# (name, url, lang, total_stars, today_stars, Chinese blurb)
# Written in descending order of today's stars; the engine also sorts.
REPOS = [
    ("magnitudedev/magnitude", "https://github.com/magnitudedev/magnitude", "Rust", 15159, 1598,
     "开源本地推理引擎，把模型切分到 GPU、内存与 SSD 上运行，让普通 Mac 与 PC 也能承载大模型，支持 Apple Silicon、NVIDIA、AMD、Intel 乃至纯 CPU；今日涨幅第一，同时也是 GitHub 原始榜单首位，累计 Star 15,159。"),
    ("hindsightai/hindsight", "https://github.com/hindsightai/hindsight", "Python", 68613, 1573,
     "会学习的智能体记忆系统，为 Agent 提供可持续积累、检索与演化的长期记忆层，并配套文档、集成示例与基准测试；今日涨幅第二，累计 Star 68,613，是新入榜即冲上第二的亮点项目。"),
    ("BitterSecurity/Decepticon", "https://github.com/BitterSecurity/Decepticon", "Python", 10125, 601,
     "面向红队安全评估的自主渗透测试智能体，把攻击链发现与验证交给 Agent 执行；今日涨幅第三，累计 Star 10,125，连续两日留在榜单。"),
    ("PurpleDoubleD/locally-uncensored", "https://github.com/PurpleDoubleD/locally-uncensored", "TypeScript", 6543, 504,
     "桌面端一站式本地 AI 工作室，把对话、图像与视频生成以及编码智能体整合进一个开源应用，支持 Windows 与 Linux，无需 Docker、终端或云端；今日涨幅第四，累计 Star 6,543，属典型低星高增项目。"),
    ("ruvnet/ruflo", "https://github.com/ruvnet/ruflo", "TypeScript", 83887, 465,
     "面向 AI 智能体的编排与运行框架：部署多智能体集群、协调自主工作流，内置自适应记忆、自学习、联邦与向量 RAG 集成，并原生对接 Claude Code、Codex、Hermes；今日涨幅第五，累计 Star 83,887，为今日最高星仓库。"),
    ("unslothai/unsloth", "https://github.com/unslothai/unsloth", "Python", 82957, 344,
     "本地运行与训练大模型及扩散模型的 UI，支持 GGUF、MLX、Qwen4、DeepSeek-V4.1、MiniMax-H3、Gemma 4、FLUX 等模型；今日涨幅第六，累计 Star 82,957。"),
    ("langbot-app/LangBot", "https://github.com/langbot-app/LangBot", "Python", 20817, 265,
     "生产级智能体 IM 机器人平台，提供工作流、Agent、知识库编排与插件系统，支持 Discord、Slack、LINE、Telegram、企业微信、公众号、飞书、钉钉、QQ 等平台，并接入 ChatGPT、DeepSeek、Dify、n8n、Ollama 等模型与工具；今日涨幅第七，累计 Star 20,817。"),
    ("ethanplusai/sellbird", "https://github.com/ethanplusai/sellbird", "Python", 9956, 264,
     "开源外拓获客平台，运行在用户自己的 Claude 或 ChatGPT 订阅上：自动寻找目标公司与决策人、核验邮箱、撰写个性化开发信、发送并处理回复，默认需人工批准后才发出；今日涨幅第八，累计 Star 9,956。"),
    ("XiaomingX/ai-money-maker-handbook", "https://github.com/XiaomingX/ai-money-maker-handbook", "CSS", 10037, 232,
     "AI 副业赚钱案例与工具合集，收录文章、网站、博客与推文等实战资源，围绕内容流量、工具售卖等路径整理 AI 时代的额外收入方法；今日涨幅第九，累计 Star 10,037。"),
    ("elastic/elasticsearch", "https://github.com/elastic/elasticsearch", "Java", 79267, 202,
     "免费开源的分布式 RESTful 搜索引擎，提供近实时检索、聚合与水平扩展能力；今日涨幅第十，累计 Star 79,267。"),
    ("rancher/rancher", "https://github.com/rancher/rancher", "Go", 26403, 169,
     "完整的容器管理平台，集中管理多集群与工作负载，并提供统一的部署与运维入口；今日涨幅第十一，累计 Star 26,403。"),
    ("mksglu/context-mode", "https://github.com/mksglu/context-mode", "JavaScript", 35493, 114,
     "免费本地插件，把工具输出移出编码智能体的上下文窗口，通过沙箱与 SQLite FTS5 检索将上下文占用降低约 99%，兼容 Claude Code、Codex、OpenCode、Gemini CLI、Copilot CLI 等 11 个智能体，且零遥测；今日涨幅末位，累计 Star 35,493。"),
]

AI_NAMES = {
    "magnitudedev/magnitude",
    "hindsightai/hindsight",
    "BitterSecurity/Decepticon",
    "PurpleDoubleD/locally-uncensored",
    "ruvnet/ruflo",
    "unslothai/unsloth",
    "langbot-app/LangBot",
    "ethanplusai/sellbird",
    "XiaomingX/ai-money-maker-handbook",
    "mksglu/context-mode",
}

NON_AI_REASON = {
    "elastic/elasticsearch": "分布式搜索引擎",
    "rancher/rancher": "容器管理平台",
}

CATS = {}


def build_insights(repos):
    repos = sorted(repos, key=lambda r: (r[4], r[3]), reverse=True)
    total = sum(r[4] for r in repos)
    top, second, third = repos[0], repos[1], repos[2]
    rank1 = repos[0]

    ins = []

    ins.append(
        f'<li><b>{top[0].split("/")[-1]} 同时拿下涨星冠军与原始榜单首位</b>：'
        f'单日新增 <b>+{top[4]:,}</b> Stars，占今日总增量约 <b>{round(top[4] / total * 100)}%</b>，'
        f'累计 Star {top[3]:,}。与昨日「涨幅第一 ≠ 榜首」不同，今日两份榜单口径一致；'
        f'本报告仍统一按新增 Star 重排，便于跨日比较。</li>'
    )

    lang_stats = {}
    for r in repos:
        lang_stats[r[2] or "—"] = lang_stats.get(r[2] or "—", 0) + 1
    others = "、".join(f"{l}（{c}）" for l, c in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])) if l != "Python")
    ins.append(
        f'<li><b>Python 以 {lang_stats.get("Python", 0)}/{len(repos)} 席居首</b>：'
        f'覆盖 hindsight、Decepticon、unsloth、LangBot、sellbird；'
        f'其余为 {others}，共 {len(lang_stats)} 类。全部语言均在 v26 色表内，无缺色回退。</li>'
    )

    trio = top[4] + second[4] + third[4]
    ins.append(
        f'<li><b>头部三强贡献约 {round(trio / total * 100)}% 增量</b>：'
        f'magnitude（+{top[4]:,}）、hindsight（+{second[4]:,}）与 Decepticon（+{third[4]:,}）合计 '
        f'+{trio:,}；12 个仓库中有 2 席单日破千，长尾由 context-mode +{repos[-1][4]:,} 收尾。</li>'
    )

    decline = round((total - 7925) / 7925 * 100)
    ins.append(
        f'<li><b>热度回落约 {abs(decline)}%，仓库数由 21 缩至 12</b>：今日新增合计 <b>+{total:,}</b> Stars，'
        f'较 12-09（+7,925 / 21 个仓库）降温。'
        f'近期走势 12-06 +6,931 → 12-07 +8,275 → 12-08 +13,164 → 12-09 +7,925 → 今日 +6,331。'
        f'12 条为完整 HTML（以 &lt;/html&gt; 结尾、12 个 Box-row）与 WebFetch 双向确认的真实条数，并非抓取截断。</li>'
    )

    ins.append(
        f'<li><b>榜单大幅换血：新面孔 6、延续 6、掉榜 15</b>：相对 12-09，'
        f'新入榜的是 hindsight、locally-uncensored、LangBot、sellbird、ai-money-maker-handbook、context-mode；'
        f'延续项目为 magnitude、Decepticon、ruflo、unsloth、elasticsearch、rancher；'
        f'icm-architect、openui、basalt、OpenCLI、chrome-devtools-mcp、openworker、ai-engineering-from-scratch、'
        f'node、prometheus、loki、meshoptimizer、harbor、helm、prettier 与 flux2 今日退出。</li>'
    )

    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = [r for r in repos if r[0] not in AI_NAMES]
    non_ai_txt = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON.get(r[0], '无 AI 身份')}）" for r in non_ai)
    ins.append(
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单 + README 核验）</b>：'
        f'{ai_list}。非 AI 的 {len(non_ai)} 个为 {non_ai_txt}。'
        f'六个新入榜项目均已逐项核对 README 后纳入 AI 白名单；其中 locally-uncensored 虽名称含 "uncensored"，'
        f'实为本地 AI 创作工作室，并非翻墙/规避访问类工具，按既定口径正常收录。</li>'
    )

    ins.append(
        '<li><b>主题观察：本地推理 + 智能体记忆/上下文成为主线</b>——'
        '<b>magnitude / unsloth / locally-uncensored</b> 把模型与生成能力搬到本地；'
        '<b>hindsight / context-mode / ruflo</b> 分别从长期记忆、上下文窗口治理与多智能体编排切入 Agent 工程；'
        '<b>LangBot / sellbird / Decepticon</b> 则把智能体落到 IM 机器人、获客外拓与红队评估三类真实工作流。'
        '昨日占主导的云原生基础设施今日仅剩 rancher 与 elasticsearch 两席。</li>'
    )

    ins.append(
        f'<li><b>里程碑观察</b>：今日榜单<b>无 10 万+ 星仓库</b>，最高为 ruflo 83,887，'
        f'unsloth 82,957 次之，elasticsearch 79,267 与 hindsight 68,613 紧随其后。'
        f'hindsight 以 68,613 星单日 +1,573 冲至第二，是今日最强新面孔；'
        f'locally-uncensored 仅 6,543 星却单日 +504，context-mode 35,493 星 +114，低星高增与低星低增并存。'
        f'magnitude 与 Decepticon 分别站上 1.5 万与 1 万档。</li>'
    )

    ins.append(
        '<li><b>数据可信度说明</b>：原始页面 560,346 字符 / 560,510 字节、完整闭合、12 个 Box-row，'
        '本地文件 mtime 13:18 CST（抓取于 13:17:57 后启动）；WebFetch 独立视图给出相同的 12 个仓库、'
        '相同展示顺序与相同涨幅序列，逐项求和同为 +6,331，两侧一致，'
        '仅累计星数存在数星缓存滞后，故累计 Star 以原始 HTML 为准。</li>'
    )

    for label, kws in CATS.items():
        matched = [r for r in repos if any(k in (r[5] or "").lower() or k in r[0].lower() for k in kws)]
        if matched:
            names = "、".join(r[0].split("/")[-1] for r in matched)
            ins.append(f'<li><b>{label}</b>：{names} 上榜，成为今日看点。</li>')
    return ins


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 10)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    # Today's languages: Python / TypeScript / JavaScript / Rust / Go / Java / CSS
    # are all covered by v26's LANG_COLORS.

    assert len(REPOS) == 12
    assert sum(r[4] for r in REPOS) == 6331
    assert all(REPOS[i][4] >= REPOS[i + 1][4] for i in range(len(REPOS) - 1))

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

    print("\nSummary: 12 repos, +6,331 stars today")
    missing = sorted({r[2] for r in REPOS if r[2] and r[2] not in base.LANG_COLORS})
    print("Languages missing color:", missing if missing else "none")
