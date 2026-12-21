INSERT INTO trending_reports (report_date, title, total_today, repo_count, repos) VALUES
('2026-10-10', 'GitHub Trending 每日简报 · 2026-10-10', 29714, 11, $json$[
 {
  "rank": 1,
  "name": "morluto/rea",
  "url": "https://github.com/morluto/rea",
  "lang": "TypeScript",
  "total_stars": 51208,
  "today_stars": 14927,
  "desc": "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——分析原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"
 },
 {
  "rank": 2,
  "name": "boykopovar/AnyPS5",
  "url": "https://github.com/boykopovar/AnyPS5",
  "lang": "C++",
  "total_stars": 22970,
  "today_stars": 5868,
  "desc": "AnyPS5：把 PS5 可执行文件自动移植到 Linux 与 Windows 的工具。核心是一个 relinker——直接把可执行文件转换成目标平台的原生格式，并配套实现可动态链接的 PS5 系统 prx 库，因此完全不依赖模拟器、也不需要额外的运行时进程；图形链路上，着色器重编译器把 PS5 着色器翻译成 SPIR-V、交由 Vulkan 执行。项目声明已在本机以稳定 60fps 跑通一款 2D 平台游戏。"
 },
 {
  "rank": 3,
  "name": "storytold/artcraft",
  "url": "https://github.com/storytold/artcraft",
  "lang": "Rust",
  "total_stars": 11962,
  "today_stars": 3752,
  "desc": "ArtCraft：自称「艺术家的 IDE」，面向交互式 AI 图像与视频创作，主张「先搭场景，再生成」。在 2D 画布上做图层合成与蒙版重绘、在 3D 场景里布景打机位，把提示词变成可精确复现的「crafting」：文生图、提示词图像编辑（Nano Banana Pro、GPT Image 等）、图生 3D 网格、角色姿态与身份迁移、背景移除、图生视频，并允许在工作流内自由选择图像 / 视频模型。Rust 实现，提供桌面端下载与开源构建。"
 },
 {
  "rank": 4,
  "name": "cathrynlavery/diagram-design",
  "url": "https://github.com/cathrynlavery/diagram-design",
  "lang": "HTML",
  "total_stars": 48090,
  "today_stars": 1739,
  "desc": "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 44 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"
 },
 {
  "rank": 5,
  "name": "mattpocock/skills",
  "url": "https://github.com/mattpocock/skills",
  "lang": "Shell",
  "total_stars": 282996,
  "today_stars": 1687,
  "desc": "mattpocock/skills：面向「真正的工程师」的编码智能体技能集，直接取自作者本人的 .agents 目录——把资深工程师的工作习惯沉淀成可复用、可移植的智能体技能。"
 },
 {
  "rank": 6,
  "name": "anthropics/knowledge-work-plugins",
  "url": "https://github.com/anthropics/knowledge-work-plugins",
  "lang": "Python",
  "total_stars": 28369,
  "today_stars": 709,
  "desc": "Anthropic 官方开源的知识工作者插件集，为 Claude Cowork 打造（同时兼容 Claude Code）。每个插件把某一职能所需的「技能 + 连接器 + 斜杠命令 + 子智能体」打包在一起，开箱即用，更可按公司自己的工具、术语与流程改写。连接器横跨 Slack、Notion、Jira、HubSpot、Figma、Snowflake、Databricks、Microsoft 365 等。Apache-2.0。"
 },
 {
  "rank": 7,
  "name": "addyosmani/agent-skills",
  "url": "https://github.com/addyosmani/agent-skills",
  "lang": "JavaScript",
  "total_stars": 104111,
  "today_stars": 436,
  "desc": "addyosmani/agent-skills：面向 AI 编码智能体的「生产级」工程技能集，由知名前端工程师 Addy Osmani 维护，把可复用的工程实践固化为智能体可直接调用的技能。"
 },
 {
  "rank": 8,
  "name": "alibaba/open-code-review",
  "url": "https://github.com/alibaba/open-code-review",
  "lang": "Go",
  "total_stars": 45412,
  "today_stars": 326,
  "desc": "阿里巴巴开源的代码审查工具，主打「经受过阿里规模检验」：采用混合架构，把确定性流水线与 LLM 智能体结合起来——静态规则负责精确到行的确定性检查，LLM 智能体负责理解语义的审查意见。内置多语言规则集，覆盖空指针（NPE）、线程安全、XSS、SQL 注入等常见缺陷，兼容 OpenAI 与 Anthropic 接口。"
 },
 {
  "rank": 9,
  "name": "Robbyant/lingbot-map",
  "url": "https://github.com/Robbyant/lingbot-map",
  "lang": "Python",
  "total_stars": 17778,
  "today_stars": 110,
  "desc": "LingBot-Map（灵宝地图）：流式三维重建的「几何上下文 Transformer」，被标注为 ECCV 2026 最佳论文候选。它面向流式输入的 3D 重建任务，用几何先验与大模型注意力机制结合的方式恢复场景结构——对图形 / 三维视觉方向的读者具有直接参考价值。"
 },
 {
  "rank": 10,
  "name": "BerriAI/litellm",
  "url": "https://github.com/BerriAI/litellm",
  "lang": "Python",
  "total_stars": 60754,
  "today_stars": 95,
  "desc": "LiteLLM：一个 AI 网关 / 模型路由层，用「Rust 内核 + Python SDK」重写，主打更快更轻。统一以 OpenAI（或各家原生）格式调用 100 多个大模型 API，并内置成本追踪、护栏（guardrails）、负载均衡与日志；支持 Bedrock、Azure、OpenAI、Anthropic、Vertex AI、vLLM、NVIDIA NIM 等后端。"
 },
 {
  "rank": 11,
  "name": "twostraws/SwiftUI-Agent-Skill",
  "url": "https://github.com/twostraws/SwiftUI-Agent-Skill",
  "lang": "—",
  "total_stars": 5535,
  "today_stars": 65,
  "desc": "SwiftUI-Agent-Skill：由知名 Swift 教育者 Paul Hudson（twostraws）维护的 SwiftUI 智能体技能，让 Claude Code、Codex 等 AI 工具更懂 SwiftUI 的写法与最佳实践。"
 }
]$json$),
('2026-10-12', 'GitHub Trending 每日简报 · 2026-10-12', 35806, 8, $json$[
 {
  "rank": 1,
  "name": "morluto/rea",
  "url": "https://github.com/morluto/rea",
  "lang": "TypeScript",
  "total_stars": 113753,
  "today_stars": 25599,
  "desc": "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——覆盖原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"
 },
 {
  "rank": 2,
  "name": "boykopovar/AnyPS5",
  "url": "https://github.com/boykopovar/AnyPS5",
  "lang": "C++",
  "total_stars": 30591,
  "today_stars": 3952,
  "desc": "AnyPS5：把 PS5 可执行文件自动移植到 Linux 与 Windows 的工具。核心是一个 relinker——直接把可执行文件转换成目标平台的原生格式，并配套实现可动态链接的 PS5 系统 prx 库，因此完全不依赖模拟器、也不需要额外的运行时进程；图形链路上，着色器重编译器把 PS5 着色器翻译成 SPIR-V、交由 Vulkan 执行。项目声明已在本机以稳定 60fps 跑通一款 2D 平台游戏。"
 },
 {
  "rank": 3,
  "name": "storytold/artcraft",
  "url": "https://github.com/storytold/artcraft",
  "lang": "Rust",
  "total_stars": 18588,
  "today_stars": 2957,
  "desc": "ArtCraft：自称「艺术家的 IDE」，面向交互式 AI 图像与视频创作，主张「先搭场景，再生成」。在 2D 画布上做图层合成与蒙版重绘、在 3D 场景里布景打机位，把提示词变成可精确复现的「crafting」：文生图、提示词图像编辑（Nano Banana Pro、GPT Image 等）、图生 3D 网格、角色姿态与身份迁移、背景移除、图生视频，并允许在工作流内自由选择图像 / 视频模型。Rust 实现，提供桌面端下载与开源构建。"
 },
 {
  "rank": 4,
  "name": "cathrynlavery/diagram-design",
  "url": "https://github.com/cathrynlavery/diagram-design",
  "lang": "HTML",
  "total_stars": 50719,
  "today_stars": 1083,
  "desc": "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 44 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"
 },
 {
  "rank": 5,
  "name": "bilawalsidhu/gods-eye-view",
  "url": "https://github.com/bilawalsidhu/gods-eye-view",
  "lang": "JavaScript",
  "total_stars": 51979,
  "today_stars": 886,
  "desc": "gods-eye-view（上帝视角）：运行在浏览器里的「间谍卫星模拟器」，但数据是真的——在逼真的三维地球上做实时开源空间情报。项目把公开卫星轨道与遥感数据接进可自由漫游的 3D 场景，让读者直观看到「卫星此刻在看哪里」，对图形 / 可视化方向的读者直接可参考。"
 },
 {
  "rank": 6,
  "name": "lyogavin/airllm",
  "url": "https://github.com/lyogavin/airllm",
  "lang": "Jupyter Notebook",
  "total_stars": 36661,
  "today_stars": 548,
  "desc": "AirLLM：用单张 4GB 显存 GPU 跑 70B 大模型的推理方案。核心思路是分层流式加载——把一个上百 GB 的模型按层切分，推理时逐层载入显存、算完即释放，从而把显存占用从「装下整个模型」降到「装下最大的一层」，无需量化、无需多卡即可在消费级硬件上完成大模型推理。"
 },
 {
  "rank": 7,
  "name": "chrislgarry/Apollo-11",
  "url": "https://github.com/chrislgarry/Apollo-11",
  "lang": "Assembly",
  "total_stars": 74345,
  "today_stars": 466,
  "desc": "Apollo-11：阿波罗 11 号制导计算机（AGC）指令舱与登月舱的原始汇编源码存档。这份由 MIT 仪器实验室编写的代码把人类第一次送上月球，是软件工程史上被引用最多的汇编程序之一；仓库还附有 AGC 汇编器的复刻与解读材料。"
 },
 {
  "rank": 8,
  "name": "pytorch/pytorch",
  "url": "https://github.com/pytorch/pytorch",
  "lang": "Python",
  "total_stars": 104587,
  "today_stars": 315,
  "desc": "PyTorch：Python 中的张量计算与动态神经网络库，具备强大的 GPU 加速能力——当今大模型训练与推理生态的事实标准底层框架。"
 }
]$json$),
('2026-10-13', 'GitHub Trending 每日简报 · 2026-10-13', 55403, 9, $json$[
 {
  "rank": 1,
  "name": "morluto/rea",
  "url": "https://github.com/morluto/rea",
  "lang": "TypeScript",
  "total_stars": 167725,
  "today_stars": 45327,
  "desc": "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——覆盖原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"
 },
 {
  "rank": 2,
  "name": "storytold/artcraft",
  "url": "https://github.com/storytold/artcraft",
  "lang": "Rust",
  "total_stars": 22677,
  "today_stars": 4095,
  "desc": "ArtCraft：自称「艺术家的 IDE」，面向交互式 AI 图像与视频创作，主张「先搭场景，再生成」。在 2D 画布上做图层合成与蒙版重绘、在 3D 场景里布景打机位，把提示词变成可精确复现的「crafting」：文生图、提示词图像编辑（Nano Banana Pro、GPT Image 等）、图生 3D 网格、角色姿态与身份迁移、背景移除、图生视频，并允许在工作流内自由选择图像 / 视频模型。Rust 实现，提供桌面端下载与开源构建。"
 },
 {
  "rank": 3,
  "name": "cathrynlavery/diagram-design",
  "url": "https://github.com/cathrynlavery/diagram-design",
  "lang": "HTML",
  "total_stars": 52910,
  "today_stars": 2081,
  "desc": "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 44 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"
 },
 {
  "rank": 4,
  "name": "bilawalsidhu/gods-eye-view",
  "url": "https://github.com/bilawalsidhu/gods-eye-view",
  "lang": "JavaScript",
  "total_stars": 53974,
  "today_stars": 1895,
  "desc": "gods-eye-view（上帝视角）：运行在浏览器里的「间谍卫星模拟器」，但数据是真的——在逼真的三维地球上做实时开源空间情报。项目把公开卫星轨道与遥感数据接进可自由漫游的 3D 场景，让读者直观看到「卫星此刻在看哪里」，对图形 / 可视化方向的读者直接可参考。"
 },
 {
  "rank": 5,
  "name": "lyogavin/airllm",
  "url": "https://github.com/lyogavin/airllm",
  "lang": "Jupyter Notebook",
  "total_stars": 37671,
  "today_stars": 879,
  "desc": "AirLLM：用单张 4GB 显存 GPU 跑 70B 大模型的推理方案。核心思路是分层流式加载——把一个上百 GB 的模型按层切分，推理时逐层载入显存、算完即释放，从而把显存占用从「装下整个模型」降到「装下最大的一层」，无需量化、无需多卡即可在消费级硬件上完成大模型推理。"
 },
 {
  "rank": 6,
  "name": "Alishahryar1/free-claude-code",
  "url": "https://github.com/Alishahryar1/free-claude-code",
  "lang": "Python",
  "total_stars": 59357,
  "today_stars": 626,
  "desc": "Free Claude Code（FCC）：把 Claude Code、Codex、VSCode、Pi、OpenCode 等 11 种编码智能体（harness）接到统一的模型目录上——聚合 61 家「符合服务条款」的免费 / 付费 / 订阅 / 本地模型提供商，每月 1.3B+ 免费 token；同一会话内可自由切换提供商与模型，提供商故障时自动 fallback 到下一个已配置模型而无需重开会话；支持浏览器原生 Code 会话、终端 / 桌面 / IDE / 手机多端接入与本地 Whisper 语音输入。项目强调遵守各提供商 ToS（不再被允许的集成即移除），AGPL-3.0 许可。"
 },
 {
  "rank": 7,
  "name": "mksglu/context-mode",
  "url": "https://github.com/mksglu/context-mode",
  "lang": "TypeScript",
  "total_stars": 27451,
  "today_stars": 246,
  "desc": "Context Mode：面向 AI 编码智能体的上下文窗口优化 MCP 服务。每次 MCP 工具调用的原始返回（一个 Playwright 快照 56 KB、20 个 GitHub issue 59 KB）会把上下文窗口迅速吃满，压缩对话时智能体又会忘记正在编辑的文件与进行中的任务。Context Mode 用沙箱工具把原始数据挡在上下文之外（实测 315 KB 压到 5.4 KB、缩减 98%），跨会话持久化任务记忆，并通过 MCP + hooks 在 17 个平台上强制路由。曾登 Hacker News 第一（570+ 分）。"
 },
 {
  "rank": 8,
  "name": "open-webui/open-webui",
  "url": "https://github.com/open-webui/open-webui",
  "lang": "Python",
  "total_stars": 155205,
  "today_stars": 157,
  "desc": "Open WebUI：用户友好的自托管 AI 界面，支持 Ollama、OpenAI API 等多种后端——本地大模型生态中最流行的 Web 前端之一，提供类 ChatGPT 的对话体验、多模型管理与丰富的扩展能力。"
 },
 {
  "rank": 9,
  "name": "microsoft/BitNet",
  "url": "https://github.com/microsoft/BitNet",
  "lang": "C++",
  "total_stars": 40968,
  "today_stars": 97,
  "desc": "BitNet：微软官方的 1-bit 大模型（BitNet b1.58）推理框架。围绕 1-bit / 1.58-bit 量化大模型构建的原生推理实现，让大模型以极低的计算与内存开销在普通硬件上运行，是大模型端侧 / 低成本推理方向的代表性官方实现。"
 }
]$json$),
('2026-10-14', 'GitHub Trending 每日简报 · 2026-10-14', 67642, 9, $json$[
 {
  "rank": 1,
  "name": "morluto/rea",
  "url": "https://github.com/morluto/rea",
  "lang": "TypeScript",
  "total_stars": 214568,
  "today_stars": 54679,
  "desc": "REA（Reverse Engineer Anything）：面向逆向工程的统一 MCP 服务，让智能体从应用行为一路分析到原生二进制——覆盖原生二进制、JavaScript / Electron 应用、.NET 程序集与网站，「看到一个喜欢的功能，就顺着理解到二进制级别」。它能在没有源码的情况下检查应用、解释功能如何实现、给出证据，并在你自己的项目里复刻一版；分析全部在本地运行，每条结论都附带证据与局限性说明。原生分析可复用本机已装的 Hopper 或 Ghidra，纯静态 JavaScript 分析则不需要任何反汇编引擎。MIT 许可，要求 Node.js 22+。"
 },
 {
  "rank": 2,
  "name": "storytold/artcraft",
  "url": "https://github.com/storytold/artcraft",
  "lang": "Rust",
  "total_stars": 26168,
  "today_stars": 4081,
  "desc": "ArtCraft：自称「艺术家的 IDE」，面向交互式 AI 图像与视频创作，主张「先搭场景，再生成」。在 2D 画布上做图层合成与蒙版重绘、在 3D 场景里布景打机位，把提示词变成可精确复现的「crafting」：文生图、提示词图像编辑（Nano Banana Pro、GPT Image 等）、图生 3D 网格、角色姿态与身份迁移、背景移除、图生视频，并允许在工作流内自由选择图像 / 视频模型。Rust 实现，提供桌面端下载与开源构建。"
 },
 {
  "rank": 3,
  "name": "bilawalsidhu/gods-eye-view",
  "url": "https://github.com/bilawalsidhu/gods-eye-view",
  "lang": "JavaScript",
  "total_stars": 55685,
  "today_stars": 1961,
  "desc": "gods-eye-view（上帝视角）：运行在浏览器里的「间谍卫星模拟器」，但数据是真的——在逼真的三维地球上做实时开源空间情报。项目把公开卫星轨道与遥感数据接进可自由漫游的 3D 场景，让读者直观看到「卫星此刻在看哪里」，对图形 / 可视化方向的读者直接可参考。"
 },
 {
  "rank": 4,
  "name": "cathrynlavery/diagram-design",
  "url": "https://github.com/cathrynlavery/diagram-design",
  "lang": "HTML",
  "total_stars": 54460,
  "today_stars": 1815,
  "desc": "diagram-design：面向 Claude Code、Codex、GitHub Copilot、Cursor、Factory Droid 与 Pi 的「编辑部级」示意图设计技能。内置 44 种图表类型，产出零依赖、自包含的 HTML + SVG——无阴影，也没有千篇一律的 Mermaid 味。"
 },
 {
  "rank": 5,
  "name": "debpalash/VoiceStudio",
  "url": "https://github.com/debpalash/VoiceStudio",
  "lang": "Python",
  "total_stars": 63874,
  "today_stars": 1748,
  "desc": "VoiceStudio：开源、完全本地化的 ElevenLabs 替代方案——语音克隆、音色设计、视频配音、听写、转写与有声书制作，支持 646 种语言。全部推理在本地完成，隐私不出设备，是本地语音 AI 方向功能覆盖最全的开源实现之一。"
 },
 {
  "rank": 6,
  "name": "xtool-org/xtool",
  "url": "https://github.com/xtool-org/xtool",
  "lang": "Swift",
  "total_stars": 9632,
  "today_stars": 1198,
  "desc": "xtool：跨平台 Xcode 替代方案——在 Linux / WSL / macOS 上用开放标准复刻 Xcode 核心能力：把 SwiftPM 包构建成 iOS 应用、签名并安装到设备、以编程方式对接 Apple Developer Services，配套 xtool new / dev / devices / install / launch 等完整 CLI 与可嵌入的 XKit 库。让 iOS 开发摆脱「必须有 Mac + Xcode」的束缚，对 CI 与异构开发环境尤其友好。"
 },
 {
  "rank": 7,
  "name": "lyogavin/airllm",
  "url": "https://github.com/lyogavin/airllm",
  "lang": "Jupyter Notebook",
  "total_stars": 38433,
  "today_stars": 1001,
  "desc": "AirLLM：用单张 4GB 显存 GPU 跑 70B 大模型的推理方案。核心思路是分层流式加载——把一个上百 GB 的模型按层切分，推理时逐层载入显存、算完即释放，从而把显存占用从「装下整个模型」降到「装下最大的一层」，无需量化、无需多卡即可在消费级硬件上完成大模型推理。"
 },
 {
  "rank": 8,
  "name": "mksglu/context-mode",
  "url": "https://github.com/mksglu/context-mode",
  "lang": "TypeScript",
  "total_stars": 28403,
  "today_stars": 969,
  "desc": "Context Mode：面向 AI 编码智能体的上下文窗口优化 MCP 服务。每次 MCP 工具调用的原始返回（一个 Playwright 快照 56 KB、20 个 GitHub issue 59 KB）会把上下文窗口迅速吃满，压缩对话时智能体又会忘记正在编辑的文件与进行中的任务。Context Mode 用沙箱工具把原始数据挡在上下文之外（实测 315 KB 压到 5.4 KB、缩减 98%），跨会话持久化任务记忆，并通过 MCP + hooks 在 17 个平台上强制路由。曾登 Hacker News 第一（570+ 分）。"
 },
 {
  "rank": 9,
  "name": "vercel-labs/skills",
  "url": "https://github.com/vercel-labs/skills",
  "lang": "TypeScript",
  "total_stars": 34659,
  "today_stars": 190,
  "desc": "vercel-labs/skills：开放智能体技能（Agent Skills）生态的官方 CLI——一条 `npx skills add owner/repo` 即可把技能装进 OpenCode、Claude Code、Codex、Cursor 等 75+ 种编码智能体；`npx skills use` 无需安装即可生成技能提示词并拉起对应智能体，支持 GitHub / GitLab / Azure Repos / 任意 git URL / 本地路径等来源，MIT 许可。技能生态正成为智能体工具链的事实标准，这个 CLI 是它的「包管理器」。"
 }
]$json$)
ON CONFLICT (report_date) DO UPDATE SET
  title = EXCLUDED.title,
  total_today = EXCLUDED.total_today,
  repo_count = EXCLUDED.repo_count,
  repos = EXCLUDED.repos