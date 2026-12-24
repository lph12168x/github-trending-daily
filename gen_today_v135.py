"""Generate GitHub Trending report for 2026-12-24 (v135).

Raw snapshot: 685,157 bytes, complete </html>, 23 Box-row articles,
+7,233 stars today (solidjs/solid has "1 star today" singular; parser fixed).
Independent WebFetch since=daily view matched all 23 repos/order/today stars.

All 23 repos are included. AI whitelist is explicit: 8/23.
"""
from datetime import date
import gen_today_v26 as base
import nav_utils

TODAY_STR = "2026-12-24"
TODAY_FMT = "2026年12月24日"
PREV_TOTAL = 15238
PREV_DATE = "12-23"

# (name, url, language, total stars, today stars, Chinese description)
REPOS = [
    ("NVIDIA/NOCA", "https://github.com/NVIDIA/NOCA", "Python", 11349, 2957,
     "NVIDIA 开源计算机使用智能体（NOCA）与 CLI，可在隔离目标机器上执行桌面、浏览器与终端工作流；今日涨幅第一并连续第二日登顶。"),
    ("nextlevelbuilder/ui-ux-pro-max-skill", "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill", "Python", 168759, 1249,
     "面向专业 UI/UX 设计的 AI 技能，为跨平台应用提供设计规范、组件选型与界面生成能力，把设计智能接入编码智能体工作流；今日涨幅第二。"),
    ("kalil0321/reverse-api-engineer", "https://github.com/kalil0321/reverse-api-engineer", "Python", 8834, 851,
     "将网站反向工程为带类型定义的 API 客户端，可由智能体自动浏览并提取站点实际调用的端点，适配 Claude Code、Codex、Cursor 与 OpenCode。"),
    ("ruvnet/RuView", "https://github.com/ruvnet/RuView", "Rust", 110149, 649,
     "基于普通 WiFi 信号与预训练 WiFi DensePose 模型的空间感知系统，无需任何视频画面即可实现实时姿态估计、呼吸与心率监测及人员存在检测。"),
    ("earendil-works/pi", "https://github.com/earendil-works/pi", "TypeScript", 129049, 526,
     "AI 智能体工具包，统一 LLM API、智能体循环、终端界面与编码智能体 CLI，提供可组合的模型接入和交互运行时。"),
    ("alibaba/open-code-review", "https://github.com/alibaba/open-code-review", "Go", 60468, 414,
     "阿里巴巴开源的混合架构代码审查工具，将确定性流水线与 LLM 智能体结合，提供精确行级评论与多语言规则集（空指针、线程安全、XSS、SQL 注入），兼容 OpenAI 与 Anthropic 接口。"),
    ("mrdoob/three.js", "https://github.com/mrdoob/three.js", "JavaScript", 122370, 150,
     "广泛使用的 JavaScript 3D 图形库，提供 WebGL/WebGPU 渲染、场景图与丰富材质系统，是 Web 三维可视化与交互的基础设施；图形方向值得关注。"),
    ("n8n-io/n8n", "https://github.com/n8n-io/n8n", "TypeScript", 215205, 139,
     "公平代码工作流自动化平台，内置原生 AI 能力，结合可视化编排与自定义代码，支持自托管或云端部署并提供 400+ 集成；本体为工作流平台。"),
    ("vllm-project/vllm", "https://github.com/vllm-project/vllm", "Python", 99454, 55,
     "高吞吐、显存高效的大语言模型推理与服务引擎，是 LLM 生产部署的核心基础设施之一。"),
    ("golang/go", "https://github.com/golang/go", "Go", 138435, 45,
     "Go 编程语言官方仓库，以简洁语法、原生并发与高效编译著称，是云原生与基础设施领域的主力语言。"),
    ("pydantic/pydantic", "https://github.com/pydantic/pydantic", "Python", 30241, 34,
     "基于 Python 类型注解的数据校验库，广泛用于 API 模式定义与配置解析，是 Python 生态的基础组件。"),
    ("appwrite/appwrite", "https://github.com/appwrite/appwrite", "TypeScript", 59263, 34,
     "面向开发者与智能体的开源后端云平台，集成认证、数据库、存储、函数、消息、实时与托管，内置 MCP 让编码智能体直接操作项目；本体为后端基础设施。"),
    ("sveltejs/svelte", "https://github.com/sveltejs/svelte", "JavaScript", 90261, 24,
     "编译型前端框架，在构建期将组件编译为精简原生 DOM 代码，以轻量与高性能著称。"),
    ("keycloak/keycloak", "https://github.com/keycloak/keycloak", "Java", 38642, 23,
     "开源身份与访问管理（IAM）服务，提供单点登录、OAuth 2.0 / OIDC 与细粒度权限控制。"),
    ("apache/kafka", "https://github.com/apache/kafka", "Java", 34480, 17,
     "Apache 分布式事件流平台，高吞吐、可持久化地连接实时数据管道与流式应用。"),
    ("electron/electron", "https://github.com/electron/electron", "C++", 124552, 17,
     "使用 JavaScript、HTML 与 CSS 构建跨平台桌面应用的框架，底层整合 Chromium 与 Node.js。"),
    ("mlflow/mlflow", "https://github.com/mlflow/mlflow", "Python", 29638, 14,
     "开源 AI 工程平台，面向智能体、大模型与机器学习模型提供调试、评估、监控与提示词优化，覆盖生产级 AI 应用全生命周期；同时位居 GitHub 原始榜单首位。"),
    ("gohugoio/hugo", "https://github.com/gohugoio/hugo", "Go", 90933, 14,
     "以 Go 编写的静态网站生成器，以极速构建著称，适合文档、博客与内容站点。"),
    ("mongodb/mongo", "https://github.com/mongodb/mongo", "C++", 28804, 7,
     "MongoDB 数据库服务端源码，面向文档型数据模型的通用 NoSQL 数据库。"),
    ("dmlc/xgboost", "https://github.com/dmlc/xgboost", "C++", 29192, 5,
     "可扩展、可移植的分布式梯度提升（GBDT/GBRT/GBM）库，支持 Python、R、Java、Scala、C 等语言及 Hadoop、Spark、Dask 等计算框架；经典机器学习基础设施。"),
    ("eslint/eslint", "https://github.com/eslint/eslint", "JavaScript", 27789, 4,
     "JavaScript / TypeScript 静态检查与自动修复工具，用于维护代码质量与团队规范。"),
    ("evanw/esbuild", "https://github.com/evanw/esbuild", "Go", 40346, 4,
     "极速 Web 打包与压缩工具，以 Go 实现，强调毫秒级构建速度。"),
    ("solidjs/solid", "https://github.com/solidjs/solid", "TypeScript", 37220, 1,
     "声明式、高效且灵活的 JavaScript UI 库，采用细粒度响应式更新；今日仅 +1 Star，为榜单尾仓。"),
]
REPOS.sort(key=lambda r: r[4], reverse=True)
AI_NAMES = {
    "NVIDIA/NOCA",
    "nextlevelbuilder/ui-ux-pro-max-skill",
    "kalil0321/reverse-api-engineer",
    "ruvnet/RuView",
    "earendil-works/pi",
    "alibaba/open-code-review",
    "vllm-project/vllm",
    "mlflow/mlflow",
}
NON_AI_REASON = {
    "mrdoob/three.js": "JavaScript 3D 图形库",
    "n8n-io/n8n": "工作流自动化平台（附带原生 AI 能力）",
    "golang/go": "编程语言本体",
    "pydantic/pydantic": "Python 数据校验库",
    "appwrite/appwrite": "后端云平台（内置 MCP 为附属能力）",
    "sveltejs/svelte": "前端框架",
    "keycloak/keycloak": "身份与访问管理服务",
    "apache/kafka": "分布式事件流平台",
    "electron/electron": "跨平台桌面应用框架",
    "gohugoio/hugo": "静态网站生成器",
    "mongodb/mongo": "文档型数据库",
    "dmlc/xgboost": "经典梯度提升机器学习库（非 LLM / 智能体产品）",
    "eslint/eslint": "静态代码检查工具",
    "evanw/esbuild": "Web 打包构建工具",
    "solidjs/solid": "声明式前端 UI 库",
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
        f'<li><b>NOCA 涨星登顶，但 GitHub 原始榜单首位是 MLflow</b>：NOCA（+{top[4]:,}）、ui-ux-pro-max-skill（+{second[4]:,}）与 reverse-api-engineer（+{third[4]:,}）分列今日新增前三位；原始榜单首位为 mlflow/mlflow（+14，按新增重排第 17）。GitHub 排序不等于今日涨幅，本报告统一按今日新增 Star 降序呈现。</li>',
        f'<li><b>热度较上一期回落约 {change}%，榜单扩至 {len(repos)} 席</b>：今日合计新增 <b>+{total:,}</b> Stars，较 {PREV_DATE}（+{PREV_TOTAL:,} / 20 仓库）回落约 {change}%。近期走势：12-17 +10,066 → 12-18 +8,143 → 12-21 +6,955 → 12-22 +11,915 → 12-23 +15,238 → 今日 +{total:,}；榜单席位数则创 12-14 以来新高。</li>',
        f'<li><b>高度分化：前六贡献 {round(six / total * 100)}% 增量，前三占 {round(trio / total * 100)}%</b>：前六（NOCA、ui-ux-pro-max-skill、reverse-api-engineer、RuView、pi、open-code-review）合计 +{six:,} Stars，其余 17 个经典项目合计仅 +{total - six:,}；尾仓 solidjs/solid 为 +{repos[-1][4]:,}，头尾差距约 {round(top[4] / repos[-1][4]):,} 倍。</li>',
        f'<li><b>语言分布：{langs}</b>：Python 以 6 席居首，TypeScript 与 Go 各 4 席，JavaScript 与 C++ 各 3 席，Java 2 席，Rust 1 席；全部语言均已配置卡片色，无灰色回退。</li>',
        f'<li><b>榜单换血：新面孔 19、延续 4、掉榜 16</b>：相对 12-23，NOCA、ui-ux-pro-max-skill、open-code-review、pi 延续在榜；新进 Kafka、Go、XGBoost、vLLM、n8n、Electron、ESLint、RuView、Hugo、MongoDB、Keycloak、reverse-api-engineer、three.js、esbuild、MLflow、Pydantic、Appwrite、Svelte、Solid，Google GNM、Cinetic、OpenHack、garak 等 16 项退出。换手率约 83%。</li>',
        f'<li><b>AI / Agent 相关 {len(AI_NAMES)}/{len(repos)}（显式白名单）</b>：{ai_list}。非 AI 的 15 项为 {non_ai}。MLflow 以「Agent / LLM 工程平台」定位计入；n8n 与 Appwrite 的 AI / MCP 属平台附带能力，按既有口径不计入。</li>',
        f'<li><b>主题观察：圣诞平安夜「老牌基建撑规模，智能体拿增量」</b>：19 个新面孔中绝大多数是成立多年的开源基础设施（编程语言、数据库、消息队列、构建工具、前端框架、3D 图形库、身份认证与经典 ML 库），而涨幅前六清一色为智能体、AI 技能或 AI 工程相关项目，呈现明显的两层结构。</li>',
        f'<li><b>里程碑与低星高增</b>：n8n 215,205、ui-ux-pro-max-skill 168,759、golang/go 138,435、electron 124,552、three.js 122,370、RuView 110,149 为今日六座 10 万+ 星仓库，vLLM 99,454 距 10 万仅 546；低星高增代表为 reverse-api-engineer（8,834 星 +851）与 NOCA（11,349 星 +2,957）。无 100 万+ 星项目。</li>',
        f'<li><b>数据可信度</b>：原始 HTML 为 685,157 字节、以 &lt;/html&gt; 完整闭合、含 {len(repos)} 个 Box-row；WebFetch 的 since=daily 独立视图逐项匹配全部仓库、顺序与今日新增（其中 solidjs/solid 为「1 star today」单数写法，已修正解析），合计同为 +{total:,}。累计 Star 以原始 HTML 为准。</li>',
    ]


if __name__ == "__main__":
    base.TODAY = date(2026, 12, 24)
    base.TODAY_STR = TODAY_STR
    base.TODAY_FMT = TODAY_FMT
    base.REPOS = REPOS
    base.build_insights = build_insights
    assert len(REPOS) == 23
    assert sum(r[4] for r in REPOS) == 7233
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
    print("Summary: 23 repos, +7,233 stars today")
