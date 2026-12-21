INSERT INTO trending_reports (report_date, title, total_today, repo_count, repos) VALUES
('2026-11-09', 'GitHub Trending 每日简报 · 2026-11-09', 7172, 9, $json$[
 {
  "rank": 1,
  "name": "sherlock-project/sherlock",
  "url": "https://github.com/sherlock-project/sherlock",
  "lang": "Python",
  "total_stars": 103706,
  "today_stars": 2373,
  "desc": "sherlock：跨社交网络按用户名侦查社交账号的开源 OSINT 工具——输入一个用户名，即可在数百个社交平台上并行查找同名账号。开源情报领域最知名的项目之一，本自动化记录中首次登榜并直接登顶涨幅榜，累计 Star 达 103,706（10 万+）。"
 },
 {
  "rank": 2,
  "name": "milind-soni/OpenMausBot",
  "url": "https://github.com/milind-soni/OpenMausBot",
  "lang": "TypeScript",
  "total_stars": 18321,
  "today_stars": 1439,
  "desc": "OpenMausBot：开源的 Grok Bot 替代品——自带一台供 Bot 使用的虚拟机（a virtual machine that bots can use），让 AI 机器人拥有可安全操作的完整运行环境。「给智能体一台电脑」赛道延续在榜，回归项目（上次 10-30），累计 Star 18,321。"
 },
 {
  "rank": 3,
  "name": "meta/astryx",
  "url": "https://github.com/meta/astryx",
  "lang": "TypeScript",
  "total_stars": 16947,
  "today_stars": 875,
  "desc": "astryx：Meta 开源的设计系统——在 Meta 内部生长八年、支撑 13,000+ 应用后走向开源（Beta）；提供 150+ 无障碍组件、品牌级主题、暗色模式与 CLI，基于 React 19 + StyleX 构建，API 与文档专为「人和 AI 智能体用同一套工具协同开发」而设计。Meta 官方新面孔首次登榜，累计 Star 16,947。"
 },
 {
  "rank": 4,
  "name": "vercel-labs/agent-browser",
  "url": "https://github.com/vercel-labs/agent-browser",
  "lang": "Rust",
  "total_stars": 47653,
  "today_stars": 815,
  "desc": "agent-browser：面向 AI 智能体的浏览器自动化 CLI——Vercel Labs 出品，让智能体像操控桌面一样操控浏览器。与上周登榜的 agent-desktop 同门，「给智能体一台电脑/浏览器」赛道继续扩张，新面孔首次登榜，累计 Star 47,653。"
 },
 {
  "rank": 5,
  "name": "anthropics/skills",
  "url": "https://github.com/anthropics/skills",
  "lang": "Python",
  "total_stars": 189699,
  "today_stars": 792,
  "desc": "skills：Anthropic 官方的智能体技能（Agent Skills）公共仓库——SKILL.md 开放标准的官方实现与示例集合，供 Claude 等智能体安装使用。继 mattpocock/skills（31 万）等社区技能库之后，「技能层」的官方源头仓库首次登榜，累计 Star 达 189,699（19 万）。"
 },
 {
  "rank": 6,
  "name": "ranxianglei/billion-context",
  "url": "https://github.com/ranxianglei/billion-context",
  "lang": "TypeScript",
  "total_stars": 5191,
  "today_stars": 460,
  "desc": "billion-context：LLM 上下文压缩插件——面向「月级长会话」（数十亿 token）设计：让 100K 的小上下文窗口撑起超长会话，并节省约 5 倍 token，「billion-context is all you need」。来自中国开发者的新面孔首次登榜，累计 Star 5,191。"
 },
 {
  "rank": 7,
  "name": "dsx-ai-factory/nvke",
  "url": "https://github.com/dsx-ai-factory/nvke",
  "lang": "Go",
  "total_stars": 870,
  "today_stars": 345,
  "desc": "nvke：NVIDIA Kubernetes Engine（NVKE）——英伟达官方出品、Preview 阶段的 GPU Kubernetes 管理面：平台团队把它装在自有裸金属 GPU 基础设施上，即可为客户创建并运营托管的 K8s 集群（每集群独立控制面与 etcd）。AI 算力基础设施新面孔首次登榜，累计 Star 870。"
 },
 {
  "rank": 8,
  "name": "google-deepmind/mujoco",
  "url": "https://github.com/google-deepmind/mujoco",
  "lang": "C++",
  "total_stars": 16445,
  "today_stars": 41,
  "desc": "MuJoCo：Multi-Joint dynamics with Contact——DeepMind 维护的通用多关节接触动力学物理仿真引擎，机器人学与强化学习研究的标准工具，对图形/仿真方向的读者亦有参考价值。老牌项目本自动化记录中首次登榜，累计 Star 16,445。"
 },
 {
  "rank": 9,
  "name": "anthropics/claude-quickstarts",
  "url": "https://github.com/anthropics/claude-quickstarts",
  "lang": "Python",
  "total_stars": 19457,
  "today_stars": 32,
  "desc": "claude-quickstarts：Anthropic 官方的 Claude API 快速上手项目集——一系列帮助开发者用 Claude API 快速构建可部署应用（含智能体应用）的官方示例库。官方新面孔首次登榜（今日 +32 为涨幅垫底，但原始榜单列第 4），累计 Star 19,457。"
 }
]$json$)
ON CONFLICT (report_date) DO UPDATE SET
 title = EXCLUDED.title,
 total_today = EXCLUDED.total_today,
 repo_count = EXCLUDED.repo_count,
 repos = EXCLUDED.repos;
