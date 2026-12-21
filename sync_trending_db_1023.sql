INSERT INTO trending_reports (report_date, title, total_today, repo_count, repos) VALUES
('2026-10-23', 'GitHub Trending 每日简报 · 2026-10-23', 8015, 9, $json$[
 {
  "rank": 1,
  "name": "cloudflare/security-audit-skill",
  "url": "https://github.com/cloudflare/security-audit-skill",
  "lang": "JavaScript",
  "total_stars": 39592,
  "today_stars": 2979,
  "desc": "security-audit-skill：Cloudflare 官方的编码智能体安全审计技能——对代码库执行多阶段安全审计，产出经独立验证、机器可读的审计发现。智能体不只写代码，还要对产出负责：把「安全审计」做成智能体技能（skill）是 AI 安全工程化的标志性方向。今日以 +2,979 涨星居首，重返榜单即登顶。"
 },
 {
  "rank": 2,
  "name": "DietrichGebert/ponytail",
  "url": "https://github.com/DietrichGebert/ponytail",
  "lang": "JavaScript",
  "total_stars": 173497,
  "today_stars": 1948,
  "desc": "ponytail：「让你的 AI 智能体像房间里最懒的资深工程师那样思考——最好的代码是你永远不必写的代码」。一套反过度工程的智能体编码哲学/提示词框架，用「懒惰」约束智能体的产出规模。累计 Star 已达 173,497，在「如何驾驭智能体写代码」这条赛道上自成一家。"
 },
 {
  "rank": 3,
  "name": "Graphify-Labs/graphify",
  "url": "https://github.com/Graphify-Labs/graphify",
  "lang": "Python",
  "total_stars": 132966,
  "today_stars": 1408,
  "desc": "graphify：把任意代码库——连同其文档、SQL Schema、配置文件与 PDF——转换成可查询的知识图谱；提供 /graphify 技能，支持 Claude Code、Cursor、Codex 与 Gemini CLI。采用本地确定性 AST 解析、每条边都可解释、不依赖向量库。当智能体需要「理解整个代码库」时，知识图谱是比向量检索更精确的底座，累计 Star 已达 132,966。"
 },
 {
  "rank": 4,
  "name": "supabase/supabase",
  "url": "https://github.com/supabase/supabase",
  "lang": "TypeScript",
  "total_stars": 113488,
  "today_stars": 693,
  "desc": "Supabase：「Postgres 开发平台」——给你一个专属 Postgres 数据库来构建 Web、移动与 AI 应用，认证、文件存储、边缘函数、实时订阅等后端全家桶开箱即用。开源 BaaS（后端即服务）赛道的事实标准之一，累计 Star 113,488；本次登榜是本自动化有记录以来该项目的首次亮相。"
 },
 {
  "rank": 5,
  "name": "anthropics/knowledge-work-plugins",
  "url": "https://github.com/anthropics/knowledge-work-plugins",
  "lang": "Python",
  "total_stars": 31612,
  "today_stars": 303,
  "desc": "knowledge-work-plugins：Anthropic 官方开源的知识工作者插件库，主要面向 Claude Cowork 场景使用。把 Anthropic 的智能体能力从编码延伸到更广泛的知识工作，官方生态持续扩张的信号。"
 },
 {
  "rank": 6,
  "name": "php/php-src",
  "url": "https://github.com/php/php-src",
  "lang": "C",
  "total_stars": 41163,
  "today_stars": 287,
  "desc": "php-src：PHP 解释器本体——PHP 语言的官方实现与解释器源码仓库，维护着从 Zend 引擎到标准库的全部核心代码。老牌语言基础设施罕见登上 Trending，这类「语言运行时」项目登榜通常对应大版本发布或重要 RFC 合并带来的关注度脉冲，累计 Star 41,163。"
 },
 {
  "rank": 7,
  "name": "luongnv89/claude-howto",
  "url": "https://github.com/luongnv89/claude-howto",
  "lang": "Python",
  "total_stars": 43226,
  "today_stars": 177,
  "desc": "claude-howto：Claude Code 的可视化、示例驱动学习指南——从基础概念到高级智能体用法，附大量可直接复制粘贴的模板，强调「拿来即用」的即时价值。今日新面孔：智能体生态的「教学层」也开始形成独立项目，累计 Star 43,226。"
 },
 {
  "rank": 8,
  "name": "Meloong-Git/PCL",
  "url": "https://github.com/Meloong-Git/PCL",
  "lang": "Visual Basic .NET",
  "total_stars": 8703,
  "today_stars": 119,
  "desc": "PCL（Plain Craft Launcher）：Minecraft 启动器，用 Visual Basic .NET 编写，是国内广受欢迎的 MC 启动器之一。今日新面孔：游戏工具链方向；Visual Basic .NET 语言登上 Trending 极为罕见，为本自动化记录中首次出现该语言。"
 },
 {
  "rank": 9,
  "name": "fastapi/fastapi",
  "url": "https://github.com/fastapi/fastapi",
  "lang": "Python",
  "total_stars": 103754,
  "today_stars": 101,
  "desc": "FastAPI：高性能、易学、编码迅速、生产就绪的 Python Web 框架，凭借类型标注驱动的自动文档与异步支持成为现代 Python API 开发的默认选择之一。累计 Star 103,754 的老牌基础设施，本次登榜属少见的基础框架热度回归。"
 }
]$json$)
ON CONFLICT (report_date) DO UPDATE SET
 title = EXCLUDED.title,
 total_today = EXCLUDED.total_today,
 repo_count = EXCLUDED.repo_count,
 repos = EXCLUDED.repos;
