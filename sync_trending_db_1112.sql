INSERT INTO trending_reports (report_date, title, total_today, repo_count, repos) VALUES
('2026-11-12', 'GitHub Trending 每日简报 · 2026-11-12', 6895, 10, $json$[
 {
  "rank": 1,
  "name": "meta/astryx",
  "url": "https://github.com/meta/astryx",
  "lang": "TypeScript",
  "total_stars": 25317,
  "today_stars": 2776,
  "desc": "astryx：Meta 开源的设计系统——在 Meta 内部生长八年、支撑 13,000+ 应用后走向开源（Beta）；提供 150+ 无障碍组件、品牌级主题、暗色模式与 CLI，API 与文档专为「人和 AI 智能体用同一套工具协同开发」而设计。连续第四日在榜且今日继续登顶涨幅榜，累计 Star 25,317。"
 },
 {
  "rank": 2,
  "name": "we-promise/sure",
  "url": "https://github.com/we-promise/sure",
  "lang": "Ruby",
  "total_stars": 13102,
  "today_stars": 1078,
  "desc": "sure：「属于所有人、由所有人构建」的社区驱动个人理财应用——开源记账与财务规划工具。连续第二日在榜且今日冲至涨幅第二，累计 Star 13,102。"
 },
 {
  "rank": 3,
  "name": "addyosmani/agent-skills",
  "url": "https://github.com/addyosmani/agent-skills",
  "lang": "JavaScript",
  "total_stars": 116066,
  "today_stars": 787,
  "desc": "agent-skills：Addy Osmani（Google Chrome 团队工程负责人、《Learning JavaScript Design Patterns》作者）开源的面向 AI 编程智能体的生产级工程技能集——把资深工程师的代码审查、测试、架构等工程实践封装成可安装的智能体技能。连续第三日在榜，累计 Star 116,066（11 万+）。"
 },
 {
  "rank": 4,
  "name": "vercel-labs/agent-browser",
  "url": "https://github.com/vercel-labs/agent-browser",
  "lang": "Rust",
  "total_stars": 49983,
  "today_stars": 708,
  "desc": "agent-browser：Vercel Labs 出品的面向 AI 智能体的浏览器自动化 CLI——让智能体像操控桌面一样操控浏览器。「给智能体一台浏览器」赛道连续第四日在榜，累计 Star 49,983——距 5 万里程碑仅差 17 星。"
 },
 {
  "rank": 5,
  "name": "homeassistant-ai/ha-mcp",
  "url": "https://github.com/homeassistant-ai/ha-mcp",
  "lang": "Python",
  "total_stars": 7465,
  "today_stars": 645,
  "desc": "ha-mcp：Home Assistant MCP 服务器——用 Claude、ChatGPT 等 AI 助手配置和自动化智能家居，提供 87 个工具，基于 FastMCP 构建。智能家居 × AI 官方组织仓库连续第三日在榜，累计 Star 7,465。"
 },
 {
  "rank": 6,
  "name": "shadcn/improve",
  "url": "https://github.com/shadcn/improve",
  "lang": "",
  "total_stars": 11053,
  "today_stars": 361,
  "desc": "improve：shadcn（shadcn/ui 作者）出品的智能体技能——用你最强的模型审计代码库、判断什么值得做、写出实现规格，再把执行交给更便宜的模型；「技能本身不实现任何东西，计划就是产品」。兼容 Agent Skills 开放标准，产出纯 markdown 计划可被任意智能体接手。新面孔首次登榜，累计 Star 11,053（trending 页未标注语言）。"
 },
 {
  "rank": 7,
  "name": "ZhuLinsen/daily_stock_analysis",
  "url": "https://github.com/ZhuLinsen/daily_stock_analysis",
  "lang": "Python",
  "total_stars": 70504,
  "today_stars": 278,
  "desc": "daily_stock_analysis：LLM 驱动的多市场股票智能分析系统——多源行情、实时新闻、决策看板与自动推送，支持零成本定时运行。回归项目（上次 11-10），累计 Star 70,504（7 万+）。"
 },
 {
  "rank": 8,
  "name": "GoogleChrome/modern-web-guidance-src",
  "url": "https://github.com/GoogleChrome/modern-web-guidance-src",
  "lang": "TypeScript",
  "total_stars": 1913,
  "today_stars": 159,
  "desc": "modern-web-guidance-src：Chrome、Edge、Firefox 与 MDN 四方团队联合维护的「现代 Web 指南」源仓库——把 Web 平台专业知识、最佳实践与浏览器兼容性数据打包成可安装的智能体技能（npx 一键安装），纠正编程智能体因训练数据充满遗留代码而默认生成过时模式的问题。浏览器厂商联合下场做智能体技能的新面孔，首次登榜，累计 Star 1,913。"
 },
 {
  "rank": 9,
  "name": "openai/codex-security",
  "url": "https://github.com/openai/codex-security",
  "lang": "TypeScript",
  "total_stars": 11856,
  "today_stars": 52,
  "desc": "codex-security：OpenAI 出品的 Codex Security CLI 与 TypeScript SDK——用 AI 查找、验证并修复代码中的安全漏洞，npm 提供 @openai/codex-security 包。AI 安全工具链新面孔首次登榜，累计 Star 11,856。"
 },
 {
  "rank": 10,
  "name": "TheAlgorithms/Java",
  "url": "https://github.com/TheAlgorithms/Java",
  "lang": "Java",
  "total_stars": 67096,
  "today_stars": 51,
  "desc": "TheAlgorithms/Java：经典开源算法教学仓库——Java 实现的全套算法与数据结构集合（TheAlgorithms 组织旗下）。111 期简报以来的新面孔首次登榜（经典长青项目回暖），累计 Star 67,096。"
 }
]$json$)
ON CONFLICT (report_date) DO UPDATE SET
 title = EXCLUDED.title,
 total_today = EXCLUDED.total_today,
 repo_count = EXCLUDED.repo_count,
 repos = EXCLUDED.repos;
