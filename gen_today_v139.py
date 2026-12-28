"""Generate GitHub Trending report for 2026-12-28 (v139).

Raw snapshot: 561,798 bytes, complete </html>, 13 Box-row articles,
+9,501 stars today across all 13. Independent WebFetch since=daily view
matched all 13 repos/order/today stars.

Content policy: no politically sensitive or VPN / proxy / access-circumvention
service repositories today. yushui2022/Moltskin-Browser README explicitly states
it provides no VPN, proxy, or network circumvention service and no CAPTCHA bypass
tools; included with neutral wording. All 13 included.
AI whitelist is explicit: 9/13 (non-AI: google/or-tools,
yushui2022/Moltskin-Browser, HeyPuter/everything, NVIDIA/warp).
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-28"
TODAY_FMT = "2026年12月28日"
PREV_TOTAL = 9356
PREV_DATE = "12-27"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("Panniantong/Agent-Reach", "https://github.com/Panniantong/Agent-Reach", "Python", 127192, 1913,
     "让 AI 智能体直接读懂并检索小红书、B 站、YouTube、Reddit、Twitter、GitHub 等平台内容的开源 CLI，可一键装进 Claude Code、Codex、Cursor、OpenClaw、WorkBuddy 等智能体；今日涨幅第一，回归在榜（上次 10-27）。"),
    ("Thysrael/Horizon", "https://github.com/Thysrael/Horizon", "Python", 21454, 1579,
     "AI 驱动的个人新闻雷达，按关注主题自动采集并生成中英文每日简报；位居 GitHub 原始榜单首位，按今日新增 Star 重排第 2，连续第四日在榜。"),
    ("HeyPuter/everything", "https://github.com/HeyPuter/everything", "JavaScript", 14965, 1529,
     "从零重建并开源全球主流商业软件的单体仓库，覆盖 Office 套件、协作、创意工具、工程与生产力应用，提供 Excel、Word、Photoshop、AutoCAD 等闭源软件的免费开源替代；新面孔。"),
    ("opendatalab/MinerU", "https://github.com/opendatalab/MinerU", "Python", 87431, 963,
     "把 PDF、Office 等复杂文档解析为 LLM 可用的 Markdown / JSON 的开源工具，提取文本、表格、公式与图片并支持扫描件 OCR，服务于 Agentic 工作流；连续第二日在榜。"),
    ("0x0funky/agent-sprite-forge", "https://github.com/0x0funky/agent-sprite-forge", "Python", 9369, 770,
     "面向编码智能体的技能集，可把一句需求转化为 2D 游戏美术素材（角色、动作、地图）乃至可在浏览器直接游玩的完整小游戏；连续第三日在榜。"),
    ("sergebulaev/linkedin-skills", "https://github.com/sergebulaev/linkedin-skills", "Python", 8223, 675,
     "面向 LinkedIn 内容运营的 12 个 Claude Code / Codex 技能，可在终端撰写自然语气的帖子、打磨评论、分析信息流并规划发布节奏，MIT 许可；连续第二日在榜。"),
    ("google/or-tools", "https://github.com/google/or-tools", "C++", 16084, 649,
     "Google 开源的组合优化算法套件，提供约束规划、线性与整数规划、车辆路径及图算法等求解器，覆盖 C++、Python、Java 与 .NET；连续第二日在榜。"),
    ("google-gemini/demolab", "https://github.com/google-gemini/demolab", "JavaScript", 11422, 504,
     "Gemini 团队开源的智能体技能、提示词与脚本集合，用于构建并复现 Gemini 模型演示效果，覆盖深度研究与交互演示；连续第四日在榜。"),
    ("NVIDIA/warp", "https://github.com/NVIDIA/warp", "Python", 8185, 230,
     "英伟达开源的 Python GPU 加速框架，面向物理仿真、机器人与机器学习，提供可微仿真内核与 CUDA/CPU 统一执行；新面孔。"),
    ("yushui2022/Moltskin-Browser", "https://github.com/yushui2022/Moltskin-Browser", "Python", 1322, 227,
     "基于 Chromium 159 补丁构建的本地优先开源反指纹浏览器，提供逐窗口硬件指纹隔离、独立配置与多账号管理，并可对接 Claude Code、Codex、Cursor 与 Playwright；README 声明不提供 VPN、代理或网络规避服务，仅限合规自动化与多环境测试。新面孔。"),
    ("openai/whisper", "https://github.com/openai/whisper", "Python", 116445, 204,
     "OpenAI 开源的大规模弱监督鲁棒语音识别模型与命令行工具，支持多语种转录与翻译；新面孔。"),
    ("agegr/pi-web", "https://github.com/agegr/pi-web", "TypeScript", 9604, 200,
     "pi 编码智能体的本地浏览器 Web UI，复用 pi 的配置与会话文件，可在浏览器中浏览与恢复对话、运行智能体轮次、配置模型与资源并检视项目文件；连续第二日在榜。"),
    ("lusor-ai/lusor", "https://github.com/lusor-ai/lusor", "TypeScript", 1926, 58,
     "把 AI 智能体带到真实移动设备的开源平台，可在云端规模化部署真实 iPhone 与 Android 手机，提供 CLI、SDK 与远程 MCP 以驱动真实 App；新面孔。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {r[0] for r in REPOS} - {
    "google/or-tools",
    "yushui2022/Moltskin-Browser",
    "HeyPuter/everything",
    "NVIDIA/warp",
}
NON_AI_REASON = {
    "google/or-tools": "运筹学与组合优化求解器套件，非 AI 本体",
    "yushui2022/Moltskin-Browser": "反指纹浏览器本体，AI/MCP 为接入场景，按 dbx 先例不计 AI",
    "HeyPuter/everything": "开源商业软件替代集合，无 AI 核心定位",
    "NVIDIA/warp": "GPU 加速仿真与机器人通用框架，按 PyTorch 底层框架先例不计 AI",
}


def build_insights(repos):
    total = sum(r[4] for r in repos)
    top, second, third = repos[:3]
    change = abs(round((total - PREV_TOTAL) / PREV_TOTAL * 100))
    trio = top[4] + second[4] + third[4]
    six = sum(r[4] for r in repos[:6])
    lang_stats = {}
    for r in repos:
        lang_stats[r[2]] = lang_stats.get(r[2], 0) + 1
    langs = "、".join(f"{k}（{v}）" for k, v in sorted(lang_stats.items(), key=lambda x: (-x[1], x[0])))
    ai_list = "、".join(r[0].split("/")[-1] for r in repos if r[0] in AI_NAMES)
    non_ai = "、".join(f"{r[0].split('/')[-1]}（{NON_AI_REASON[r[0]]}）" for r in repos if r[0] not in AI_NAMES)
    return [
        f'<li><b>Agent-Reach 涨星登顶，GitHub 原始榜单首位是 Horizon</b>：Agent-Reach（+{top[4]:,}）、Horizon（+{second[4]:,}）与 everything（+{third[4]:,}）分列今日新增前三位；原始榜单首位为 Thysrael/Horizon（+{second[4]:,}，按新增重排第 2）。GitHub 排序不等于今日涨幅，本报告统一按今日新增 Star 降序呈现。</li>',
        f'<li><b>热度较上一期回升约 {change}%，收录 {len(repos)} 席</b>：今日合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 15 仓库）微升约 {change}%，结束连续两日回落，但席位由 15 收窄至 13。近期走势：12-21 +6,955 → 12-22 +11,915 → 12-23 +15,238 → 12-24 +7,233 → 12-25 +12,075 → 12-26 +10,905 → 12-27 +9,356 → 今日 +{total:,}，稳居 9K 档。</li>',
        f'<li><b>头部六强贡献 {round(six / total * 100)}% 增量，前三占 {round(trio / total * 100)}%</b>：前六（Agent-Reach、Horizon、everything、MinerU、agent-sprite-forge、linkedin-skills）合计 +{six:,} Stars，其余 {len(repos) - 6} 个项目合计 +{total - six:,}；尾仓 lusor 为 +{repos[-1][4]:,}，头尾差距约 {round(top[4] / repos[-1][4]):,} 倍，增量高度集中于智能体入口与技能层。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 8 席占绝对主力（超过六成），JavaScript 与 TypeScript 各 2 席，C++ 1 席；全部语言色已内置于引擎，无灰色回退。</li>',
        f'<li><b>榜单换血：新面孔 5、回归 1、延续 7、掉榜 8</b>：相对 12-27，Horizon、agent-sprite-forge、linkedin-skills、or-tools、MinerU、demolab、pi-web 延续在榜；新进 everything、NVIDIA/warp、Moltskin-Browser、openai/whisper、lusor；回归 Panniantong/Agent-Reach（上次 10-27）；reverse-api-engineer、ui-ux-pro-max-skill、openui、Rxinns-video-museum、future-agi、open-code-review、claude-code-action、meta/astryx 退出，换手率约 {round((5 + 1) / len(repos) * 100)}%。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI 4 项为 {non_ai}。opendatalab/MinerU 沿用 12-27 口径（「LLM-ready / Agentic workflows」）计入；agegr/pi-web 与 lusor 作为编码智能体界面与移动端执行基础设施计入。</li>',
        f'<li><b>主题观察：智能体「信息入口 + 技能层 + 终端执行」齐聚，经典模型与基建回归</b>：Agent-Reach 把社交与内容平台变成智能体可检索的统一入口，Horizon 提供主题化新闻雷达，linkedin-skills 与 agent-sprite-forge 延续技能矩阵，demolab 与 pi-web 覆盖官方演示技能与编码智能体界面；lusor 将智能体延伸到真实云端手机，Moltskin-Browser 提供隔离浏览器环境；openai/whisper、NVIDIA/warp、HeyPuter/everything 与 google/or-tools 则代表经典模型、GPU 仿真、开源软件替代与运筹优化基础设施回归。</li>',
        f'<li><b>里程碑与低星高增</b>：Agent-Reach 127,192 与 openai/whisper 116,445 为今日两座 10 万+ 星仓库，MinerU 87,431、Horizon 21,454 紧随其后；低星高增代表为 Moltskin-Browser（1,322 星 +227）与 lusor（1,926 星 +58）。无 100 万+ 星项目。</li>',
        f'<li><b>内容口径核验通过</b>：今日 13 个仓库无政治敏感、无 VPN / 代理 / 规避访问服务类工具，全部收录。yushui2022/Moltskin-Browser 经 README 核实为反指纹浏览器，明确声明「不提供 VPN、代理或网络规避服务，不含 CAPTCHA 绕过工具」，并禁止非法用途，故按合规自动化工具中性收录。</li>',
        f'<li><b>数据可信度</b>：原始 HTML 为 561,798 字节、以 &lt;/html&gt; 完整闭合、含 13 个 Box-row，且 mtime 校验为本轮新写入；WebFetch 的 since=daily 独立视图逐项匹配全部 13 个仓库、顺序与今日新增，合计同为 +{total:,}。累计 Star 以原始 HTML 为准。</li>',
    ]


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 28)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 13
    assert sum(r[4] for r in REPOS) == 9501
    assert all(REPOS[i][4] >= REPOS[i + 1][4] for i in range(len(REPOS) - 1))
    html_path = f"github-trending-{TODAY_STR}.html"
    md_path = f"github-trending-{TODAY_STR}.md"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(base.gen_html(REPOS))
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(base.gen_md(REPOS))
    import glob
    days = []
    for fname in glob.glob("github-trending-*.html"):
        ds = fname.replace("github-trending-", "").replace(".html", "")
        if ds == "index" or "-" not in ds:
            continue
        repos = base.parse_generic_for_index(open(fname, encoding="utf-8").read())
        if repos:
            days.append((ds, repos))
    days.sort(key=lambda x: x[0], reverse=True)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(base.render_index(days))
    nav_utils.inject_nav()
    print(f"Generated {html_path}, {md_path}, index.html ({len(days)} issues), nav injected")
    print("Summary: 13 repos, +9,501 stars today (no exclusions)")
