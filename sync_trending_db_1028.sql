INSERT INTO trending_reports (report_date, title, total_today, repo_count, repos) VALUES
('2026-10-28', 'GitHub Trending 每日简报 · 2026-10-28', 13451, 10, $json$[
 {
  "rank": 1,
  "name": "Nutlope/hallmark",
  "url": "https://github.com/Nutlope/hallmark",
  "lang": "CSS",
  "total_stars": 39301,
  "today_stars": 2830,
  "desc": "hallmark：面向 Claude Code、Cursor 与 Codex 的「反 AI 味」设计技能——专治 AI 生成界面的千篇一律（AI-slop）。让智能体生成的 UI 拥有真正的设计质感，今日涨星最快，累计 Star 39,301。"
 },
 {
  "rank": 2,
  "name": "HKUDS/DeepTutor",
  "url": "https://github.com/HKUDS/DeepTutor",
  "lang": "Python",
  "total_stars": 46318,
  "today_stars": 1598,
  "desc": "DeepTutor：终身个性化 AI 导师（Lifelong Personalized Tutoring）——港大 HKUDS 团队的智能辅导产品，官网 deeptutor.info 可直接使用。AI 教育线代表项目，时隔约两个半月（上次在榜 8-12）回归榜单，累计 Star 46,318。"
 },
 {
  "rank": 3,
  "name": "makecindy/cindy",
  "url": "https://github.com/makecindy/cindy",
  "lang": "TypeScript",
  "total_stars": 7618,
  "today_stars": 1465,
  "desc": "cindy：「Consider it done. 想到，就能做到。」开源、开箱即用的通用 AI Agent——无需复杂配置，装上就能干活（中英双语简介）。通用型开源 Agent 的「开箱即用化」趋势延续，累计 Star 7,618。"
 },
 {
  "rank": 4,
  "name": "pbakaus/impeccable",
  "url": "https://github.com/pbakaus/impeccable",
  "lang": "Rust",
  "total_stars": 90840,
  "today_stars": 1449,
  "desc": "impeccable：「让你的 AI harness 更懂设计的设计词汇」——用 polish 与更大胆的版本引导、用 critique 与 audit 审查、在上线前拦截 AI 味产出。与 hallmark 同处设计技能赛道，累计 Star 90,840。"
 },
 {
  "rank": 5,
  "name": "elayadesign/ai-design-skills",
  "url": "https://github.com/elayadesign/ai-design-skills",
  "lang": "",
  "total_stars": 9763,
  "today_stars": 1395,
  "desc": "ai-design-skills：面向 AI 编程工具（Claude Code、Cursor、Codex、Windsurf 等）的设计技能合集——每个技能是自包含文件夹、按需安装，首个技能 landing-page-design 覆盖需求访谈、页面结构、转化文案与完整视觉系统（字距、圆角、动效）。设计技能赛道新军、今日 GitHub 原始榜单首位，为本自动化有记录以来首次登榜，累计 Star 9,763。"
 },
 {
  "rank": 6,
  "name": "JetBrains/thinkrail",
  "url": "https://github.com/JetBrains/thinkrail",
  "lang": "TypeScript",
  "total_stars": 4210,
  "today_stars": 1204,
  "desc": "thinkrail：JetBrains 官方「与 pi 一起 vibe coding」轻量级真实 IDE——围绕你的工作方式自适应定制。老牌 IDE 巨头入局 vibe coding 赛道的标志性产品，发布后连续在榜，累计 Star 4,210。"
 },
 {
  "rank": 7,
  "name": "affaan-m/ECC",
  "url": "https://github.com/affaan-m/ECC",
  "lang": "JavaScript",
  "total_stars": 291032,
  "today_stars": 1165,
  "desc": "ECC：智能体 harness 性能优化系统——涵盖技能、直觉（instincts）、记忆、安全与研究优先开发，适配 Claude Code、Codex、Opencode、Cursor 等。今日榜单上体量最大的项目，累计 Star 已达 291,032。"
 },
 {
  "rank": 8,
  "name": "gitroomhq/postiz-app",
  "url": "https://github.com/gitroomhq/postiz-app",
  "lang": "TypeScript",
  "total_stars": 39541,
  "today_stars": 951,
  "desc": "postiz-app：终极 agentic 社交媒体定时发布工具——一个工具管理多平台内容排期。「智能体化（agentic）」正在吞噬各类工具品类，社媒运营也不例外，累计 Star 39,541。"
 },
 {
  "rank": 9,
  "name": "nightly-labs/openbot",
  "url": "https://github.com/nightly-labs/openbot",
  "lang": "TypeScript",
  "total_stars": 2604,
  "today_stars": 777,
  "desc": "openbot：本地优先（local-first）的桌面工作区，用于持久的 AI 队友——为 Codex、Claude、Grok 提供专属工作区、任务队列、文件共享、浏览器控制与智能体间协作。「多智能体协作工作台」方向的早期项目，累计 Star 2,604，值得关注其成长。"
 },
 {
  "rank": 10,
  "name": "obra/superpowers",
  "url": "https://github.com/obra/superpowers",
  "lang": "Shell",
  "total_stars": 306603,
  "today_stars": 617,
  "desc": "superpowers：obra 的智能体技能框架与软件开发方法论——「An agentic skills framework & software development methodology that works」。智能体方法论的元老级项目，时隔近四个月（上次在榜 7-03）回归，累计 Star 306,603，今日榜单体量第二。"
 }
]$json$)
ON CONFLICT (report_date) DO UPDATE SET
 title = EXCLUDED.title,
 total_today = EXCLUDED.total_today,
 repo_count = EXCLUDED.repo_count,
 repos = EXCLUDED.repos;
