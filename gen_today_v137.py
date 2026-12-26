"""Generate GitHub Trending report for 2026-12-26 (v137).

Raw snapshot: 588,660 bytes, complete </html>, 15 Box-row articles,
+11,245 stars today across all 15. Independent WebFetch since=daily view
matched all 15 repos/order/today stars.

Content policy: armanlife/arman-vpn-client (+340) excluded as a VPN / proxy /
access-circumvention client (README explicitly advertises TLS fragmentation,
upstream SOCKS5 proxy, relay server and Firefox TLS fingerprint mimicry when
"your network blocks the connection"). 14 repos included, +10,905 stars today.
AI whitelist is explicit: 13/14 (only echo-dot-assist non-AI).
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-26"
TODAY_FMT = "2026年12月26日"
PREV_TOTAL = 12075
PREV_DATE = "12-25"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("ccch1mneyyy/dsh-Go", "https://github.com/ccch1mneyyy/dsh-Go", "Dart", 78069, 2375,
     "DeepSeek Harness 社区跨平台客户端，把 Claude Code、Codex、Antigravity 等编码智能体装进口袋，支持 Android / iOS / 鸿蒙 / Windows / macOS / Linux 本机运行并遥控电脑；今日涨幅第一。"),
    ("nextlevelbuilder/ui-ux-pro-max-skill", "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill", "Python", 171952, 1962,
     "面向专业 UI/UX 设计的 AI 技能，为跨平台应用提供设计规范、组件选型与设计智能，把设计能力接入编码智能体工作流；今日涨幅第二，连续第二日在榜。"),
    ("kalil0321/reverse-api-engineer", "https://github.com/kalil0321/reverse-api-engineer", "Python", 11750, 1504,
     "将任意网站反向工程为带类型定义的 API 客户端，可由智能体自动浏览并提取站点实际调用的端点，适配 Claude Code、Codex、Cursor 与 OpenCode；今日涨幅第三。"),
    ("pingdotgg/t3code", "https://github.com/pingdotgg/t3code", "TypeScript", 112436, 1281,
     "从任意电脑或手机远程控制 Claude Code、Codex 等编码智能体的客户端，提供统一会话管理与移动端交互入口；连续第二日在榜。"),
    ("Thysrael/Horizon", "https://github.com/Thysrael/Horizon", "Python", 18352, 950,
     "AI 驱动的个人新闻雷达，按关注主题自动采集并生成中英文每日简报；位居 GitHub 原始榜单首位，按今日新增重排第 5。"),
    ("google-gemini/demolab", "https://github.com/google-gemini/demolab", "JavaScript", 10285, 870,
     "Gemini 团队开源的智能体技能、提示词与脚本集合，用于构建并复现 Gemini 模型演示效果，覆盖深度研究与交互演示；连续第二日在榜。"),
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 61330, 469,
     "阿里巴巴开源的混合架构代码审查工具，将确定性流水线与 LLM 智能体结合，提供精确行级评论与多语言规则集（空指针、线程安全、XSS、SQL 注入），兼容 OpenAI 与 Anthropic 接口；连续第二日在榜。"),
    ("thesysdev/openui", "https://github.com/thesysdev/openui", "TypeScript", 26143, 354,
     "面向模型生成界面的开放式生成式 UI 标准与全栈框架，以紧凑流式语言 OpenUI Lang 描述组件与交互，支持 React、Vue、Svelte、Angular、SwiftUI、Jetpack Compose 及聊天平台原生卡片，较 JSON 最多省 67% token；回归在榜（上次 12-09）。"),
    ("pydantic/monty", "https://github.com/pydantic/monty", "Rust", 10280, 294,
     "Pydantic 团队用 Rust 编写的安全 Python 沙箱，专为执行 AI 生成的代码而设计，隔离不受信任脚本的运行风险；连续第二日在榜。"),
    ("Gamer92000/echo-dot-assist", "https://github.com/Gamer92000/echo-dot-assist", "C", 3824, 281,
     "把 Amazon Echo Dot 3 / Echo Dot 2 / Echo 2 改造成本地 Home Assistant 语音卫星，保留原麦克风阵列与唤醒词引擎，以轻量 C 守护进程对接 ESPHome 或 Wyoming，支持多房间音乐与蓝牙，完全脱离云端。"),
    ("BerriAI/litellm", "https://github.com/BerriAI/litellm", "Python", 66088, 271,
     "以 Rust 为核心、Python SDK 封装的高速 AI 网关，用 OpenAI 兼容格式统一调用 100+ 模型 API，提供成本跟踪、护栏、负载均衡与日志；连续第二日在榜。"),
    ("0x0funky/agent-sprite-forge", "https://github.com/0x0funky/agent-sprite-forge", "Python", 7498, 142,
     "面向 Claude Code、Codex、Grok 与 Antigravity 的智能体技能集，可把一句需求转化为 2D 游戏美术素材（角色、动作、地图）乃至可在浏览器直接游玩的小游戏。"),
    ("ccch1mneyyy/dsh-TUI", "https://github.com/ccch1mneyyy/dsh-TUI", "TypeScript", 9716, 83,
     "DSH 官方首推的终端 UI 插件，高性能低占用，带像素鲸鱼形象与流畅鼠标交互，支持 npm 一键安装；与 dsh-Go 同日登榜。"),
    ("mlflow/mlflow", "https://github.com/mlflow/mlflow", "Python", 30369, 69,
     "开源 AI 工程平台，面向智能体、LLM 与机器学习模型的调试、评估、监控与优化，并提供成本控制及模型与数据访问管理；回归在榜（上次 12-24）。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {r[0] for r in REPOS} - {"Gamer92000/echo-dot-assist"}
NON_AI_REASON = {
    "Gamer92000/echo-dot-assist": "Echo 音箱本地语音卫星改造，保留原厂唤醒词引擎、无 AI 模型能力",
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
        f'<li><b>dsh-Go 涨星登顶，GitHub 原始榜单首位是 Horizon</b>：dsh-Go（+{top[4]:,}）、ui-ux-pro-max-skill（+{second[4]:,}）与 reverse-api-engineer（+{third[4]:,}）分列今日新增前三位；原始榜单首位为 Thysrael/Horizon（+950，按新增重排第 5）。GitHub 排序不等于今日涨幅，本报告统一按今日新增 Star 降序呈现。</li>',
        f'<li><b>热度较上一期回落约 {change}%，收录 {len(repos)} 席</b>：今日合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 18 仓库）回落约 {change}%。近期走势：12-21 +6,955 → 12-22 +11,915 → 12-23 +15,238 → 12-24 +7,233 → 12-25 +12,075 → 今日 +{total:,}，仍稳居 1 万档。</li>',
        f'<li><b>头部六强贡献 {round(six / total * 100)}% 增量，前三占 {round(trio / total * 100)}%</b>：前六（dsh-Go、ui-ux-pro-max-skill、reverse-api-engineer、t3code、Horizon、demolab）合计 +{six:,} Stars，其余 {len(repos) - 6} 个项目合计 +{total - six:,}；尾仓 mlflow 为 +{repos[-1][4]:,}，头尾差距约 {round(top[4] / repos[-1][4]):,} 倍，增量集中在移动端智能体入口与技能工具。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 6 席居首，TypeScript 3 席，Dart、JavaScript、Go、Rust、C 各 1 席；Dart 因 dsh-Go 登榜而罕见出现，全部语言色已内置于引擎，无灰色回退。</li>',
        f'<li><b>榜单换血：新面孔 4、回归 2、延续 8、掉榜 10</b>：相对 12-25，ui-ux-pro-max-skill、reverse-api-engineer、demolab、open-code-review、Horizon、monty、litellm、t3code 延续在榜；新进 dsh-Go、dsh-TUI、echo-dot-assist、agent-sprite-forge；回归 openui（上次 12-09）与 mlflow（上次 12-24）；orca、NOCA、Deep-Live-Cam、sandbox-runtime、pi、anthropics/skills、anarlog、google/skills、prompts.chat、OpenIHU 退出，换手率约 {round((4 + 2) / len(repos) * 100)}%。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。唯一非 AI 为 {non_ai}。pydantic/monty 因专门面向 AI 生成代码的隔离执行而计入；thesysdev/openui 经 README 核实为面向模型生成界面的流式 UI 标准，计入 AI。</li>',
        f'<li><b>内容口径剔除 1 项</b>：原始榜单共 15 项，其中 armanlife/arman-vpn-client（Go，+340，非官方 Mozilla VPN 客户端）经 README 核实具备 TLS 分片、上游 SOCKS5 代理、中继服务器与 Firefox TLS 指纹伪装等规避网络封锁的能力，按「不收录 VPN / 代理 / 规避访问类工具」口径剔除，故本报告收录 {len(repos)} 项、合计 +{total:,}（原始 15 项合计 +11,245）。</li>',
        f'<li><b>主题观察：智能体「口袋控制台 + 技能层 + 生成式 UI」同榜</b>：dsh-Go、dsh-TUI 与 t3code 把编码智能体延伸到手机端与终端界面；ui-ux-pro-max-skill、demolab、agent-sprite-forge、reverse-api-engineer 构成技能与工具层；openui 推进模型生成 UI 的开放标准，open-code-review 覆盖代码审查；monty 与 litellm 分别补上安全沙箱与模型网关，mlflow 回归代表 MLOps 平台，echo-dot-assist 则是纯本地化硬件改造。</li>',
        f'<li><b>里程碑与低星高增</b>：ui-ux-pro-max-skill 171,952、t3code 112,436、dsh-Go 78,069、litellm 66,088、open-code-review 61,330 为今日五座 10 万+ 星仓库；低星高增代表为 reverse-api-engineer（11,750 星 +1,504）、Horizon（18,352 星 +950）、demolab（10,285 星 +870）与 echo-dot-assist（3,824 星 +281）。无 100 万+ 星项目。</li>',
        f'<li><b>数据可信度</b>：原始 HTML 为 588,660 字节、以 &lt;/html&gt; 完整闭合、含 15 个 Box-row，且 mtime 校验为本轮新写入；WebFetch 的 since=daily 独立视图逐项匹配全部 15 个仓库、顺序与今日新增，合计同为 +11,245。累计 Star 以原始 HTML 为准。</li>',
    ]


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 26)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 14
    assert sum(r[4] for r in REPOS) == 10905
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
    print("Summary: 14 repos, +10,905 stars today (1 VPN client excluded)")
