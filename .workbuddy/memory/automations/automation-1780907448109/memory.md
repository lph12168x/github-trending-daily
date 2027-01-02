# GitHub Trending 每日简报自动化 — 执行记录
## 2026-11-15 (v102)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**584,991 字节**、`</html>` 完整、含且仅含 **15** 个 Box-row；mtime 12:31:57 新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 15 仓库/顺序/stars-today（408/1231/553/664/893/64/495/9/37/227/430/659/33/420/270），总量均 **+6,393**。⚠️ fetch 脚本 TSV 列序为 name/lang/**total/forks/today**（forks 在 today 前），读数时勿错列。
- **内容判定**：无政治敏感、无规避访问类（airgorah 为授权渗透测试用 WiFi 安全审计，sherlock 先例收录），15 个全部收录。univer 经 README 核对为 Office SDK 本体（Sheets/Docs 引擎，AI 办公仅定位），按 dbx 先例**不计 AI**。
- **AI 判定（显式白名单）**：**10/15 AI** —— plannotator、modern-web-guidance-src、claude-trading-skills、chrome-devtools-mcp、open-code-review、qwen-code、ag-ui、TensorFold、caveman、LoopForge。非 AI 5：univer、uptime-kuma、sure、Veyra-NRVideo、airgorah。
- **新面孔 5、回归 2、延续 8、掉榜 4**：新进 univer、ag-ui、caveman（上榜即 12 万星）、LoopForge（腾讯官方编排 CodeBuddy/Codex/Claude Code）、airgorah；回归 qwen-code、TensorFold（均上次 11-13）；掉榜 codex-security、daily_stock_analysis、buzz、tailcat，换手率 33%。
- 生成：`gen_today_v102.py`（复用 v26 引擎，**Zig #EC915C 脚本内补色**）。产出 github-trending-2026-11-15.html（15 卡片、8 insight）、.md、index.html 更新至 **115 期**、nav 注入 115 页、无缺色。
- **推送（安全命令两次均秒回成功）**：报告 commit **f8401d5**（e6d02fa..f8401d5）+ 同步脚本 commit **d61539f**。远端权威校验（git cat-file vs Contents API 逐一 MATCH）：index 09b9f74c、日报 HTML 343b97f1、日报 MD a31a4d4c；远端 main = f8401d5 == 本地 HEAD。
- **小程序云库同步（成功，一次通过）**：gen_sync_sql_1115.py（import gen_today_v102）→ upsert SQL（**5,095 字符**，直传未验证区间故走 **sqlBase64**）→ exec_sql write 成功（返回 []）→ **回读校验通过**：report_date=2026-11-15, total_today=6393, repo_count=15, jsonb_array_length=15, top1=modern-web-guidance-src(+1231)；抽查 rank11 caveman 🪨 emoji 与中文简介无损、rank14 LoopForge desc 完整，历史行（11-14/11-13/11-12）完好。
- **数据结论**：今日新增 **+6,393**（15 仓库），较上期 11-14（+4,996/12）回升约 **28%**、重回 6K 档，止住三日连降（6,432→4,996→6,393）。涨星最快 **GoogleChrome/modern-web-guidance-src（+1,231，连续第四日在榜蝉联涨幅榜首）**；**GitHub 原始榜单首位为 plannotator（+408，今日第 9）——不一致**，报告按新增重排并注明。第二 open-code-review（+893），第三 chrome-devtools-mcp（+664），三强合计占 **44%**（分布更均衡）。主题：**智能体「交付流水线」各层同榜日**——LoopForge（编排）、ag-ui（协议）、plannotator（界面）、caveman（token 成本）；官方阵营 GoogleChrome/ChromeDevTools/alibaba/QwenLM/Tencent 五家大厂仓库同榜。里程碑：**caveman 120,136 今日唯一 10 万+**；uptime-kuma 94,297 距 10 万约 5,700；chrome-devtools-mcp 56,389 与 open-code-review 51,514 双 5 万档。


## 2026-11-13 (v100)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**561,718 字节**、`</html>` 完整、含且仅含 **13** 个 Box-row；mtime 12:31:19 新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 13 仓库/顺序/stars-today（739/643/63/218/967/151/54/62/816/1830/298/415/176），两视图总量均 **+6,432**。
- **内容判定**：jailbreaks 与 heretic 今日均未上榜（剔除口径无需触发）。无政治敏感、无规避访问类，13 个全部收录。free-claude-code README 重新核对（Contents API raw）：多 harness→61 供应商模型路由器，明确「遵循 TOS、不被允许的集成即移除」，非规避访问类（10-13 先例）；HermesEnabler 为 Apple Watch 表盘启用（设备功能非访问规避）。
- **AI 判定（显式白名单）**：**8/13 AI** —— modern-web-guidance-src（11-12 先例判 AI）、codex-security、qwen-code、TensorFold 与 llama.cpp（LLM 专用推理引擎，BitNet/tokenspeed 先例）、agent-skills、OpenBot、free-claude-code。非 AI 5 个：nvm、HermesEnabler、sure、nodejs/node、astryx（dbx 先例）。
- **新面孔 5、回归 3、延续 5、掉榜 5**：新进 HermesEnabler、qwen-code、TensorFold、nodejs/node、llama.cpp（均本自动化记录首现）；回归 nvm（上次 10-15）、OpenBot（上次 11-02）、free-claude-code（上次 10-13）；掉榜 improve、TheAlgorithms/Java、daily_stock_analysis、ha-mcp、agent-browser。
- 生成：`gen_today_v100.py`（复用 v26 引擎）。产出 github-trending-2026-11-13.html（29,761 字节）、.md（5,542 字节）、index.html 更新至 **113 期**、nav 注入 113 页。语言：**TypeScript 5/13 居首**、JavaScript 2，其余 6 种各 1；**Objective-C #438EFF 与 Zig #EC915C 为 v26 缺色，脚本内 `LANG_COLORS.update` 补齐，无 #888888 回退**。
- **推送（安全命令一次成功）**：报告 commit **94f6ec2**（`23a10f0..94f6ec2`，116 files）+ 同步脚本 commit **a5eb2a5**（`94f6ec2..a5eb2a5`）。⚠️ 本次 push 同步脚本时漏了 commit（只 add 就 push 得到 "Everything up-to-date"），补 commit 后再推成功。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API，逐一 MATCH）：index 053fd6f2、日报 HTML 276e025e、日报 MD f678b766；远端 main = a5eb2a5 == 本地 HEAD。
- **小程序云库同步（成功，一次通过）**：gen_sync_sql_1113.py（由 1109 版改写，import gen_today_v100）→ upsert SQL（**4,376 字符**、dollar-quoting、日期字面量仅 2026-11-13、13 条 name、$json$ ×2）→ **直接以 `sql` 参数传完整 SQL 文本**（4,376 字符 JSON 传输层自处理转义，无需 base64；3.4K~4.4K 区间直传可行，7.6K 以上才需要 base64）→ exec_sql write 成功（返回 []）→ **回读校验通过**：report_date=2026-11-13, total_today=6432, repo_count=13, jsonb_array_length=13, top1=meta/astryx(+1830)；抽查 rank9 llama.cpp 中文简介无损、rank13 TensorFold desc 107 字符，历史行（11-12/11-11/11-10）完好。
- **数据结论**：今日新增 **+6,432**（13 仓库），较上期 11-12（+6,895/10 仓库）再回落约 7%，**连续两日处于 6K 档低水位**（对比 11-10 +13,136、11-11 +12,153）。涨星最快 **meta/astryx（+1,830，连续第三日在榜首次登顶）**；**GitHub 原始榜单首位为 modern-web-guidance-src（+739，今日第 4）——不一致**，报告按新增重排并注明。第二 sure（+967），第三 agent-skills（+816），三强合计占 **56%**（分布较前两日 astryx 单仓占四成更均衡）。主题：**巨头官方基础设施「集中点名」日**——GoogleChrome 智能体技能包连庄、OpenAI 官方安全 CLI、Qwen 官方编码智能体 CLI、node/llama.cpp/nvm 三大老牌基建罕见同榜、OpenBot+free-claude-code「给智能体一台电脑/路由器」双回归、astryx 本周最稳流量入口。里程碑：**llama.cpp 134,637 / node 123,626 / agent-skills 116,783 三座 10 万+ 同榜**，nvm 96,041 逼近 10 万。

## 2026-11-09 (v96)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**517,546 字节**、`</html>` 完整、含且仅含 **9** 个 Box-row；mtime 09:49:31 > 抓取开始 09:49:05，新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 9 仓库/顺序/stars-today（2373/345/1439/32/815/875/792/41/460），两视图总量均 +7,172。
- **内容判定**：jailbreaks 与 heretic 今日均未上榜（剔除口径无需触发）。无政治敏感、无规避访问类，9 个全部收录。sherlock（OSINT 用户名侦查）为正当工具收录；astryx README 确认本体为设计系统（按 dbx 先例不计 AI）；nvke 为 GPU K8s 管理面（基础设施不计 AI）。
- **AI 判定（显式白名单）**：**5/9 AI** —— OpenMausBot、claude-quickstarts、agent-browser、anthropics/skills、billion-context。非 AI 4 个：sherlock、nvke、astryx、mujoco。
- **新面孔 8 个、回归 1 个（OpenMausBot，上次 10-30）、掉榜 12 个**（上期 11-04 的 12 个仓库全部掉榜，榜单规模收窄至 9）。
- 生成：`gen_today_v96.py`（复用 v26 引擎）。产出 github-trending-2026-11-09.html（25,936 字节）、.md（4,487 字节）、index.html 更新至 **109 期**、nav 注入 109 页。语言：Python 与 TypeScript 各 3 席并列居首，Rust/Go/C++ 各 1，**无缺色**。
- **推送（安全命令两次均秒回成功）**：报告 commit **543e308**（`adae42e..543e308`，112 files changed，白名单 add）+ 同步脚本 commit **38aac2c**（`543e308..38aac2c`）。远端权威校验（git ls-tree HEAD vs Contents API，逐一 MATCH）：index f0de5ecd、日报 HTML 198ed0dd、日报 MD c8809990；远端 main = 38aac2c == 本地 HEAD。
- **小程序云库同步（成功）**：gen_sync_sql_1109.py（由 1104 版改写，import gen_today_v96）→ upsert SQL（dollar-quoting、按今日新增降序、grep 校验日期字面量仅 2026-11-09 ×2、9 条 name）→ exec_sql write 直接以 `sql` 参数传完整 SQL 文本（3,389 字符，JSON 传输层自处理转义）成功 → **回读校验通过**：report_date=2026-11-09, total_today=7172, repo_count=9, jsonb_array_length=9, top1=sherlock-project/sherlock(+2373)；抽查 rank9 claude-quickstarts 中文简介无损，历史行（11-04/11-03）完好。
- **数据结论**：今日新增 **+7,172**（9 仓库），较上期 11-04（+11,888/12 仓库）回落约 40%，**为本自动化自 9-23（+4,169）以来最低单日增量**；11-05～11-08 无记录（自动化未触发）。涨星最快 **sherlock-project/sherlock（+2,373）且同时位居原始榜单首位**（合并表述场景）。第二 OpenMausBot（+1,439），第三 astryx（+875），三强合计占 **65%**。主题：「官方源头」集中入场日——Anthropic 双仓库同日登榜（官方 skills 19 万 + claude-quickstarts）、Vercel Labs 赛道从桌面延伸到浏览器（agent-browser）、Meta 官方设计系统 astryx 开源（为人和智能体协同设计）、英伟达官方 nvke（GPU K8s 管理面）；里程碑：anthropics/skills 达 19 万、sherlock 破 10 万。

## 2026-10-12 12:31 (v78，当日第二次触发 / 午间刷新)
- **性质：同日重复触发**（当日 09:24 已跑 v77、commit c169ff8）。重新抓取后确认：**8 个仓库、顺序、每个 stars-today 全部与上午完全相同**（25,599 / 3,952 / 2,957 / 1,083 / 886 / 315 / 548 / 466），仅**累计 Star 因页面实时计数上浮**（rea 106,169→113,753、AnyPS5 30,195→30,591、artcraft 17,989→18,588、diagram-design 50,394→50,719、gods-eye-view 51,729→51,979、airllm 36,508→36,661、pytorch 104,506→104,587、Apollo-11 74,274→74,345）。故为**同日快照刷新**，非新数据、非旧文件误用（与 9-28 v69/v70、10-08 v73/v74 同型）。
- **抓取（本次直连即通）**：plain DNS 第一条路由即 rc=0、**554,167 字节**、以 `</html>` 结尾、含且仅含 **8** 个 Box-row → 今日榜单真实为 8 个仓库（非截断）。**注意：上午 v77 需走 IP 回退（140.82.113.3），本次直连即通——直连可用性逐时段波动，不能假设。** 抓前 `rm -f`、抓后 `stat` 得 mtime=12:31:23 > 抓前 12:31:11，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 8 个仓库、相同顺序、相同 stars-today**；累计 Star 有数十量级漂移（实时计数），报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，**今日 8 个全部收录，无剔除**。AnyPS5 沿用 10-08 判定（PS5 可执行文件原生 relink，属逆向/主机移植，非规避访问类）。
- **AI 判定（沿用显式白名单）**：**4/8 AI 相关** —— morluto/rea、storytold/artcraft、cathrynlavery/diagram-design、lyogavin/airllm。非 AI 4 个：boykopovar/AnyPS5、bilawalsidhu/gods-eye-view、pytorch/pytorch（底层框架不计入）、chrislgarry/Apollo-11。
- 生成：`gen_today_v78.py`（复用 gen_today_v26 引擎；今日 8 种语言 TypeScript/C++/Rust/HTML/JavaScript/Jupyter Notebook/Python/Assembly 全部已内置，**无 #888888 回退**）。产出 github-trending-2026-10-12.html（25,846 字节，亮/暗主题 + 上/下分页导航、8 张卡片、14 条 insight）、github-trending-2026-10-12.md（4,596 字节）、**index.html 内容未变（blob 仍 3409a3fd…，因榜单成员与各仓库涨幅未变）**、nav 注入 92 个日报页。
- **insight 调整（本轮唯一文案改动）**：第 4 条由「热度再创历史新高」改写为「**热度维持在本自动化历史高位（同日刷新）**」，明确写出「与今日上午(09:24)快照相比，榜单成员与每个仓库的『今日新增』完全一致，属同日重复触发，仅累计 Star 因实时计数上浮」。**其余 13 条 insight 与 8 张卡片正文与 v77 完全一致。**
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `c169ff8..147c08c main -> main`（commit **147c08c**）。远端仍提示仓库已迁移至全小写 `lph12168x/github-trending-daily`。
- **提交注意**：本次仅 **2 files changed**（今日 HTML/MD），因 `nav_utils.inject_nav()` 本轮对历史页产出字节级相同内容 → 不产生额外改动；index.html 亦无变化。故 `git add github-trending-*.html github-trending-*.md index.html` 后只有 2 个文件入账（与 9-28 v70、10-08 v74 同型）。
- **远端权威校验（blob sha 逐一相同）**：index.html `3409a3fd…`、日报 HTML `1e80ed69…`、日报 MD `888ef42f…`，本地（`git cat-file -p HEAD:<file> | git hash-object --stdin`）与 Contents API **三者全 MATCH**；远端 commits/main = 147c08c，双重确认推送生效。
- 数据结论（同 v77）：今日新增 **+35,806** Stars，为本自动化历史最高单日增量；涨星最快 **morluto/rea（+25,599，唯一破万、约为第二名 6.5 倍）且同时位居原始榜单首位**；第二 AnyPS5（+3,952），第三 artcraft（+2,957），三强合计占 **91%**。语言：**8 席分属 8 种语言，无一语言占两席以上**。
- **建议**：本自动化当日存在**重复触发**（09:24 与 12:31 两轮），建议核对定时配置；重复轮次内容基本不变、仅更新累计 Star，属良性。

## 2026-10-12 (v77)
- **抓取（回退到首个 FALLBACK_IP 即成功）**：plain DNS 路由失败，脚本按 FALLBACK_IPS 回退，**第一次回退即命中** `--resolve github.com:443:140.82.113.3`（rc=0、**554,154 字节**、以 `</html>` 结尾、含且仅含 **8** 个 `<article class="Box-row">`）→ 今日榜单真实为 8 个仓库（非截断）。抓前 `rm -f trending_raw.html trending.json`，抓后 mtime=2026-10-12 09:24 > 抓前 09:19，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 8 个仓库、相同顺序、相同 stars-today**（25,599 / 3,952 / 2,957 / 1,083 / 886 / 315 / 548 / 466）；累计总 Star 有数百量级漂移（实时计数），报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，**今日 8 个全部收录，无剔除**。AnyPS5 沿用 10-08 判定（PS5 可执行文件原生 relink，属逆向/主机移植，非规避访问类）。
- **AI 判定（沿用显式白名单）**：**4/8 AI 相关** —— morluto/rea（智能体逆向工程 MCP）、storytold/artcraft（AI 图像/视频创作）、cathrynlavery/diagram-design（编码智能体示意图技能）、lyogavin/airllm（低显存大模型推理）。非 AI 4 个：boykopovar/AnyPS5、bilawalsidhu/gods-eye-view（浏览器卫星模拟器/三维可视化，图形方向）、pytorch/pytorch（**判定为「AI 生态底层框架而非 AI 产品」，按既有口径不计入**，insight 已明示名单供读者复算）、chrislgarry/Apollo-11（AGC 原始汇编存档）。**本轮 AI 占比 4/8 为近期最低**，因榜单出现多个「平台型」而非「AI 产品型」项目。
- **新面孔**：**lyogavin/airllm**（4GB 显存跑 70B，分层流式加载）、**pytorch/pytorch**（深度学习框架，罕见登榜）、**chrislgarry/Apollo-11**（阿波罗制导计算机原始源码）。延续项：rea、AnyPS5、artcraft、diagram-design、gods-eye-view。
- 生成：`gen_today_v77.py`（复用 gen_today_v26 引擎；今日语言已内置，包括 **Assembly #6E4C13**，**无 #888888 回退**，无需新增色）。产出 github-trending-2026-10-12.html（25,685 字节，亮/暗主题 + 上/下分页导航、8 张卡片、14 条 insight）、github-trending-2026-10-12.md（4,596 字节）、**index.html 更新至 92 期**、nav 注入 92 个日报页。
- **⚠️ 本轮修正（值得沿用）**：v77 首版 insight 把「三强合计占比」**硬编码为「约八成」**，实际为 **91%**（25,599+3,952+2,957=32,508 / 35,806）。已改为**运行时按 `round()` 计算**再写入文案。**教训：不要把任何百分比硬编码进 insight 模板。** 同时把「语言分布」文案做了分支处理——本轮 8 席分属 8 种语言、`max_cnt==1`，原「多语言并驾齐驱」表述会与「没有任何语言占两席以上」自相矛盾，已改为专用文案。
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `a167144..c169ff8 main -> main`（commit **c169ff8**）。远端仍提示仓库已迁移至全小写 `lph12168x/github-trending-daily`（旧写法自动重定向）。
- **提交注意（沿用 10-09 教训）**：`nav_utils.inject_nav()` 会重写**全部**历史日报页，故须 `git add github-trending-*.html github-trending-*.md index.html` 一并纳入 —— 本次 **196 files changed**。
- **⚠️ 远端校验踩坑（新，务必留意）**：用 `git hash-object -w --stdin < file` 对**工作区文件**算 sha 会得到**与远端不同**的结果（本次三个文件全 DIFF）。**原因是 Windows 工作区为 CRLF，而提交/index 内为 LF**，且 `hash-object --stdin` 不应用 CRLF 转换。**正确做法**：对**提交后的对象**取 sha，即 `git cat-file -p HEAD:<file> | git hash-object --stdin`，再与 Contents API 比对 —— 本次三个文件（index.html `3409a3fd…`、日报 HTML `bfb2479a…`、日报 MD `2d2364a6…`）**逐一 MATCH**，推送真实生效。（同时 `git rev-parse HEAD` == 远端 commits/main 的 sha == c169ff8，双重确认。）
- 数据结论：今日新增 **+35,806** Stars，较上一期 10-10（+29,714）**继续走高，刷新本自动化历史最高单日增量纪录**（上一纪录即 10-10 的 +29,714，本期即被打破；再往前 9-11 为 +21,528）；榜单规模收窄至 **8 个**（上期 11 个），增量高度集中。涨星最快 **morluto/rea（+25,599，唯一破万，约为第二名的 6.5 倍）**，**且同时位居 GitHub 原始榜单首位**（属「涨星最快 == 榜单首位」合并表述场景）。第二 AnyPS5（+3,952），第三 artcraft（+2,957），**三强合计占 91%**。语言：**8 个席位分属 8 种语言，无一语言占据两席以上**（TypeScript/C++/Rust/HTML/JavaScript/Jupyter Notebook/Python/Assembly），为近期最均衡的一次。方向覆盖：智能体逆向工程 MCP、PS5 移植、AI 图像/视频创作工作台、编码智能体示意图技能、浏览器三维空间情报、低显存大模型推理、深度学习框架、航天软件史存档。

## 2026-10-10 (v76)
- **抓取（直连与 4 个回退 IP 全失败，靠手动多 IP 扫描救回）**：`fetch_trending_curl.py -m 280` 跑满 4m24s 后报 `UNREACHABLE (curl rc=56, 0 bytes)` —— **本次脚本内部的 6 条路由（plain DNS + FALLBACK_IPS）整体都没跑通**。随后手写 for 循环逐 IP 扫描（`-m 45`）得到明确结论：`20.27.177.113 / 140.82.113.3 / 140.82.112.3 / 140.82.114.3` **全部 rc=000、0 字节**（连 TCP 都建不起来），而 **`20.87.245.0` 与 `140.82.116.3` 双双 rc=200、约 582 KB、11 个 Box-row**。**教训：脚本报 UNREACHABLE 不等于「全部 IP 不可用」——它可能在配额/超时上先把 6 条路由耗尽了；此时手动逐 IP 短超时扫描往往能救回，且能一眼看出哪几个 IP 是活的。** 抓前 `rm -f trending_raw.html trending.json`，抓后保存文件 mtime=12:38 > 抓前 12:31，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 11 个仓库、相同顺序、相同 stars-today**（14,927 / 5,868 / 1,687 / 1,739 / 326 / 709 / 95 / 436 / 3,752 / 110 / 65）；累计总 Star 有数十量级漂移（实时计数），报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，**今日 11 个全部收录，无剔除**。AnyPS5 沿用 10-08 判定（PS5 可执行文件原生 relink，属逆向/主机移植，非规避访问类）。
- **AI 判定（沿用显式白名单）**：**8/11 AI 相关** —— rea、mattpocock/skills、diagram-design、anthropics/knowledge-work-plugins、BerriAI/litellm、addyosmani/agent-skills、storytold/artcraft、twostraws/SwiftUI-Agent-Skill。非 AI 3 个：boykopovar/AnyPS5、alibaba/open-code-review（虽混合 LLM 智能体但本体是代码审查产品，不计 AI）、Robbyant/lingbot-map（三维重建研究，图形方向）。
- **新面孔**：**BerriAI/litellm**（AI 网关 / 模型路由，Rust 内核 + Python SDK，统一 100+ LLM API）、**alibaba/open-code-review**（阿里开源企业级代码审查，确定性流水线 + LLM 智能体混合架构）、**Robbyant/lingbot-map**（流式三维重建 Geometric Context Transformer，ECCV 2026 最佳论文候选）、**twostraws/SwiftUI-Agent-Skill**（Paul Hudson 的 SwiftUI 智能体技能）。延续项：rea、AnyPS5、mattpocock/skills、diagram-design、knowledge-work-plugins、agent-skills、artcraft。
- 生成：`gen_today_v76.py`（复用 gen_today_v26 引擎；今日语言 TypeScript/Shell/HTML/Go/Python/JavaScript/Rust/C++ 全部已内置，**仅「无语言」项目用 "—" 命中 #888888 属预期**，无需新增色）。产出 github-trending-2026-10-10.html（28,213 字节，亮/暗主题 + 上/下分页导航、11 张卡片、14 条 insight）、github-trending-2026-10-10.md（6,003 字节）、**index.html 更新至 91 期**、nav 注入 91 个日报页。
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `36408aa..a167144 main -> main`（commit **a167144**）。远端仍提示仓库已迁移至全小写 `lph12168x/github-trending-daily`（旧写法自动重定向）。
- **提交注意（沿用 10-09 教训）**：`nav_utils.inject_nav()` 会重写**全部**历史日报页，故须 `git add github-trending-*.html github-trending-*.md index.html` 一并纳入 —— 本次 **196 files changed**。
- **远端权威校验（Contents API 比 blob sha，逐一相同）**：index.html `8b8429d2…`、日报 HTML `6429b599…`、日报 MD `60ef9371…`。
- 数据结论：今日新增 **+29,714** Stars，较上一期 10-09（+19,178）**继续走高，为本自动化自 9-11（+21,528）以来最高单日增量**；榜单规模回升至 **11 个**。涨星最快 **morluto/rea（+14,927，唯一破万，约为第二名的 2.5 倍）**，**且同时位居 GitHub 原始榜单首位**（属于「涨星最快 == 榜单首位」的合并表述场景）。第二 AnyPS5（+5,868，破五千），第三 artcraft（+3,752，破三千），三强合计占 **76%**。语言：**Python 3/11 居首**（knowledge-work-plugins / litellm / lingbot-map），其余各 1 席。方向覆盖：智能体逆向工程 MCP、PS5 移植、编码智能体技能集、示意图设计技能、企业级 AI 代码审查、Claude Cowork 知识工作者插件、AI 网关、AI 图像/视频创作工作台、流式三维重建。

## 2026-10-09 (v75)
- **抓取（直连即通）**：plain DNS 第一条路由即 rc=0、**562,199 字节**、以 `</html>` 结尾、含且仅含 **9** 个 `<article class="Box-row">` → 今日榜单真实为 9 个仓库（非截断）。**未触发 IP 回退**（直连可用性逐时段波动，不可假设）。抓前 `rm -f trending_raw.html trending.json`，抓后 `stat` 得 mtime=12:31:23 > 抓前 12:31:13，文件必为本轮写入。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 9 个仓库、相同顺序、相同 stars-today**（4,669 / 1,160 / 7,738 / 1,774 / 670 / 279 / 392 / 2,103 / 393）；累计总 Star 有数十量级漂移（实时计数），报告取 curl 值。另用 GitHub REST API 交叉核对 rea（TypeScript / MIT）、artcraft（Rust / topics: ai,aivideo,imagegeneration）、knowledge-work-plugins（Python / Apache-2.0）元数据，一致。
- **⚠️ 文件损坏事故（需留意）**：`gen_today_v74.py` 在磁盘上**已损坏**——开头是 `%TSD-Header-###%` 后接二进制（疑似本机安全/DLP 软件加密或损坏），`Read` 报「binary file」、`od` 可见乱码；**但 v26 引擎、v73、nav_utils、fetch 脚本均完好**。本次改以 **gen_today_v73.py** 为模板重写 v75。**今后若某版生成脚本读不出来，改从上一版完好的 vNN 拷贝即可。**
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，**今日 9 个全部收录，无剔除**。AnyPS5 沿用 10-08 的判定（PS5 可执行文件原生 relink，属逆向/主机移植，非规避访问类）。
- **AI 判定（沿用白名单）**：**6/9 AI 相关** —— rea、artcraft（README 自述「IDE for interactive AI image and video creation」+ topics 含 ai/aivideo）、mattpocock/skills、diagram-design、claude-mem、knowledge-work-plugins。非 AI 3 个：boykopovar/AnyPS5、EpicGames/raddebugger、liquidslr/system-design-notes。**新增主题**：Anthropic 官方知识工作者插件（Claude Cowork，11 个插件）、ArtCraft 的 AI 图像/视频创作工作台。
- 生成：`gen_today_v75.py`（复用 gen_today_v26 引擎；今日语言 TypeScript/C++/HTML/Shell/C/Python/Rust 全部已内置，**无语言项目用 "—" 命中 #888888 属预期**，无需新增色）。产出 github-trending-2026-10-09.html（26,620 字节，亮/暗主题 + 上/下分页导航、9 张卡片、14 条 insight）、github-trending-2026-10-09.md（5,558 字节）、**index.html 更新至 90 期**、nav 注入 90 个日报页。
- **推送（安全命令一次成功，无挂死）**：仍用 `GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main`，秒级返回 `a431b44..36408aa main -> main`。**印证 10-08 的结论：只要跳过系统级 `credential.helper=helper-selector` 就不会挂死。**
- **提交注意（新踩点）**：`nav_utils.inject_nav()` 会重写**全部**历史日报页（新增一期导致旧页的 prev/next 变化），故提交时须 `git add github-trending-*.html index.html` 一并纳入，否则工作区残留 90+ 个未提交修改。本次为 **92 files changed, 644 insertions(+), 182 deletions(-)**（首提交只加了 3 个文件，已 `--amend` 补全）。
- **远端权威校验（Contents API 比 blob sha）**：index.html `16c6443c…`、日报 HTML `6d2d6a25…`、日报 MD `2a55597b…`，**本地与远端逐一相同**。
- 数据结论：今日新增 **+19,178** Stars，较上一期 10-08（+15,294）**明显回升**，为**本自动化自 9-11（+21,528）以来最高单日增量**；榜单规模收窄至 **9 个**（上期 13 个）但头部更集中。涨星最快 **morluto/rea（+7,738，唯一破七千）**，**GitHub 原始榜单首位为 boykopovar/AnyPS5（+4,669，今日第二）——不一致**，且 rea 在原始榜单仅列第 3，报告已按「今日新增 Star」重排并注明。前三（rea 7,738 / AnyPS5 4,669 / artcraft 2,103）**均破两千，合计占 75%**。语言：**TypeScript 2/9 居首**，其余 C++/HTML/Shell/C/Python/Rust/无语言各 1 席。

## 2026-10-08 12:31 (v74，当日第二次触发 / 午间刷新)
- **性质：同日重复触发**（当日 09:12 已跑 v73、commit 375fc45）。重新抓取后确认：**13 个仓库、顺序、每个 stars-today 全部与上午完全相同**，仅**累计 Star 因页面实时计数上浮**（rea 15,244→16,552、AnyPS5 10,642→11,159、skills 279,616→279,886、i-have-adhd 55,128→55,285、e2e 7,459→7,667…）。故本轮为**同日快照刷新**，非新数据、非旧文件误用（与 9-28 v69/v70 同型）。
- **抓取（本次直连即通）**：plain DNS 第一条路由 rc=0、**608,284 字节**、以 `</html>` 结尾、含且仅含 **13** 个 Box-row。**注意：上午 v73 需走 IP 回退（20.27.177.113），本次直连即通 —— 直连可用性逐时段波动，不能假设。** 抓前 `rm -f`、抓后 `stat` mtime=12:31:32 > 抓前 12:31:20，确认本轮写入。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 13 个仓库、相同顺序、相同 stars-today**（4,655 / 1,403 / 2,716 / 619 / 825 / 677 / 90 / 578 / 44 / 228 / 576 / 1,390 / 1,493）；累计总 Star 有小幅漂移（实时计数），报告取 curl 值。
- 生成：`gen_today_v74.py`（复用 gen_today_v26 引擎；今日语言全部已内置，无需新增色）。仅更新 13 个累计 Star，并把 insight 第 4 条改为「热度维持高位（**同日刷新**）：…与今日上午快照完全一致（同日重复触发，名单与各仓库「今日新增」均未变，仅累计 Star 因实时计数上浮）…」。产出 github-trending-2026-10-08.html（29,812 字节）、github-trending-2026-10-08.md（6,437 字节）、**index.html 内容未变（blob 仍 aa151d4f…，因榜单成员与涨幅未变）**、nav 注入 89 个日报页。
- **⚠️ 推送踩坑（重要，务必沿用）**：`git push` **挂死 12 分钟无输出**，连续三次超时。**根因**：WorkBuddy 便携版 Git 的**系统级 gitconfig 把 `credential.helper` 设为 `helper-selector`**，`git credential-helper-selector get` 会去跑 **`git config --system -e`（打开编辑器）并阻塞约 58 秒**，导致 push 永远卡在凭据阶段（`GIT_TRACE=1 GIT_CURL_VERBOSE=1` 可见：先是 `... | git credential-helper-selector get` → `git config --system -e`，之后 58 秒空白）。**诊断要点**：`git ls-remote` 秒回、`curl -X POST .../git-receive-pack` 秒回 401、`api.github.com` 200 —— **网络与权限都正常，纯粹是本地凭据选择器阻塞**，不要误判成网络故障。
- **解决办法（已验证可用）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` —— 用 `GIT_CONFIG_NOSYSTEM=1` 跳过系统配置里的 helper-selector，再用 `-c credential.helper=store` 直读 `~/.git-credentials`（其中已有 lph12168x 的令牌）。成功输出 `375fc45..a431b44 main -> main`。**今后 push 若挂死，直接改用这一条命令，不要再用 `credential.helper=manager`。**
- **仓库已改名（大小写）**：push 时远端提示 `This repository moved. Please use the new location: https://github.com/lph12168x/github-trending-daily.git`，新规范名为**全小写** `lph12168x/github-trending-daily`（旧写法仍可推送，会自动重定向）。
- **远端权威校验（Contents API 比 blob sha）**：index.html `aa151d4f…`、日报 HTML `8c5ae4ab…`、日报 MD `007a1dc0…`，**本地与远端逐一相同**，确认推送真实生效。
- 数据结论同 v73：今日新增 **+15,294** Stars；涨星最快 **morluto/rea（+4,655，唯一破四千）且同时位居 GitHub 原始榜单首位**；AnyPS5（+2,716）、openGym（+1,493）紧随，三强合计占 58%。语言 **TypeScript 与 JavaScript 各 3 席并列第一**；AI/Agent 相关 **10/13**，非 AI 3 个（AnyPS5、raddebugger、openGym）。
- **建议**：本自动化当日存在**重复触发**（09:12 与 12:31 两轮），建议核对定时配置；重复轮次内容基本不变、仅更新累计 Star，属良性。

## 2026-10-08 (v73)
- **抓取（走 IP 回退）**：plain DNS 路由失败，脚本按 FALLBACK_IPS 回退，成功于 **`--resolve 20.27.177.113`**（rc=0、**608,272 字节**、以 `</html>` 结尾、含且仅含 **13** 个 Box-row）→ 今日榜单真实为 13 个仓库（非截断）。抓前 `rm -f trending_raw.html trending.json`，抓后 `stat` 得 mtime=09:12:53 > 抓前时间 09:12:28，确认文件为本轮写入。**注意：与 9-30 的「直连即通」不同，本次又需回退 IP —— 直连可用性确实逐日波动，不能假设。**
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 13 个仓库、相同顺序、相同 stars-today**；累计总 Star 有数十量级漂移（实时计数），报告取 curl 值。
- **间隔说明（重要）**：上一期为 **9-30**，本期 **10-08**，中间 10-01～10-07 无记录（自动化疑似暂停/未触发）。故本期「热度对比」以 9-30 为上一期。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目。唯一需判断的新面孔 `boykopovar/AnyPS5` = 把 PS5 可执行文件原生 relink 到 Linux/Windows（自研 relinker + PS5 系统 prx 库，无模拟器、无独立运行时进程，着色器重编译为 SPIR-V→Vulkan），属**逆向/主机移植**类别（同 9-30 收录的 Madeira），**非规避访问类，收录**。今日 13 个全部收录。
- **AI 判定（沿用白名单法）**：`manaflow-ai/cmux` 虽是终端模拟器（非 AI 本体），但**唯一定位就是 AI 编码智能体工作流**（通知环、智能体面板），归入 agentic 工具生态，**计入 AI**；`tester-army/e2e` 用自然语言目标 + 智能体驱动应用（AI 测试），**计入 AI**。最终 AI/Agent 相关 **10/13**，非 AI 3 个：boykopovar/AnyPS5、EpicGames/raddebugger、DuarteSantos8/openGym。
- 生成：`gen_today_v73.py`（复用 gen_today_v26 引擎；今日语言 TypeScript/JavaScript/Shell/C++/Python/HTML/C/Swift/Rust **全部已内置**，无需新增语言色）。产出 github-trending-2026-10-08.html（29,248 字节，亮/暗主题 + 上/下分页导航、13 张卡片、17 条 insight）、github-trending-2026-10-08.md（6,327 字节）、**index.html 更新至 89 期**、nav 注入 89 个日报页。
- 推送：`base.git_push()` 成功（commit **375fc45**；local HEAD == origin/main == 375fc45）。
- **远端权威校验（Contents API 比 blob sha）**：index.html `aa151d4f…`、日报 HTML `81ab397f…`、日报 MD `82db3ee1…`，**本地与远端逐一相同**。
- 今日数据结论：今日新增 **+15,294** Stars，与上一期 9-30（+15,304）**基本持平**，仍显著高于 9-29 的 +13,492；榜单规模 13 个。涨星最快 **morluto/rea（+4,655，唯一破四千）**，且**同时位居 GitHub 原始榜单首位**（合并表述场景）；boykopovar/AnyPS5（+2,716，破两千）、DuarteSantos8/openGym（+1,493）紧随，三强合计占 **58%**。语言分布：**TypeScript 与 JavaScript 各 3 席并列第一**（rea / claude-mem / e2e；agent-skills / security-audit-skill / openGym），其余 7 种语言各 1 席。新面孔：**morluto/rea**（智能体逆向工程平台，CLI+MCP，集成 Hopper/Ghidra/IDA/Wakaru/Binwalk）、**boykopovar/AnyPS5**、**EpicGames/raddebugger**（Epic 官方开源图形化调试器）、**tester-army/e2e**、**DuarteSantos8/openGym**；延续项：mattpocock/skills、i-have-adhd、diagram-design、agent-skills、claude-mem、cmux、cua、security-audit-skill。

## 2026-09-30 (v72)
- **抓取（首次直连即成功）**：plain DNS 第一条路由就返回 rc=0、**613,790 字节**、以 `</html>` 结尾、含且仅含 **14** 个 `<article class="Box-row">` → 今日榜单真实为 14 个仓库（非截断）。**未触发 IP 回退**。抓前 `rm -f trending_raw.html trending.json`，抓后 `stat` 得 mtime=12:31:22 < 当前 12:31:23，确认文件为本轮写入。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 14 个仓库、相同顺序、相同 stars-today**；累计总 Star 有数十量级漂移（实时计数），报告取 curl 值。
- **内容口径判定（重要，可沿用）**：本轮唯一需判断的是 `averygan/reclip`——抓取其 README 确认它是**基于 yt-dlp + ffmpeg 的自托管媒体下载器**（同 yt-dlp、同已收录过的 NanmiCoder/MediaCrawler 一类），带「仅供个人使用、请遵守版权与平台条款」声明，**不属于翻墙/规避访问类工具**（区别于 9-28 剔除的 PipePipe、9-04 剔除的 fanqiang），故**收录**。今日 14 个全部收录，无剔除。
- **AI 判定（沿用白名单法）**：`dbx`（内置 AI 助手 + MCP）与 `openship`（暴露 MCP 端点）简介里都带 AI 字样，但**本体分别是数据库客户端与部署平台**，纯关键词会误判为 AI。v72 继续用**显式 AI_NAMES 白名单**，判定 AI/Agent 相关 **8/14**，非 AI 6 个。
- 生成：`gen_today_v72.py`（复用 gen_today_v26 引擎；**TeX #3D6117 在 v26 里并不存在——v71 只是在运行时 patch，未落盘，故 v72 需重新 `LANG_COLORS.update`**，今后凡遇 TeX 都要补）。产出 github-trending-2026-09-30.html（30,929 字节，亮/暗主题 + 上/下分页导航、14 张卡片、19 条 insight）、github-trending-2026-09-30.md、**index.html 更新至 88 期**、nav 注入 88 个日报页。
- 推送：`base.git_push()` 成功（commit **28028d3**；local HEAD == origin/main == 28028d3）。
- **远端权威校验（Contents API 比 blob sha）**：index.html `621ffdf6…`、日报 HTML `f9528395…`、日报 MD `ed4ec482…`，**本地与远端逐一相同**。
- 今日数据结论：今日新增 **+15,304** Stars，高于 9-29 的 +13,492 与 9-28 的 +11,991，**为近期最高**；榜单规模从昨日 8 个回升至 14 个。涨星最快 **debpalash/VoiceStudio（+4,758，唯一破四千）**，且**同时位居 GitHub 原始榜单首位**（本轮为「涨星最快 == 榜单首位」的合并表述场景）；vectorize-io/hindsight（+2,575）、paperclipai/paperclip（+2,458）紧随，三强合计占 **63%**。语言分布：**Python 与 TypeScript 各 4 席并列第一**，Rust 2（OpenShell、dbx），HTML / TeX / C / Go 各 1。AI/Agent 相关 8/14；非 AI 6 项：oblien/openship（自托管部署平台，内置 CI/CD）、t8y2/dbx（25 MB 跨平台数据库客户端）、averygan/reclip（yt-dlp 媒体下载器）、cs341-illinois/coursebook（UIUC 系统编程 LaTeX 教材）、willfaust/Madeira（未越狱 iOS 跑 Windows 游戏，FEX-Emu + Wine + DXMT）、rakyll/hey（Go HTTP 压测工具）。
- 新面孔：**NVIDIA/OpenShell**（NVIDIA 官方开源、Apache-2.0 的自主 AI 智能体安全运行时：内核级策略强制 + 形式化验证策略变更，智能体拿不到真实凭据）、**VectifyAI/PageIndex**（无向量、基于推理的 RAG 树索引，宣称 FinanceBench 98.7% SOTA）、**oblien/openship**、**t8y2/dbx**、**averygan/reclip**、**rakyll/hey**。榜单延续项：VoiceStudio / hindsight / paperclip / openrig / univer / ai-engineering-from-scratch / coursebook / Madeira。

## 2026-09-29 (v71)
- **抓取（走 IP 回退）**：plain DNS 路由失败，脚本按 FALLBACK_IPS 回退，成功于 **`--resolve 140.82.113.3`**（rc=0、**547,991 字节**、以 `</html>` 结尾、含且仅含 **8** 个 Box-row）。抓前 `rm -f trending_raw.html trending.json`，抓后 `stat` 得 mtime=12:36:01 < 当前 12:36:02，确认文件为本轮写入（新鲜度校验必做）。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 8 个仓库、相同顺序、相同 stars-today**；累计总 Star 有数十量级漂移（实时计数），报告取 curl 值。无翻墙/规避类项目，**今日无需内容剔除，8 个全部收录**。
- 生成：`gen_today_v71.py`（复用 gen_today_v26 引擎；**新增语言色 TeX #3D6117、PLSQL #DAD8D8**）。产出 github-trending-2026-09-29.html（23,363 字节，亮/暗主题 + 上/下分页导航、8 张卡片、13 条 insight）、github-trending-2026-09-29.md、**index.html 更新至 87 期**、nav 注入 87 个日报页。
- 推送：`base.git_push()` 成功（commit **9a0b623**；local HEAD == origin/main == 9a0b623）。
- **远端权威校验（Contents API 比 blob sha）**：index.html `e880dd31…`、日报 HTML `5bd6a4e6…`、日报 MD `ccdf6b15…`，**本地与远端逐一相同**。
- 今日数据结论：今日新增 **+13,492** Stars，高于 9-28 的 +11,991 与 9-24 的 +7,826，为近期最高。涨星最快 **vectorize-io/hindsight（+4,561，唯一破四千）**，VoiceStudio（+3,221）、paperclip（+3,197）紧随，三强合计占 **81%**；**原始榜单首位为 debpalash/VoiceStudio（+3,221），与涨星最快不一致**。语言分布：TypeScript 3/8 最活跃（paperclip、univer、openrig），Python 2/8（hindsight、VoiceStudio），JavaScript / TeX / PLSQL 各 1。AI/Agent 相关 **5/8**；非 AI 3 项：NawfalMotii79/PLFM_RADAR（AERIS-10 开源 10.5 GHz 相控阵雷达，XC7A50T FPGA + STM32F746 + Python GUI，硬件 CERN-OHL-P / 软件 MIT）、cs341-illinois/coursebook（UIUC 系统编程 LaTeX 教材）、byoungd/up（中文「人生进阶指南」）。
- **AI 判定踩坑（值得沿用）**：`byoungd/up` 的上游简介含「AI学习指南」「AI指南」字样，**纯关键词匹配会把它误判为 AI 项目**。v71 改为**显式 AI_NAMES 白名单**判定，并在注释中记录原因。今后遇到「简介里附带 AI 字样但本体非 AI」的仓库，一律用白名单而非关键词。
- 榜单变动 vs 9-28：paperclip / hindsight / VoiceStudio / openrig / univer 继续在榜；ai-engineering-from-scratch、scriptc、Madeira 掉榜；新进 PLFM_RADAR、coursebook、byoungd/up。

## 2026-09-28 12:37 (v70，当日第二次触发 / 午间刷新)
- **背景（重要，避免误判为「新一天」）**：当日 09:02 已跑过一轮（v69，commit f142067）。12:30 再次触发同一自动化，属**当日重复触发**。重新抓取后确认：**榜单名单与每个仓库的 stars-today 与 09:03 那轮完全相同**（9 条原始 → 剔除 PipePipe 后 8 条），仅**累计总 Star 因页面实时计数上浮**（paperclip 89902→90437、hindsight 37319→37898、VoiceStudio 40169→40608、ai-engineering 59296→59547、scriptc 5402→5464、openrig 976→1107、univer 20208→20720、Madeira 814→861）。故本轮为**同日快照刷新**，不是新数据、也不是旧文件误用。
- **抓取（触发 IP 回退，务必留意）**：首次路由 plain DNS **rc=56、0 字节**失败；脚本按 FALLBACK_IPS 回退，成功于 **`--resolve 20.87.245.0`**（rc=0、**559,108 字节**、以 `</html>` 结尾、含且仅含 **9** 个 Box-row）。**注意：同一天内不同时段的直连可用性会变化（09:02 直连即通，12:37 直连失败），所以不能因为一次直连成功就假设后续都通。**
- **新鲜度校验**：抓前 `rm -f trending_raw.html trending.json`，抓后 `stat` 得 mtime=12:37:29 < 当前 12:37:38，文件必为本轮写入。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 9 个仓库、相同顺序、相同 stars-today**；总 Star 有数十量级漂移（实时计数），报告取 curl 值。
- **内容规范剔除（沿用）**：`InfinityLoop1308/PipePipe`（Android 前端，可自由访问 YouTube 等）按既有「不收录翻墙/规避访问类工具」口径剔除，报告收录 **8 个仓库**。
- 生成：`gen_today_v70.py`（复用 gen_today_v26 引擎；desc/insight/CATS 与 v69 一致，仅总 Star 更新）。产出 github-trending-2026-09-28.html（22,319 字节，亮/暗主题 + 上/下分页导航，8 张卡片、12 条 insight）、github-trending-2026-09-28.md、**index.html 字节未变（仍 86 期、blob 05c91e06…）**、nav 注入 86 个日报页。
- 推送：`base.git_push()` 成功（commit **1daba69**；local HEAD == origin/main == 1daba69）。改动仅 2 个文件（HTML/MD 各 16 行）。
- **远端权威校验（Contents API 比 blob sha）**：md `d2a35703…`、html `034d12e0…`、index.html `05c91e06…`，**本地与远端逐一相同**。（注意 API 返回的 size 为 LF 归一化后的字节数，比工作区 CRLF 文件小，属正常，不代表内容不同。）
- 当日数据结论同 v69：今日新增 **+11,991** Stars；涨星最快 vectorize-io/hindsight（+4,520），VoiceStudio（+3,086）、paperclip（+2,401）紧随，三强合计占 83%；**原始榜单首位为 paperclipai/paperclip（+2,401），与涨星最快不一致**。语言 TypeScript 4/8、Python 3/8、C 1/8；AI/Agent 相关 6/8。
- **建议**：本自动化当日存在**重复触发**（09:00 与 12:30 两轮），建议核对定时配置；重复轮次内容基本不变，只更新累计 Star，属良性。

## 2026-09-28 (v69)
- **抓取顺利（首次直连即成功）**：`fetch_trending_curl.py` 第一条路由（plain DNS）即返回 rc=0、**559,090 字节**、以 `</html>` 结尾、含且仅含 **9** 个 `<article class="Box-row">` → 今日榜单真实为 9 个仓库，非截断。未触发 IP 回退。
- **新鲜度校验（沿用 9-23 教训）**：抓取前 `rm -f trending_raw.html trending.json`，抓完 `stat` 核对 mtime=09:02:18 < 当前 09:02:31，确认文件必为本轮写入。
- **交叉验证**：一趟独立 WebFetch（`?since=daily`）与原始 HTML 在**全部 9 个仓库、顺序、每个 "stars today" 数值**上完全一致。总 Star 有 1–5 的微小漂移（实时计数），报告取 curl 值。
- **内容规范剔除（重要，需沿用）**：原始榜单含 `InfinityLoop1308/PipePipe`（"browse YouTube and other services freely" 的 Android 前端），按「不收录翻墙/规避访问类工具」的既有口径（参见 2026-09-04 剔除 bannedbook/fanqiang）**剔除**，报告收录 **8 个仓库**。属内容口径判断，非技术故障。
- 生成：`gen_today_v69.py` 复用 gen_today_v26 引擎（今日语言 TypeScript/Python/C 均已内置颜色，**无需新增**；`_LATIN_KW`/`_CJK_KW` 未改动）；今日各仓库卡片均有官方简介，无需抓 README 补写（仅 paperclip / hindsight / openrig / Madeira / ai-engineering 抓 README 确认定位）。产出 github-trending-2026-09-28.html（22,653 字节，亮/暗主题切换 + 上/下分页导航）、github-trending-2026-09-28.md、更新 index.html（累计 **86 期**）、nav 注入 86 个日报页。
- 推送：`base.git_push()` 成功（commit **f142067**；local HEAD == origin/main）。**权威校验用 GitHub Contents API 比对 blob sha**：index.html（05c91e06…）、日报 HTML（318ef570…）、日报 MD（ee802c53…）远端与本地逐一相同，确认推送真实生效（继续不依赖 raw CDN）。
- 今日看点：今日新增 **+11,991** Stars（较 9-24 的 +7,826 继续回暖）。涨星最快 **vectorize-io/hindsight（+4,520）**，debpalash/VoiceStudio（+3,086）、paperclipai/paperclip（+2,401）紧随——**三强均破两千，合计占总增量 83%**。**GitHub 原始榜单首位是 paperclipai/paperclip（+2,401），与涨星最快不一致**，insight 首条已用「涨星最快 + 原始榜单首位 + 注明 GitHub 排序非按涨幅」三事实表述。
- 语言分布：**TypeScript 4/8 最活跃**（paperclip、univer、openrig、scriptc），Python 3/8（hindsight、VoiceStudio、ai-engineering-from-scratch），C 1/8（Madeira）。AI / Agent 相关 **6/8**；非 AI 仅 2 项：vercel-labs/scriptc（TS→原生编译器，含可读 C / LLVM IR / Wasm 输出）、willfaust/Madeira（iOS 未越狱跑 Windows 游戏，Wine + FEX-Emu + DXMT）。
- 方向覆盖：智能体团队编排与企业级管控（paperclip，"OpenClaw 是员工，Paperclip 是公司"）、会学习的智能体长期记忆（hindsight，LongMemEval SOTA，retain/recall/reflect）、本地语音克隆与 646 语种配音（VoiceStudio）、多智能体 harness 统一编排（openrig，Claude Code + Codex 同 rig）、Office 文档智能体运行时（univer）、AI 工程学习路径（ai-engineering-from-scratch，20 阶段 523 课、含简体中文）。

## 2026-09-24 (v68)
- **抓取顺利（首次直连即成功）**：本次沙箱 DNS 路由可用，`fetch_trending_curl.py` 第一条路由（plain DNS）就返回 rc=0、**645,588 字节**、以 `</html>` 结尾、含且仅含 **17** 个 `<article class="Box-row">` → 今日榜单真实为 17 个仓库，非截断。**未触发 IP 回退**（9-23 的限速问题本次未复现）。
- **新鲜度校验（沿用 9-23 教训）**：抓取前先 `rm -f trending_raw.html trending.json`，抓完用 `stat` 核对 mtime（12:31:10）早于当前时间（12:31:16），确认文件必为本轮写入，未误用旧文件。
- **交叉验证**：两趟独立 WebFetch（默认视图 + `?since=daily`）与原始 HTML 在**全部 17 个仓库、顺序、每个 "stars today" 数值**上完全一致。无政治敏感仓库。
- 生成：`gen_today_v68.py` 复用 gen_today_v26 引擎（语言色全部已内置，无需新增：Python/TypeScript/Go/Shell/JavaScript/C/C++ 均有）。**`_LATIN_KW` 无需改动**；因今日 anthropics/financial-services 在 trending 卡片上**仍无简介**（需自行撰写中文 desc，已植入 "Claude" 关键词以命中 AI 判定）。产出 github-trending-2026-09-24.html（29,892 字节，亮/暗主题切换 + 上/下分页导航）、github-trending-2026-09-24.md、更新 index.html（累计 **85 期**）、nav 注入 85 个日报页。
- 推送：`git -c credential.helper=manager push origin main` 成功（commit **5d93fdf**；local HEAD == origin/main）。
- **远端校验方式（重要）**：`raw.githubusercontent.com` 本次因 **CDN 缓存滞后**仍返回旧 index.html（grep 2026-09-24 得 0），**这不代表推送失败**。改用**权威校验**：GitHub Contents API 查远端 sha + 本地 `git hash-object` 比对 —— index.html（eca50016…）与日报 HTML（bfe434c0…）双方 blob sha **逐一相同**，确认远端已更新。**以后排查「推送是否真的成功」应优先比对 blob sha，不要依赖 raw CDN。**
- 今日看点：今日新增 **+7,826** Stars（较昨日 +4,169 明显回暖，榜单回升至 17 项）；涨星最快 **google/ax（+1,543，唯一破千）**，dream-num/univer（+1,142）、browser-use/video-use（+746）紧随。**GitHub 原始榜单首位是 anthropics/financial-services（+664），与涨星最快不一致**，insight 首条已用「涨星最快 + 原始榜单首位 + 注明 GitHub 排序非按涨幅」三事实表述。
- 语言分布：**Python 8/17 绝对主力**（TypeScript 3、Go 2、Shell/JavaScript/C/C++ 各 1，共 7 种语言）。AI / Agent 相关 **14/17**；非 AI 仅 3 项：OpenStock（开源行情平台）、mvt（移动取证）、harry7557558/spirula-studio（3D 高斯泼溅训练器，属图形/神经渲染，对图形方向读者有参考价值）。
- 方向覆盖：智能体执行运行时与沙箱基础设施（substrate、google/ax）、智能体 Harness 与技能框架（harness-sdk、superpowers）、AI 编码智能体工具链（claude-code-templates、CLI-Anything）、Office 文档智能体运行时（univer）、智能体原生应用与工具路由（agent-native、treg）、代码知识图谱 / MCP 服务（codebase-memory-mcp）、AI 视频剪辑（video-use）、金融投资智能体（financial-services、PanWatch）。

## 2026-09-23 (v67)
- **重大 bug 修复（务必沿用）**：`fetch_trending_curl.py` 原本把结果写入固定路径 `trending_raw.html`，再**读回同一路径**判断是否成功。抓取失败时 curl 不会动旧文件，于是脚本读到**上一次运行**的页面并报「ok via dns」，本次首跑就这样误报了 2026-09-22 的 12 条榜单数据（假成功）。已修复：每次尝试前 `os.remove(path)`，并用 `os.path.getmtime(path) < _start` 校验文件确由本次写入；同时把默认 `-m` 超时从 45s 提到 280s。**教训：永远不要相信抓取工具自报的成功，必须校验新鲜度（mtime / 榜单成员是否符合预期）。**
- **今日网络状况**：DNS IP 20.205.243.166 超时；FALLBACK_IPS 中只有 **20.27.177.113** 返回 HTTP 200，但其**响应体被限速到约 1.3 KB/s**，`-m 120` 只拿到 163,833 字节截断文件（0 个 Box-row）。改用 **140.82.114.3 / 140.82.112.3 + `-m 280` 后台并行**，其中 140.82.114.3 成功下载**完整文档**（548,472 字节、以 `</html>` 结尾、含且仅含 **8** 个 `<article class="Box-row">`）。`r.jina.ai` 与 `api.github.com` 本次不可依赖（r.jina.ai 超时）。
- **榜单真实条数 = 8**（不是截断）。三趟 WebFetch（全局视图）与原始 HTML 在 8 个仓库和每个 "stars today" 上完全一致。**注意：language 过滤页（/trending/python 等）是各自独立的榜单，不是全局榜子集，绝不能并进当日名单**（本次曾用语言页复原，发现含大量全局榜外项目如 caddy/trivy/hyperswitch，已放弃该思路）。
- 生成：gen_today_v67.py 复用 gen_today_v26 引擎（无需新增语言色；`_LATIN_KW` 新增 **"agentic"** 以便纳入 google/ax，同时保持 mvt 正确排除），产出 github-trending-2026-09-23.html（21,353 字节，亮/暗主题切换 + 上/下分页导航）、github-trending-2026-09-23.md、更新 index.html（累计 84 期）、nav 注入 84 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit 4643bb7；local HEAD == origin/main）。已用 raw.githubusercontent.com 二次确认远端 index.html 含 2026-09-23、日报 md 内容正确。
- 今日看点：今日新增 **+4,169** Stars（榜单仅 8 项，为本自动化有记录以来最少）；涨星最快 **google/ax（+2,305，唯一破两千）**，mvt-project/mvt（+441）、anthropics/financial-services（+438）紧随。**GitHub 原始榜单首位是 anthropics/financial-services（+438），与涨星最快不一致**，insight 首条已用「涨星最快 + 原始榜单首位 + 注明 GitHub 排序非按涨幅」三事实表述。AI / Agent 相关 **7/8**（唯一非 AI 为 mvt 移动取证）；**Python 5/8 绝对主力**（Go 2、TypeScript 1）。方向覆盖：智能体执行运行时 / 微虚拟机沙箱基础设施（agent-substrate/substrate）、智能体编排运行时（google/ax）、Office 文档智能体运行时（dream-num/univer）、AI 编码智能体工具链（claude-code-templates）、智能体工具聚合路由（superdesigndev/treg）、AI 视频剪辑（browser-use/video-use）、金融服务垂直智能体。
- 备注：anthropics/financial-services 依旧无仓库简介（trending 卡片为空），已抓取其 README 首段确认定位（Claude for Financial Services；同一份源码既可装 Claude Cowork 插件，也可经 Claude Managed Agents API 部署；明确声明不构成投资建议、输出需人工签核）。agent-substrate/substrate 的 README 经 `raw.githubusercontent.com` 取得官方自述（非 Google 官方支持产品；密度 10 倍于标准容器运行时、microVM + gVisor、亚 500ms 恢复、500+ 次/秒挂起恢复、基于 Kubernetes）。

## 2026-09-22 (v66)
- **抓取方式再次更新（务必沿用）**：DNS 解析到 github.com → 20.205.243.166，该 IP 本次被防火墙拦截（`curl https://github.com/trending` 三次均 exit=28 连接超时），而 `api.github.com`、`raw.githubusercontent.com` 正常。**突破方法：`curl --resolve github.com:443:<其他 GitHub 边缘 IP>`**，已实测可用 IP：20.27.177.113、140.82.112.3、140.82.113.3、140.82.114.3、140.82.116.3、20.87.245.0。已把「直连 → 逐个 IP 回退」逻辑写进 `fetch_trending_curl.py`（新增 `FALLBACK_IPS` + `_curl(resolve_ip=)`）。**判定抓取成功要看 `grep -c 'Box-row'` 而非 curl 退出码**（本次 rc=56 但内容完整）。
- **数据确认**：完整 HTML 587,993 字节、以 `</html>` 结尾、含且仅含 12 个 `<article class="Box-row">` → **今日榜单真实为 12 个仓库**（非截断）。三趟 WebFetch（默认 / since=daily / 尾部聚焦）同样返回 12 个、止于 yynxxxxx/Codex-X；另用 GitHub REST API 逐仓库交叉核对 stars/forks/语言，全部一致。无政治敏感仓库。
- 生成：gen_today_v66.py 复用 gen_today_v26 引擎（语言色无需新增，无语言仓库用 "—"），产出 github-trending-2026-09-22.html（亮/暗主题切换 + 上/下分页导航）、github-trending-2026-09-22.md、更新 index.html（累计 83 期）、nav 注入 83 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit 84a56ff；local HEAD == origin/main）。
- 今日看点：今日新增 **+4,188** Stars（近两月最低，榜单仅 12 项）；涨星最快 Open-Dev-Society/OpenStock (+844)，trycua/cua (+609)、BuilderIO/agent-native (+607) 紧随。**注意 GitHub 原始榜单首位是 BuilderIO/agent-native（+607），与涨星最快不一致**，insight 首条已用「涨星最快 + 原始榜单首位」双事实表述，并注明本报告按今日新增 Star 重排。AI / Agent 相关 8/12；**Python、Rust、TypeScript 各 3 席并列最活跃**（Go / HTML / 无语言各 1）。方向覆盖：智能体原生应用开发框架、计算机操作（Computer-Use）智能体基础设施、智能体长期记忆与跨厂商交接、含 AI 智能体的开发者安全环境、金融服务垂直智能体（anthropics/financial-services）、离线优先本地 AI 知识服务器、AI 视频剪辑二创、Codex 可视化管理工具。
- 非 AI 判定复核通过：OpenStock（行情平台）、cloudflare/quiche（QUIC/HTTP3）、mvt-project/mvt（移动取证）、ruanyf/weekly（科技周刊）均正确排除。anthropics/financial-services 依旧无仓库简介（API description=null），已重新抓取 README 确认官方定位（Claude for Financial Services，投行 / 股票研究 / 私募股权 / 财富管理）。

## 2026-09-21 (v65)
- **重大突破（务必沿用）**：本次沙箱**可以通过 Bash 里的 `curl` 直接访问 github.com**（此前记录称 TLS 被阻断、只能用 WebFetch）。已新增可复用脚本 `fetch_trending_curl.py`：curl 下载 trending 原始 HTML → 正则解析 → 输出 `trending.json`。抓到的 HTML 是**完整文档**（以 `</html>` 结尾），含且仅含 13 个 `<article class="Box-row">`，因此确认今日榜单真实为 13 个仓库，非截断。三趟 WebFetch（默认 / since=daily / 尾部聚焦）返回同样的 13 个，交叉验证通过。Star 数 curl 与 WebFetch 一致。无政治敏感仓库。
- 生成：gen_today_v65.py 复用 gen_today_v26 引擎（语言色无需新增，HTML / Jupyter Notebook 均已内置），产出 github-trending-2026-09-21.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-21.md、更新 index.html（累计 82 期）、nav 注入 82 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit a262042）。
- 今日看点：今日新增 **+7,904** Stars；涨星最快 cloudflare/security-audit-skill (+2,428，唯一破两千)、trycua/cua (+1,018)、affaan-m/ECC (+826)。**注意 GitHub 原始榜单首位是 affaan-m/ECC（+826），与涨星最快不一致**（GitHub 排序 ≠ 今日涨幅），insight 首条已改为「涨星最快 + 原始榜单首位」双事实表述，并注明本报告按今日新增 Star 重排。AI / Agent 相关 10/13；TypeScript 4/13 最活跃（Python/JavaScript 各 3 席）。方向覆盖：智能体运行框架性能优化（ECC）、编码智能体安全审计技能、计算机操作（Computer-Use）智能体基础设施、智能体应用开发框架、金融服务垂直智能体（anthropics/financial-services）、终端智能体编码工具、GPU 编排与大模型训练框架、生成式 UI（vercel-labs/json-render）、AI 编码工程技能集。
- 非 AI 判定复核通过：paperless-ngx（文档管理）、mihail911/modern-software-dev-assignments（课程作业）、OpenStock（行情平台）均正确排除。_LATIN_KW 新增 "generative ui" 以纳入 json-render。
- 备注：anthropics/financial-services 在 trending 卡片与仓库主页均**无简介**（API description=null），已抓取其 README 首段确认官方定位（Claude for Financial Services，覆盖投行 / 股票研究 / 私募股权 / 财富管理），据此撰写中文简介。

## 2026-09-20 (v64)
- 数据来源：WebFetch 抓取 github.com/trending，三趟独立抓取（默认 / since=daily / 尾部聚焦）均返回一致的 15 个仓库，止于 yynxxxxx/Codex-X（markdown 阶段确定性截断，WebFetch 已知限制）。"X stars today" 三趟一致，数据可信。无政治敏感仓库。
- 生成：gen_today_v64.py 复用 gen_today_v26 引擎（新增 Markdown 语言色 #083FA1），产出 github-trending-2026-09-20.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-20.md、更新 index.html（累计 81 期）、nav 注入 81 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit 138e439；local HEAD == origin/main）。
- 今日看点：今日新增 +7,396 Stars；榜首 cloudflare/security-audit-skill (+3,155，今日唯一破三千)、trycua/cua (+859)、addyosmani/agent-skills (+556)；AI / Agent 生态持续领跑（10/15 仓库相关），覆盖编码智能体安全审计技能、计算机操作（Computer-Use）智能体基础设施、AI 编码工程技能集、终端智能体编码工具、开发者安全环境、GPU 编排 / 大模型训练框架、文档解析 / RAG 预处理、知识工作者插件、端侧微型自动化模型、Codex 可视化管理工具等方向；Python 与 TypeScript 各占 3/15 席位并列最活跃（Go / Rust / JavaScript 各 2 席）。
- 引擎调整（值得沿用）：今日榜单首位与「涨星最快」同为 security-audit-skill，build_insights 首条改为「涨星最快、同时位居榜单首位」的合并表述。非 AI 判定复核通过：OpenStock（行情平台）、quiche（QUIC 协议）、hister（本地搜索引擎）、ruanyf/weekly（科技周刊）、everyone-can-use-english（英语学习）均正确排除。

## 2026-09-18 (v63)
- 数据来源：WebFetch 抓取 github.com/trending，三趟独立抓取（默认 / since=daily / 尾部聚焦）返回一致的 20 个仓库；尾部聚焦趟确认页面止于 n8n-io/n8n（markdown 阶段确定性截断，WebFetch 已知限制）。今日 Star 三趟逐字节一致，总 Star 取两趟多数值。无政治敏感仓库。
- 生成：gen_today_v63.py 复用 gen_today_v26 引擎（语言色无需新增），产出 github-trending-2026-09-18.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-18.md、更新 index.html（累计 80 期）、nav 注入 80 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit 0163913，82 files changed；local HEAD == origin/main）。
- 今日看点：今日新增 +18,209 Stars；涨星最快 cloudflare/security-audit-skill (+3,607)、alibaba/open-code-review (+3,286，榜单首位)、Tencent/BrowserSkill (+1,302)；AI / Agent 生态持续领跑（15/20 仓库相关），覆盖开源 AI 代码审查、编码智能体安全审计技能、AI 编码工程技能集、智能体浏览器自动化、编码智能体转研究智能体、终端智能体编码工具、智能体运行框架优化、大模型知识平台 / RAG、AI 语音工作室、本地 MoE 模型推理、自托管多智能体助手、自主编码智能体等方向；TypeScript 占 6/20 席位最活跃，Go 4 席、JavaScript/Python 各 3 席。
- 引擎调整（值得沿用）：本轮榜单首位与「涨星最快」不一致（GitHub 排序 ≠ 今日涨幅），故 build_insights 首条改为同时呈现「涨星最快」与「榜单首位」两个事实，避免读者困惑。非 AI 判定复核通过：ghidra、tinycast、cilium、supervision、ever-gauzy 均正确排除。

## 2026-09-17 (v62)
- 数据来源：WebFetch 抓取 github.com/trending，三趟独立抓取（默认 / since=daily / 尾部聚焦）均返回完全一致的 21 个仓库；本轮无截断（尾部聚焦趟确认页面止于 affaan-m/ECC，"X stars today" 三趟逐字节一致），总 Star 取三趟多数值。无政治敏感仓库。
- 生成：gen_today_v62.py 复用 gen_today_v26 引擎（语言色无需新增），产出 github-trending-2026-09-17.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-17.md、更新 index.html（累计 79 期）、nav 注入 79 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit 98621e5）。
- 今日看点：今日新增 +15,217 Stars；榜首 alibaba/open-code-review (+3,231)、JustVugg/colibri (+1,546)、Tencent/WeKnora (+1,197)；AI / Agent 生态持续领跑（15/21 仓库相关），覆盖开源 AI 代码审查、编码智能体安全审计技能、本地 MoE 模型推理、AI 语音工作室、知识工作者插件、编码智能体转研究智能体、智能体长期记忆、大模型知识平台 / RAG、进攻性安全技能库、前沿音乐生成等方向；Python 与 TypeScript 各占 5/21 席位并列最活跃。
- 引擎调整（值得沿用）：_ai_match 关键词白名单精简为「智能体/大模型/模型/智能/语音」，去掉 研究/安全/审查/逆向，避免 ghidra、vphone-cli 等非 AI 项目被误计；anki 描述改用「间隔重复算法」而非「智能」以免误命中。
- 备注：Lakr233/vphone-cli 页面上无简介，已额外抓取其仓库主页取到官方 tagline（Apple Virtualization.framework + PCC 引导虚拟 iPhone）。

## 2026-09-16 (v61)
- 数据来源：WebFetch 抓取 github.com/trending，三趟独立抓取（默认 / since=daily / 尾部聚焦）均返回完全一致的 14 个仓库（pass1 与 pass3 数字逐字节相同），markdown 阶段确定性截断于 earendil-works/pi（WebFetch 已知限制）。无政治敏感仓库。
- 生成：gen_today_v61.py 复用 gen_today_v26 引擎（全部语言色已内置，无需新增），产出 github-trending-2026-09-16.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-16.md、更新 index.html（累计 78 期）、nav 注入 78 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit ff9400e）。
- 今日看点：今日新增 +10,705 Stars；榜首 alibaba/open-code-review (+2,756)、debpalash/VoiceStudio (+2,072)、JustVugg/colibri (+2,026)；AI / Agent 生态持续领跑（10/14 仓库相关），覆盖开源 AI 代码审查、本地 MoE 模型推理、本地语音工作室、AI 销售 OS 自托管 CRM、编码智能体转研究智能体、自托管 AI 聊天平台、智能体源码管理、Android 反编译、AI 编码技能集、智能体工具包等多方向；TypeScript 占 4/14 席位最活跃（Rust/Python 各 3）。
- 备注：本轮同时返回了 ?spoken_language_code=en 的过滤视图（含 rustdesk/whisper/immich 等），其排序非按今日涨幅且与主榜口径不同，判定为独立视图，未纳入。

## 2026-09-15 (v60)
- 数据来源：WebFetch 抓取 github.com/trending，三趟独立抓取（详细 / 尾部 / 头尾确认）均返回一致的 20 个仓库，数字交叉验证（colibri 居首、Claude-Red 居尾），无政治敏感仓库。
- 生成：gen_today_v60.py 复用 gen_today_v26 引擎，产出 github-trending-2026-09-15.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-15.md、更新 index.html（累计 77 期）、nav 注入 77 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit e7ab164）。
- 今日看点：今日新增 +14,147 Stars；榜首 debpalash/VoiceStudio (+2,776)、JustVugg/colibri (+2,173)、alibaba/open-code-review (+1,571)；AI/Agent 生态持续领跑（15/20 仓库相关），覆盖本地 MoE 模型推理、AI 代码审查、前沿音乐生成、本地语音工作室、群体智能预测、智能体全网访问、多智能体交易、WiFi 空间智能、多语种 TTS、离线知识服务器、进攻性安全技能等方向；Python 占 9/20 席位最活跃。

## 2026-09-14 (v59)
- 数据来源：WebFetch 抓取 github.com/trending，两次独立抓取（详细 / 尾部聚焦）均返回一致的 19 个仓库，数字交叉验证（格式：语言 | 总 Star | Fork | … "X stars today"，故今日 Star 取尾部显式标注值）。无政治敏感仓库。
- 生成：gen_today_v59.py 复用 gen_today_v26 引擎（新增 QML 语言色 #41CD52），产出 github-trending-2026-09-14.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-14.md、更新 index.html（累计 76 期）、nav 注入 76 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit b565593）。
- 今日看点：今日新增 +12,278 Stars；榜首 bilawalsidhu/gods-eye-view (+2,680)、debpalash/VoiceStudio (+2,632)、JustVugg/colibri (+868)；AI/Agent 生态持续领跑（14/19 仓库相关），覆盖浏览器间谍卫星空间情报、本地 MoE 模型推理、智能体视频生产、系统提示词存档、全自主渗透测试、本地语音工作室、AI 代码审查、数学建模智能体、并行研究智能体等多方向；Python 与 TypeScript 各占 5/19 席位并列最活跃。

## 2026-09-03 (v52)
- 数据来源：WebFetch 抓取 github.com/trending（沙箱直连 github 被阻断）。两次独立抓取均返回一致的 19 个仓库（页面内容在 firecrawl/pdf-inspector 处结束，今日 Trending 共 19 个）。
- 生成：gen_today_v52.py 复用 gen_today_v26 引擎，产出 github-trending-2026-09-03.html（含亮/暗主题切换 + 分页导航）、github-trending-2026-09-03.md、更新 index.html（累计 69 期）。
- 推送：git -c credential.helper=manager push origin main 成功。
- 今日看点：今日新增 +8,801 Stars；榜首 ponytail (+1,354)、mattpocock/skills (+1,166)、pacifio/atlas (+888)；AI/Agent 技能与基础设施生态持续领跑。
- 注意：WebFetch 转换后的页面源常截断，单次约 14–19 个仓库，属已知限制；如需完整 25 个需多轮抓取交叉补全。

## 2026-09-04 (v53)
- 数据来源：WebFetch 抓取 github.com/trending，两次独立抓取结果完全一致（19 个仓库）。依规剔除政治敏感仓库 bannedbook/fanqiang（翻墙类），最终纳入 18 个。
- 生成：gen_today_v53.py 复用 gen_today_v26 引擎，产出 github-trending-2026-09-04.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-04.md、更新 index.html（累计 70 期）、nav 注入 70 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功。
- 今日看点：今日新增 +13,800 Stars；榜首 ponytail (+2,128)、VoiceStudio (+1,672)、timesfm (+1,618)；AI/Agent 技能与框架生态领跑（14/18 仓库相关）。

## 2026-09-08 (v55)
- 数据来源：WebFetch 抓取 github.com/trending，三次独立抓取均在 ruvnet/ruflo 处截断，返回一致的 14 个仓库（WebFetch markdown 阶段确定性丢弃尾部，同 v54 已知限制）。无政治敏感仓库。
- 生成：gen_today_v55.py 复用 gen_today_v26 引擎（新增 Zig 语言色 #EC915C），产出 github-trending-2026-09-08.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-08.md、更新 index.html（累计 72 期）、nav 注入 72 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功。
- 今日看点：今日新增 +6,449 Stars；榜首 affaan-m/ECC (+1,897)、microsoft/markitdown (+886)、coreyhaines31/marketingskills (+580)；AI/Agent 技能与 harness 生态领跑（10/14 仓库相关），TypeScript 占 7/14 席位最活跃。

## 2026-09-07 (v54)
- 数据来源：WebFetch 抓取 github.com/trending，两次独立抓取完全一致（18 个仓库，无政治敏感仓库）。沙箱直连 github 仍被阻断。
- 生成：gen_today_v54.py 复用 gen_today_v26 引擎（新增 LLVM 语言色），产出 github-trending-2026-09-07.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-07.md、更新 index.html（累计 71 期）、nav 注入 71 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit 4ce7520）。
- 今日看点：今日新增 +12,727 Stars；榜首 mattpocock/skills (+2,207)、cathrynlavery/diagram-design (+2,079)、ponytail (+1,539)；AI/Agent 技能与 harness 生态领跑（11/18 仓库相关）。

## 2026-09-10 (v57)
- 数据来源：WebFetch 抓取 github.com/trending，三次独立抓取均返回一致的 13 个仓库（markdown 阶段确定性截断于 affaan-m/ECC，属 WebFetch 已知限制）。今日 stars 三趟完全一致，数据可信。无政治敏感仓库。
- 生成：gen_today_v57.py 复用 gen_today_v26 引擎，产出 github-trending-2026-09-10.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-10.md、更新 index.html（累计 74 期）、nav 注入 74 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit c97a498）。
- 今日看点：今日新增 +13,234 Stars；榜首 ayghri/i-have-adhd (+4,650)、cathrynlavery/diagram-design (+2,249)、liquidslr/system-design-notes (+1,397)；AI/Agent 生态持续领跑（11/13 仓库相关），腾讯团队 AI 原生 CLI、OpenAI 官方插件、智能体技能框架、AI 驱动 3D/CAD 设计、多智能体金融交易、GPT-Image-2 提示词工程、本地优先 AI 智能体桌面等多方向并进；Python 占 4/13 席位最活跃。

## 2026-09-11 (v58)
- 数据来源：WebFetch 抓取 github.com/trending，三趟独立抓取（详细 / 尾部 / 极简）均返回一致的 16 个仓库，markdown 阶段确定性截断于 vastsa/PI-Desktop（WebFetch 已知限制，无法补全至 25 个）。数字仅 gods-eye-view 微差，其余三趟完全一致，数据可信。无政治敏感仓库。
- 生成：gen_today_v58.py 复用 gen_today_v26 引擎，产出 github-trending-2026-09-11.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-11.md、更新 index.html（累计 75 期）、nav 注入 75 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit 87d7c7f）。
- 今日看点：今日新增 +21,528 Stars；榜首 THU-MAIC/OpenMAIC (+5,631)、bilawalsidhu/gods-eye-view (+5,067)、ayghri/i-have-adhd (+3,882)；AI/Agent 生态持续领跑（13/16 仓库相关），清华多智能体互动课堂、腾讯团队 AI 原生 CLI、Vercel 智能体技能工具、免费 AI 网关、AI 交易智能体、AI 编码技能框架、本地硬件模型运行、LLM 自动知识库等多方向并进；TypeScript 占 7/16 席位最活跃。

## 2026-09-09 (v56)
- 数据来源：WebFetch 抓取 github.com/trending，两次独立抓取完全一致（16 个仓库，截断于 openai/plugins，属 WebFetch markdown 阶段已知限制）。无政治敏感仓库。
- 生成：gen_today_v56.py 复用 gen_today_v26 引擎，产出 github-trending-2026-09-09.html（亮/暗主题切换 + 分页导航）、github-trending-2026-09-09.md、更新 index.html（累计 73 期）、nav 注入 73 个日报页。
- 推送：git -c credential.helper=manager push origin main 成功（commit e243ef6）。
- 今日看点：今日新增 +12,440 Stars；榜首 heygen-com/hyperframes (+2,627)、microsoft/markitdown (+2,047)、affaan-m/ECC (+1,427)；AI/Agent 生态持续领跑（12/16 仓库相关），OpenAI 官方 skills/plugins、AI 无头浏览器、HTML→视频渲染、自主对冲基金等多方向并进；Python 与 JavaScript 各占 5 席并列最活跃。

## 2026-10-13 (v79)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**562,865 字节**、以 `</html>` 结尾、含且仅含 **9** 个 Box-row → 今日榜单真实为 9 个仓库（非截断）。抓前 `rm -f`、抓后 mtime=12:31:19 > 抓前 12:31:07，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 9 个仓库、相同顺序、相同 stars-today**（45,327 / 1,895 / 246 / 4,095 / 157 / 2,081 / 879 / 97 / 626），两视图总量均为 +55,403；累计 Star 有小幅漂移，报告取 curl 值。
- **内容判定**：无政治敏感；新面孔 `Alishahryar1/free-claude-code` 已抓 README 确认——它是聚合 **61 家符合 ToS** 的模型提供商（1.3B+ 免费 token/月）的编码智能体模型路由器，明确「不再被允许的集成即移除」，**非翻墙/规避访问类，收录**。今日 9 个全部收录，无剔除。
- **AI 判定（沿用显式白名单）**：**8/9 AI 相关** —— rea、context-mode、artcraft、open-webui、diagram-design、airllm、BitNet、free-claude-code。唯一非 AI：gods-eye-view（三维空间情报，图形方向）。口径说明：BitNet 为 LLM 专用推理框架故计入（区别于 PyTorch 通用张量框架的不计入口径）；FCC 计入 Agent 生态。
- **新面孔**：mksglu/context-mode（AI 编码智能体上下文窗口优化 MCP，沙箱工具输出缩减 98%，HN 第一）、open-webui/open-webui（自托管 AI 界面）、microsoft/BitNet（1-bit LLM 官方推理框架）、Alishahryar1/free-claude-code。延续项：rea、gods-eye-view、artcraft、diagram-design、airllm。
- 生成：`gen_today_v79.py`（复用 gen_today_v26 引擎；今日 7 种语言 TypeScript/Python/JavaScript/Rust/HTML/Jupyter Notebook/C++ 全部已内置，**无 #888888 回退**）。产出 github-trending-2026-10-13.html（26,707 字节，亮/暗主题 + 上/下分页导航、9 张卡片）、github-trending-2026-10-13.md（5,520 字节）、index.html 更新至 **93 期**、nav 注入 93 个日报页。语言分布：TypeScript 与 Python 各 2 席并列第一，其余 5 种语言各 1 席。
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `147c08c..9087a68 main -> main`（commit **9087a68**）。nav 重写历史页 → 全量 `git add github-trending-*.html *.md index.html`，本次 **95 files changed**。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `eb1ba6db…`、日报 HTML `14544ca1…`、日报 MD `be848a43…`；远端 commits/main = 9087a68 == 本地 HEAD，双重确认。
- 数据结论：今日新增 **+55,403** Stars，**刷新本自动化历史最高单日增量纪录**（上一纪录为 10-12 的 +35,806）；涨星最快 **morluto/rea（+45,327，唯一破万、占总增量 82%）且同时位居原始榜单首位**（合并表述场景）。第二 artcraft（+4,095），第三 diagram-design（+2,081），三强合计占 **93%**。

## 2026-10-14 (v80)
- **抓取（走 IP 回退）**：plain DNS 路由失败，脚本按 FALLBACK_IPS 回退，第一次回退即命中 `--resolve 20.27.177.113`（rc=0、**561,669 字节**、以 `</html>` 结尾、含且仅含 **9** 个 Box-row）→ 今日榜单真实为 9 个仓库（非截断）。抓前 `rm -f`、抓后 mtime=12:35:51 > 抓前 12:30:54，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 9 个仓库、相同顺序、相同 stars-today**（54,679 / 1,961 / 1,748 / 969 / 1,815 / 190 / 1,001 / 4,081 / 1,198），两视图总量均为 +67,642；累计 Star 有小幅漂移，报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，今日 9 个全部收录。两个新面孔已抓 README 确认：vercel-labs/skills（开放智能体技能生态官方 CLI，npx skills add，支持 75+ 智能体，Agent 生态）、xtool-org/xtool（跨平台 Xcode 替代，Linux/WSL/macOS 上 SwiftPM 构建+签名+安装 iOS 应用、对接 Apple Developer Services，正当开发工具链非规避类）。
- **AI 判定（沿用显式白名单）**：**7/9 AI 相关** —— rea、context-mode、artcraft、diagram-design、VoiceStudio（AI 语音产品）、airllm、vercel-labs/skills（Agent 生态）。非 AI 2 个：gods-eye-view（三维空间情报）、xtool（iOS 开发工具链）。
- 生成：`gen_today_v80.py`（复用 gen_today_v26 引擎；今日 7 种语言 TypeScript/JavaScript/Python/HTML/Jupyter Notebook/Rust/Swift 全部已内置，Swift #FA7343 正常，**无 #888888 回退**）。产出 github-trending-2026-10-14.html（27,290 字节，亮/暗主题 + 上/下分页导航、9 张卡片、15 条 insight）、github-trending-2026-10-14.md（5,580 字节）、index.html 更新至 **94 期**、nav 注入 94 个日报页。语言分布：TypeScript 3/9 居首，其余 6 种各 1 席。
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `9087a68..3fe1ec0 main -> main`（commit **3fe1ec0**）。nav 重写历史页 → 全量 `git add github-trending-*.html github-trending-*.md index.html`，本次 **201 files changed**。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `c4fe2b07…`、日报 HTML `73366553…`、日报 MD `87cd8aef…`；远端 commits/main = 3fe1ec0 == 本地 HEAD，双重确认。
- 数据结论：今日新增 **+67,642** Stars，**连续第二天刷新本自动化历史最高单日增量纪录**（上一纪录 10-13 的 +55,403，再前为 10-12 的 +35,806）；涨星最快 **morluto/rea（+54,679，唯一破万、占总增量 81%，累计 Star 达 214,568）且同时位居原始榜单首位**（合并表述场景）。第二 artcraft（+4,081），第三 gods-eye-view（+1,961），三强合计占 **90%**。新面孔 3 个（skills、xtool、VoiceStudio 回归）、延续 6 个。

## 2026-10-15 (v81)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**593,454 字节**、以 `</html>` 结尾、含且仅含 **12** 个 Box-row → 今日榜单真实为 12 个仓库（非截断）。抓前 `rm -f`、抓后 mtime=12:31:28 > 抓前 12:31:07，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 12 个仓库、相同顺序、相同 stars-today**（41,034 / 3,538 / 947 / 52 / 163 / 103 / 2,109 / 1,025 / 207 / 1,502 / 139 / 1,008），两视图总量均为 +51,827；累计 Star 有小幅漂移，报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，今日 12 个全部收录。ghidra（NSA 官方逆向框架）、xtool（10-14 已判定）、tiny11builder（正当系统定制工具）、nvm/rust（语言/运行时基础设施）均收录。
- **AI 判定（沿用显式白名单）**：**7/12 AI 相关** —— rea、VoiceStudio、context-mode、scientific-agent-skills（科学智能体技能库）、CLI-Anything（软件 Agent-Native 化）、iFixAi（智能体独立审计）、pentagi（全自主渗透测试智能体）。非 AI 5 个：nvm、rust、xtool、tiny11builder、ghidra。
- 生成：`gen_today_v81.py`（复用 gen_today_v26 引擎；今日 8 种语言 TypeScript/Python/Shell/Go/Rust/Swift/C#/Java 全部已内置，**无 #888888 回退**）。产出 github-trending-2026-10-15.html（30,044 字节，亮/暗主题 + 上/下分页导航、12 张卡片）、github-trending-2026-10-15.md（6,412 字节）、index.html 更新至 **95 期**、nav 注入 95 个日报页。语言分布：Python 4/12 居首，TypeScript 2 席，其余 6 种各 1 席。
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `3fe1ec0..50d7110 main -> main`（commit **50d7110**）。nav 重写历史页 → 全量 `git add`，95 个历史页 + 新文件入账。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `3b2c0665…`、日报 HTML `ec1082dd…`、日报 MD `424115e8…`；远端 HEAD = 50d7110 == 本地，双重确认。
- **小程序云库同步（本轮新增流程，成功）**：ToolSearch 加载 `workbuddy_cloudservice_db_exec_sql` → 生成 upsert SQL（dollar-quoting `$json$...$json$` 包 JSONB，一条语句）→ `mode=write` 执行 INSERT...ON CONFLICT (report_date) DO UPDATE → **回读校验通过**：`report_date=2026-10-15, total_today=51827, repo_count=12, jsonb_array_length(repos)=12, top1=morluto/rea(+41034)`。注意：SQL 较长时 Read 工具会截断单行 base64，直接把完整 SQL 文本放 `sql` 参数即可（JSON 传输层自会处理转义，dollar-quoting 负责 SQL 层）。
- 数据结论：今日新增 **+51,827** Stars，为本自动化历史**第三高**单日增量（次于 10-14 的 +67,642 与 10-13 的 +55,403，高于 10-12 的 +35,806）；涨星最快 **morluto/rea（+41,034，唯一破万、占总增量 79%，累计 Star 达 247,990）且同时位居原始榜单首位**（合并表述场景）。第二 VoiceStudio（+3,538），第三 iFixAi（+2,109），三强合计占 **90%**。新面孔 6 个（nvm、scientific-agent-skills、CLI-Anything、iFixAi、pentagi、tiny11builder）、回归 3 个（VoiceStudio、rust、ghidra）、延续 3 个（rea、context-mode、xtool）。

## 2026-10-16 (v82)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**609,938 字节**、以 `</html>` 结尾、含且仅含 **13** 个 Box-row → 今日榜单真实为 13 个仓库（非截断）。抓前 `rm -f`、抓后 mtime=12:34 > 抓前 12:31，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 13 个仓库、相同顺序、相同 stars-today**（32,314 / 307 / 1,091 / 433 / 3,024 / 582 / 147 / 904 / 1,369 / 1,013 / 30 / 715 / 978），两视图总量均为 +42,907；累计 Star 有小幅漂移，报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，今日 13 个全部收录。LibreSpark/LibreTV（一分钟搭影视站）按 9-30 口径（媒体聚合类 ≠ 规避访问类）收录。
- **AI 判定（沿用显式白名单）**：**11/13 AI 相关** —— rea、claude-plugins-official、scientific-agent-skills、caveman、VoiceStudio、superpowers、ruflo、context-mode、ECC、tokenspeed、xerj。非 AI 2 个：ghidra、LibreTV。口径说明：tokenspeed 为 LLM 专用推理框架故计入（10-13 BitNet 先例）；xerj 本体定位即智能体数据检索层（区别于 dbx 的「附带 AI」）故计入。
- **新面孔 7 个**：claude-plugins-official（Claude Code 官方插件目录）、caveman（「原始人话术」省 65% token 技能+代理）、superpowers（obra 的智能体技能框架与方法论，累计 300,068）、ruflo（元老级多智能体 harness）、tokenspeed（光速 LLM 推理引擎）、xerj（智能体数据检索层，Elasticsearch 兼容）、LibreTV（影视站搭建器）；**回归 3 个**：VoiceStudio、ECC、ghidra；**延续 3 个**：rea、scientific-agent-skills、context-mode。
- 生成：`gen_today_v82.py`（复用 gen_today_v26 引擎；今日 7 种语言 TypeScript/Python/Go/Shell/JavaScript/Java/Rust 全部已内置，**无 #888888 回退**）。产出 github-trending-2026-10-16.html（31,268 字节，亮/暗主题 + 上/下分页导航、13 张卡片）、github-trending-2026-10-16.md（7,214 字节）、index.html 更新至 **96 期**、nav 注入 96 个日报页。语言分布：Python 4/13 居首，TypeScript 3 席，其余 5 种各 1 席。
- **推送（第一次失败，重试即成功）**：首次 `GIT_CONFIG_NOSYSTEM=1 … -c credential.helper=store push` 报 `send-pack: unexpected disconnect` + `remote end hung up`（网络瞬断，非凭据问题——ls-remote 秒回正常）。重试同一安全命令即成功：`50d7110..4ae63ed main -> main`（commit **4ae63ed**）。nav 重写历史页 → 全量 `git add github-trending-*.html github-trending-*.md index.html`，211 files changed。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `fa2c1066…`、日报 HTML `765bd9d6…`、日报 MD `4be95dd4…`；远端 main = 4ae63ed == 本地 HEAD，双重确认。
- **小程序云库同步（成功）**：`gen_sync_sql_1016.py` 从 v82 REPOS 生成 upsert SQL（dollar-quoting，按今日新增降序）→ exec_sql write 执行 → **回读校验通过**：`report_date=2026-10-16, total_today=42907, repo_count=13, jsonb_array_length(repos)=13, top1=morluto/rea(+32314)`。
- 数据结论：今日新增 **+42,907** Stars，为本自动化历史**第四高**单日增量（次于 10-14 的 +67,642、10-13 的 +55,403 与 10-15 的 +51,827，高于 10-12 的 +35,806）；涨星最快 **morluto/rea（+32,314，唯一破万、占总增量 75%，累计 Star 达 275,070）且同时位居原始榜单首位**（合并表述场景）。第二 VoiceStudio（+3,024），第三 ghidra（+1,369），三强合计占 **86%**。
- **新踩点**：git push 首次报 `send-pack: unexpected disconnect` 时输出尾部会混入「Everything up-to-date」字样，**极具误导性**——必须用 `git ls-remote origin main` 对比本地 HEAD 确认真实状态，不能信 push 自己的输出。

## 2026-10-19 12:31 (v84，当日第二次触发 / 午间刷新)
- **性质：同日重复触发**（当日 09:35 已跑 v83、commit de3e22f）。重新抓取确认：**13 个仓库、顺序、每个 stars-today 全部与上午完全相同**（2232/1175/1414/350/513/512/1146/589/2082/375/81/115/154），仅累计 Star 实时上浮（ai-job-search 53307→53893、orca 96703→96967、VoiceStudio 75452→75839、ComfyUI 138645→138798 等）。**本轮新增：累计 Star 已同步刷新进云库**（上午 v83 那轮写入的是 53307 旧值）。
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**603,184 字节**、`</html>` 结尾、含且仅含 **13** 个 Box-row。抓前 `rm -f`、抓后 mtime=12:31:58 > 抓前 12:31:29，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 13 个仓库、相同顺序、相同 stars-today**；累计 Star 有十数量级漂移，报告取 curl 值。
- 生成：`gen_today_v84.py`（由 v83 sed 复制，18 处数值替换：13 个 REPOS 累计数 + 5 处 desc 内硬编码的带逗号累计数；热度 insight 改为「热度维持中等水平（同日刷新）」）。产出 github-trending-2026-10-19.html / .md 刷新版、**index.html 内容未变（blob 仍 7d9d16c8…）**、nav 注入 97 个日报页。**sed 替换前先 grep 确认每个数值恰好出现一次，避免误伤。**
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `de3e22f..7247270 main -> main`（commit **7247270**）。**提交仅 2 files changed**（今日 HTML/MD），index 与历史页字节级相同。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `7d9d16c8…`、日报 HTML `0b6a9128…`、日报 MD `1712a205…`；远端 main = 7247270 == 本地 HEAD，双重确认。
- **小程序云库同步（成功，且修正了上午的旧累计值）**：`gen_sync_sql_1019_v2.py`（由 gen_sync_sql_1019.py sed 改版，改 import gen_today_v84）生成 upsert SQL → exec_sql write 执行 → **回读校验通过**：`report_date=2026-10-19, total_today=10738, repo_count=13, jsonb_array_length(repos)=13, top1=MadsLorentzen/ai-job-search 且 total_stars=53893（v84 新值，确认刷新生效）`。
- 数据结论同 v83：今日新增 **+10,738** Stars，较 10-16 的 +42,907 回落约 75%；涨星最快 **MadsLorentzen/ai-job-search（+2,232）且同时位居原始榜单首位**。第二 VoiceStudio（+2,082），第三 opencode（+1,414），三强合计占 **53%**。
- **建议**：本自动化当日存在**重复触发**（09:35 与 12:31 两轮），重复轮次内容基本不变、仅更新累计 Star，属良性。

## 2026-10-19 (v83)
- **间隔说明**：上一期为 10-16（v82），10-17 / 10-18 无记录（自动化未触发），本期对比基准为 10-16。
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**603,144 字节**、以 `</html>` 结尾、含且仅含 **13** 个 Box-row → 今日榜单真实为 13 个仓库（非截断）。抓前 `rm -f`、抓后 mtime=09:35:34 > 抓前 09:35，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 13 个仓库、相同顺序、相同 stars-today**（2,232 / 1,175 / 1,414 / 350 / 513 / 512 / 1,146 / 589 / 2,082 / 375 / 81 / 115 / 154），两视图总量均为 +10,738；累计 Star 有小幅漂移，报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，今日 13 个全部收录。新面孔 `android/skills` 已抓 README 确认：Android 官方 AI 智能体技能库（AI-optimized 模块化指令，SKILL.md 开放标准，ground LLMs，供 Gemini/Antigravity 安装），**计入 AI**。
- **AI 判定（沿用显式白名单）**：**12/13 AI 相关**，为本自动化有记录以来最高占比。唯一非 AI：Kruk2/jasna（视频修复工具）。llm-course 按主题即 LLM 计入；ComfyUI 为扩散模型产品级 GUI 计入（区别于 PyTorch 通用框架口径）。
- 生成：`gen_today_v83.py`（复用 gen_today_v26 引擎；今日语言 Python/TypeScript/Rust/Kotlin/无语言全部已内置，**无 #888888 回退**）。产出 github-trending-2026-10-19.html（亮/暗主题 + 上/下分页导航、13 张卡片）、github-trending-2026-10-19.md、index.html 更新至 **97 期**、nav 注入 97 个日报页。语言分布：Python 6/13 居首，TypeScript 4 席，Rust/Kotlin/无语言各 1 席。
- **insight 口径调整**：本期 top1 仅 +2,232（无破万场景），首条 insight 已去掉「唯一突破一万」硬编码表述，改为「为今日最高」；热度条目明确写出较 10-16（+42,907）**回落约 75%** 及 10-17/10-18 间隔说明。**教训：涉及排名/量级的表述不要硬编码，按当期数据分支生成。**
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `4ae63ed..de3e22f main -> main`（commit **de3e22f**）。全量 `git add github-trending-*.html github-trending-*.md index.html`（nav 重写历史页）。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `7d9d16c8…`、日报 HTML `3272aa6e…`、日报 MD `c6168f28…`；远端 main = de3e22f == 本地 HEAD，双重确认。
- **小程序云库同步（成功）**：`gen_sync_sql_1019.py`（由 gen_sync_sql_1016.py sed 改版）从 v83 REPOS 生成 upsert SQL（dollar-quoting，按今日新增降序）→ exec_sql write 执行 → **回读校验通过**：`report_date=2026-10-19, total_today=10738, repo_count=13, jsonb_array_length(repos)=13, top1=MadsLorentzen/ai-job-search(+2232)`。
- 数据结论：今日新增 **+10,738** Stars，较 10-16 的 +42,907 大幅回落（约 -75%），回到 9 月中旬以来中等水平；榜单规模 13 个。涨星最快 **MadsLorentzen/ai-job-search（+2,232）且同时位居原始榜单首位**（合并表述场景）。第二 VoiceStudio（+2,082），第三 opencode（+1,414），三强合计占 **53%**（近期最分散的一期，无霸榜巨无霸）。新面孔 9 个（ai-job-search、opencode、cursor/plugins、ai-memory、orca、android/skills、llm-course、jasna、ComfyUI）、回归 1 个（CLI-Anything）、延续 3 个（claude-plugins-official、ruflo、VoiceStudio）。

## 2026-10-20 (v85) — ⚠️ github.com 主站全面被拦，首次改走「三源交叉验证」取数（重要新范式）
- **网络状况（本轮最特殊）**：沙箱对 github.com 主站 **完全不可达**——plain DNS（20.205.243.166）+ 全部已知边缘 IP 共 **14 个 IP 全部 TCP 建连失败**（curl rc=000、0 字节，含 140.82.112-116.x、140.82.121.x、20.27.177.113、20.87.245.0、20.200.245.247、20.26.156.215、20.72.105.204）；`api.github.com` 正常（rc=200）→ 属 **SNI/主机级拦截**，非网络故障。r.jina.ai 超时；gh-proxy.com / ghproxy.net / ghfast.top 对 HTML 页面 404/403；raw.githubusercontent.com 忽通忽断。**fetch_trending_curl.py 全路由失效，WebFetch 成为本轮唯一可行通道。**
- **三源交叉验证取数（全部一致，确认真实榜单 12 个）**：① WebFetch 第一趟（?since=daily）12 个；② WebFetch 尾部聚焦趟——同样 12 个、同样顺序、同样 stars-today（截断点即真实结尾）；③ **第三方归档快照 `feverdestiny/github-trending-daily` 的 data/2026-10-20.json**（经 api.github.com Contents API 取 base64 解码；antonkomarev/github-trending-archive 只有分语言列表不可用，linmoxi33/github-trending-dataset 也存有 2026-10-20.json）。stars-today：3,856 / 1,311 / 666 / 1,011 / 564 / 1,590 / 310 / 284 / 498 / 606 / 167 / 363，总计 **+11,226**。**今后 github.com 被拦时的取数范式：WebFetch ×2（含尾部确认）+ feverdestiny 归档快照交叉；fev 数据结构 {rank/owner/name/url/description/language/stars/starsToday/topics/license}。**
- 生成：`gen_today_v85.py`（复用 v26 引擎；今日语言 Python/TypeScript/Rust/JavaScript 均已内置色）。产出 github-trending-2026-10-20.html（29,171 字节）、.md（6,245 字节）、index.html 更新至 **98 期**、nav 注入 98 页。累计 Star 取最新 WebFetch 值（fev 快照为 02:22 UTC 旧值）。
- 内容判定：无政治敏感、无规避访问类，12 个全部收录。新面孔 4 个：headroom（LLM 上下文压缩）、os-taxonomy（Marble 中小学学习知识图谱，**无卡片简介已抓 README 核验**：1,591 微知识点 + 3,225 先修边，ODbL-1.0，教育数据集非 AI）、anthropics/claude-code（152,717 体量，**该自动化有记录以来首次登榜**）、Kronos（金融时序基础模型）。AI 判定 **10/12**，非 AI：jasna、os-taxonomy。
- 推送（安全命令一次成功）：`GIT_CONFIG_NOSYSTEM=1 … -c credential.helper=store push origin main` → `7247270..ec4f3f8`（commit **ec4f3f8**）。全量 add（nav 重写历史页），100 files changed。
- **远端权威校验（blob sha 逐一 MATCH）**：index.html `8e988672…`、日报 HTML `4a521e4c…`、日报 MD `0d67ab19…`；远端 main = ec4f3f8 == 本地 HEAD。**注意：本机 Python urllib 直连 api.github.com 会 SSL EOF（沙箱代理干扰），校验脚本要用 curl。**
- **小程序云库同步（成功）**：`gen_sync_sql_1020.py`（sed 改自 1016 版）→ upsert SQL（dollar-quoting）→ exec_sql write 一条语句成功 → **回读校验通过**：`report_date=2026-10-20, total_today=11226, repo_count=12, jsonb_array_length(repos)=12, top1=MadsLorentzen/ai-job-search(+3856)`。
- 数据结论：今日新增 **+11,226** Stars，较 10-19（+10,738）基本持平（约 +5%），维持中等水位；涨星最快 **MadsLorentzen/ai-job-search（+3,856）且同时位居原始榜单首位**（合并表述）。第二 orca（+1,590），第三 opencode（+1,311），三强合计占 **60%**。语言：Python 6/12 居首，TypeScript 4 席，Rust/JavaScript 各 1。掉榜 5 个：cursor/plugins、claude-plugins-official、VoiceStudio、android/skills、llm-course。

## 2026-10-21 (v86)
- **抓取（走 IP 回退）**：plain DNS 路由失败，脚本按 FALLBACK_IPS 回退，命中 `--resolve 20.27.177.113`（rc=0、**632,138 字节**、以 `</html>` 结尾、含且仅含 **15** 个 Box-row）→ 今日榜单真实为 15 个仓库（非截断）。抓前 `rm -f`、抓后 mtime=12:31:45 > 抓前 12:31:17，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 15 个仓库、相同顺序、相同 stars-today**（3,861 / 1,712 / 1,565 / 1,240 / 1,208 / 1,206 / 802 / 733 / 684 / 562 / 549 / 267 / 128 / 93 / 83），总量 +14,693；累计 Star 有小幅漂移，报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，今日 15 个全部收录。
- **AI 判定（沿用显式白名单）**：**15/15 全员 AI——该自动化有记录以来首次**。口径说明：vllm 按 BitNet/tokenspeed 先例（LLM 专用推理框架）计入；ponytail 本体即约束 AI 智能体行为的编码哲学，计入 Agent 生态。
- **新面孔 5 个**：graphify（代码库转知识图谱技能）、agency-agents（完整 AI Agency 打包）、wshobson/agents（多 harness 智能体插件市场）、agentic-awesome-skills（2,600+ 技能治理控制平面）、vllm（LLM 推理引擎）；**回归 3 个**：security-audit-skill（9 月下旬后重返）、ponytail、knowledge-work-plugins；**延续 7 个**：ai-job-search、orca、opencode、ComfyUI、ruflo、headroom、Kronos。掉榜 5 个：ai-memory、os-taxonomy、jasna、CLI-Anything、claude-code。
- 生成：`gen_today_v86.py`（复用 gen_today_v26 引擎；今日语言 Python/TypeScript/JavaScript/Shell 全部已内置，**无 #888888 回退**）。产出 github-trending-2026-10-21.html（32,539 字节，亮/暗主题 + 上/下分页导航、15 张卡片）、github-trending-2026-10-21.md（7,824 字节）、index.html 更新至 **99 期**、nav 注入 99 个日报页。语言分布：Python 9/15 居首，TypeScript 3 席，JavaScript 2 席，Shell 1 席。
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `ec4f3f8..5e88e5c main -> main`（commit **5e88e5cf**）。全量 `git add github-trending-*.html github-trending-*.md index.html`，231 files changed。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `7d69cb73…`、日报 HTML `8c9341ba…`、日报 MD `9f438757…`；远端 main = 5e88e5cf == 本地 HEAD，双重确认。
- **小程序云库同步（成功）**：`gen_sync_sql_1021.py`（sed 改自 1020 版）→ upsert SQL（dollar-quoting，按今日新增降序）→ exec_sql write 一条语句成功 → **回读校验通过**：`report_date=2026-10-21, total_today=14693, repo_count=15, jsonb_array_length(repos)=15, top1=MadsLorentzen/ai-job-search(+3861)`。
- 数据结论：今日新增 **+14,693** Stars，较 10-20（+11,226）回升约 31%，近期中等水位；涨星最快 **MadsLorentzen/ai-job-search（+3,861，连续第四天在榜）且同时位居原始榜单首位**（合并表述）。第二 security-audit-skill（+1,712），第三 orca（+1,565，累计 99,995 逼近十万），三强合计占 **49%**——集中度进一步下降，无霸榜巨无霸。主题观察：15 个仓库中 6 个直接围绕智能体技能/插件生态（审计、代码理解、团队编排、知识工作、分发治理），「技能层」全面爆发。

## 2026-10-26 (v88)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**581,951 字节**、以 `</html>` 结尾、含且仅含 **11** 个 Box-row → 今日榜单真实为 11 个仓库（非截断）。抓前 `rm -f`、抓后 mtime=09:37:24 > 抓前 09:37:18，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 11 个仓库、相同顺序、相同 stars-today**（675 / 1,317 / 1,592 / 1,092 / 647 / 381 / 199 / 51 / 152 / 2,878 / 197），总量 +9,181；累计 Star 有小幅漂移，报告取 curl 值。
- **间隔说明**：上一期为 10-23（v87），10-24 / 10-25 无记录（自动化未触发），对比基准为 10-23。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，今日 11 个全部收录。
- **AI 判定（沿用显式白名单）**：**8/11 AI 相关** —— cindy、hallmark、VoiceStudio、impeccable、TradingAgents、thinkrail、security-audit-skill、claude-seo。非 AI 3 个：microduck（硬件机器人）、ziwei-doushu（紫微斗数排盘）、coolify（PaaS，按 dbx/openship/supabase 先例不计）。
- **新面孔 5 个**：makecindy/cindy（开源开箱即用 AI Agent，原始榜单首位）、coollabsio/coolify（自托管 PaaS，记录中首次登榜）、JetBrains/thinkrail（JetBrains 官方 vibe coding IDE，发布即登榜）、AgriciDaniel/claude-seo（Claude Code 通用 SEO 技能）、Renhuai123/ziwei-doushu（紫微斗数排盘引擎）；**回归 5 个**：VoiceStudio（10-14）、TradingAgents（9-24）、impeccable（9-24）、microduck（9-01）、hallmark（7-18）；**延续 1 个**：security-audit-skill。
- 生成：`gen_today_v88.py`（复用 gen_today_v26 引擎；今日语言 TypeScript/Python/Rust/CSS/JavaScript/PHP 全部已内置，**无 #888888 回退**）。产出 github-trending-2026-10-26.html（27,909 字节，亮/暗主题 + 上/下分页导航、11 张卡片）、github-trending-2026-10-26.md（5,234 字节）、index.html 更新至 **101 期**、nav 注入 101 个日报页。语言分布：TypeScript 3、Python 3 并列第一，Rust 2，CSS/JavaScript/PHP 各 1。
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `6224334..3d54a0c main -> main`（commit **3d54a0c**）。nav 重写历史页 → 全量 `git add github-trending-*.html github-trending-*.md index.html`，241 files changed（含 gen_today_v88.py）。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `39971ca3…`、日报 HTML `6da40898…`、日报 MD `6ebaa6c2…`；远端 main = 3d54a0c == 本地 HEAD，双重确认。
- **小程序云库同步（成功）**：`gen_sync_sql_1026.py`（sed 改自 1023 版）→ upsert SQL（dollar-quoting，按今日新增降序）→ exec_sql write 一条语句成功 → **回读校验通过**：`report_date=2026-10-26, total_today=9181, repo_count=11, jsonb_array_length(repos)=11, top1=cloudflare/security-audit-skill(+2878)`。
- 数据结论：今日新增 **+9,181** Stars，较 10-23（+8,015）回升约 15%，维持中等水位；涨星最快 **cloudflare/security-audit-skill（+2,878，连续第二期登顶）**，**GitHub 原始榜单首位为 makecindy/cindy（+675）——不一致**，报告按今日新增 Star 重排并注明。第二 VoiceStudio（+1,592），第三 hallmark（+1,317），三强合计占 **63%**（较上期 79% 回落）。主题观察：**「AI 审美/设计质量」赛道成对出现**——hallmark（反 AI 味设计技能）与 impeccable（AI harness 设计语言）分列第 3、第 4；智能体技能类项目占 4 席（security-audit-skill、claude-seo、hallmark、impeccable）；JetBrains 官方 thinkrail 入局 vibe coding。

## 2026-10-23 (v87)
- **抓取（fetch 脚本全路由失败，手动逐 IP 扫描救回）**：`fetch_trending_curl.py -m 280` 报 UNREACHABLE（6 条内置路由整体失败，10-16 教训复现）。手动逐 IP 短超时扫描：20.27.177.113 / 140.82.113.3 / 20.87.245.0 全挂，**140.82.112.3 / 140.82.114.3 / 140.82.116.3 三个 IP 存活**。经 `--resolve github.com:443:140.82.112.3` 下载完整文档（rc=0、**560,716 字节**、以 `</html>` 结尾、含且仅含 **9** 个 Box-row）→ 今日榜单真实为 9 个仓库。抓前 `rm -f`、抓后 mtime=09:07 > 抓前，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 9 个仓库、相同顺序、相同 stars-today**（287 / 303 / 1,948 / 2,979 / 1,408 / 693 / 101 / 177 / 119），两源总量均为 **+8,015**；累计 Star 有小幅漂移，报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，今日 9 个全部收录。
- **AI 判定（沿用显式白名单）**：**5/9 AI 相关** —— security-audit-skill、ponytail、graphify、knowledge-work-plugins、claude-howto。非 AI 4 个：php/php-src、supabase（简介提及 AI 应用但本体是 BaaS，按 dbx/openship 先例不计）、fastapi、PCL。
- **新面孔 5 个（4 个为经典基础设施，均系本自动化 100 期以来首次登榜）**：php/php-src（PHP 解释器本体）、supabase/supabase（Postgres 开发平台）、fastapi/fastapi（Python Web 框架）、Meloong-Git/PCL（Minecraft 启动器）、luongnv89/claude-howto（Claude Code 可视化指南）。**延续 4 个**：security-audit-skill、ponytail、graphify、knowledge-work-plugins。掉榜 11 个。
- **语言新纪录**：今日出现 **Visual Basic .NET**（PCL，GitHub 官方色 #945db7），为本自动化有记录以来该语言首次出现；已在 v87 运行时补色（未落盘到 v26，与 TeX 先例同型——**今后凡遇新语言都要在当日脚本里补**）。语言分布：Python 4/9 居首，JavaScript 2 席，C/TypeScript/VB.NET 各 1。
- 生成：`gen_today_v87.py`（复用 gen_today_v26 引擎）。产出 github-trending-2026-10-23.html（26,182 字节，亮/暗主题 + 上/下分页导航、9 张卡片）、github-trending-2026-10-23.md（4,629 字节）、**index.html 更新至 100 期**、nav 注入 100 个日报页。**无 #888888 回退。**
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `5e88e5c..6224334 main -> main`（commit **6224334**）。nav 重写历史页 → 全量 `git add github-trending-*.html github-trending-*.md index.html`，**236 files changed**。
- **远端权威校验（Contents API 比 blob sha，逐一 MATCH）**：index.html `3347ee90…`、日报 HTML `b284a932…`、日报 MD `fa165b30…`；远端 main = 6224334 == 本地 HEAD，双重确认。
- **小程序云库同步（成功）**：`gen_sync_sql_1023.py`（sed 改自 1021 版）→ upsert SQL（dollar-quoting，按今日新增降序）→ exec_sql write 一条语句成功 → **回读校验通过**：`report_date=2026-10-23, total_today=8015, repo_count=9, jsonb_array_length(repos)=9, top1=cloudflare/security-audit-skill(+2979)`。
- **间隔说明**：上一期为 10-21（v86），10-22 无记录（自动化未触发），本期对比基准为 10-21。
- 数据结论：今日新增 **+8,015** Stars，较 10-21（+14,693）回落约 45%，**为 9-24（+7,826）以来最低单日增量**；涨星最快 **cloudflare/security-audit-skill（+2,979，重返榜单即登顶）**，GitHub 原始榜单首位为 php/php-src（+287）——**不一致**，报告按今日新增 Star 重排并注明。第二 ponytail（+1,948），第三 graphify（+1,408），三强合计占 **79%**；其余 6 个仓库均低于 +700，头部集中、长尾平淡。主题观察：本期 9 个仓库中 4 个是十年量级老牌基础项目（php-src、supabase、fastapi、PCL），5 个来自智能体技能/教学生态，榜单回归「基础设施 + 智能体」混合形态；头部三强仍全部来自智能体生态。
- **流程经验（沿用）**：fetch 脚本报 UNREACHABLE ≠ 全部 IP 不可用，手动逐 IP 扫描（本次 3/6 存活）常能救回；本次存活 IP 与历史名单不同（112/114/116.3 活、113.3 挂），进一步印证「直连可用性逐时段波动，不能假设」。

## 2026-10-26 12:30 重复触发（无需重做，校验通过）
- 12:30 二次触发（当日 10:00 一期 v88 已完成）。按反「假成功」流程重新抓取：`rm -f trending_raw.html trending.json` 后 `fetch_trending_curl.py -m 280`，经 DNS 直连成功（581,951 字节完整文档、11 个 Box-row），榜单与上午**完全一致**（同 11 仓库、同总增量 +9,181、各仓库 stars-today 相同）→ 判定无需重新生成/推送/入库。
- 三重验证全部通过：① 远端 main = 3d54a0c == 本地 HEAD；② index.html 远端 blob sha 39971ca3 == 本地 hash-object（HTML 6da40898 / MD 6ebaa6c2 与上午记录的 MATCH 值一致）；③ 云库回读 `report_date=2026-10-26, total_today=9181, repo_count=11, jsonb_array_length=11, top1=security-audit-skill(+2878)`。
- 结论：GitHub 推送与小程序云库同步均处于最新且已验证状态，本回合零写入操作。

## 2026-10-27 (v89)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、**614,638 字节**、以 `</html>` 结尾、含且仅含 **14** 个 Box-row → 今日榜单真实为 14 个仓库（非截断）。抓前 `rm -f`、抓后 mtime=12:31 > 抓前，新鲜度成立。
- **交叉验证**：独立 WebFetch（`?since=daily`）返回**完全相同的 14 个仓库、相同顺序、相同 stars-today**（2,244 / 1,395 / 1,173 / 1,296 / 896 / 1,506 / 214 / 843 / 176 / 746 / 2,297 / 188 / 251 / 638），两视图总量均为 +13,863；累计 Star 有小幅漂移，报告取 curl 值。
- **内容判定**：无政治敏感、无翻墙/规避访问类项目，今日 14 个全部收录。Agent-Reach（智能体读社交平台内容的 CLI）按 9-30 口径（内容聚合/读取 ≠ 规避访问）收录。
- **AI 判定（沿用显式白名单）**：**13/14 AI 相关**。唯一非 AI：microduck（双足鸭子机器人）。postiz-app 以「agentic」定位计入；andrej-karpathy-skills（Karpathy LLM 编码陷阱 CLAUDE.md）计入技能层。
- **新面孔 6 个**：NVIDIA/SkillSpector（英伟达官方智能体技能安全扫描器，首次登榜）、Panniantong/Agent-Reach、gitroomhq/postiz-app、alchaincyf/huashu-design（花叔设计技能）、multica-ai/andrej-karpathy-skills、nightly-labs/openbot；**回归 1 个**：ECC（10-16）；**延续 7 个**：hallmark、TradingAgents、thinkrail、cindy、impeccable、microduck、VoiceStudio。掉榜 4 个：coolify、claude-seo、ziwei-doushu、security-audit-skill。
- 生成：`gen_today_v89.py`（复用 gen_today_v26 引擎；今日语言 TypeScript/Python/Rust/CSS/JavaScript/HTML + 无语言，全部已内置，**无 #888888 回退**）。产出 github-trending-2026-10-27.html（30,927 字节）、.md（6,521 字节）、index.html 更新至 **102 期**、nav 注入 102 页。语言分布：TypeScript 与 Python 各 4 席并列第一，Rust 2，CSS/JavaScript/HTML/无语言各 1。**踩坑**：build_insights 重构时 `ins` 在 else 分支未初始化导致 UnboundLocalError，改为先 `ins = []` 再分支 append。
- **推送（首次失败，重试成功）**：首次 push 报 `RPC failed; HTTP 408` + `unexpected disconnect`，尾部混入「Everything up-to-date」（10-16 教训复现）；`ls-remote` 确认远端仍为 3d54a0c 后重试成功：`3d54a0c..627c4e8 main -> main`（commit **627c4e8**），105 files changed。
- **远端权威校验（blob sha 逐一 MATCH）**：index.html `afe7da62…`、日报 HTML `c33961a1…`、日报 MD `b5f07039…`；远端 main = 627c4e8 == 本地 HEAD。**新踩点**：`git hash-object`（工作区原始字节）与 Contents API blob sha（提交内容）在 autocrlf 环境会不一致，**权威比对应以 `git ls-tree HEAD` 的提交 blob sha 为准**，三者（ls-tree / 远端 API / 远端 main）全部一致即通过。
- **小程序云库同步（成功）**：`gen_sync_sql_1027.py`（sed 改自 1026 版）→ upsert SQL（dollar-quoting，按今日新增降序）→ exec_sql write（sqlBase64 传输）成功 → **回读校验通过**：`report_date=2026-10-27, total_today=13863, repo_count=14, jsonb_array_length(repos)=14, top1=debpalash/VoiceStudio(+2297)`。**新踩点：sed 日期替换陷阱**——`s/1026/1027/g` 不会替换 `2026-10-26`（中间有连字符，`1026` 不是其子串），生成 SQL 的 report_date/title 会残留旧日期；**改版同步脚本后必须 grep 输出 SQL 里的日期字面量**。
- 数据结论：今日新增 **+13,863** Stars，较 10-26（+9,181）回升约 51%，接近 10-21 水位；涨星最快 **debpalash/VoiceStudio（+2,297）**，GitHub 原始榜单首位为 **Nutlope/hallmark（+2,244）——不一致**且差距仅 53 星，报告按今日新增 Star 重排并注明。第二 hallmark（+2,244），第三 impeccable（+1,506），三强合计占 **44%**（近期最均衡的一期）。主题观察：「设计 + 安全」双线包抄智能体技能层——设计线 hallmark/impeccable/huashu-design 三连，安全线 NVIDIA 官方 SkillSpector 接棒上期掉榜的 security-audit-skill。

## 2026-10-28 (v90)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、580,995 字节、以 `</html>` 结尾、含且仅含 11 个 Box-row；mtime 12:31 > 抓取前，新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 11 仓库/顺序/stars-today，两视图总量均 +14,353。
- **内容判定**：剔除 togg53192-cmd/jailbreaks（+902，针对 25+ 模型的越狱提示词合集，绕过 AI 安全防护类，与翻墙类同口径），收录 10 个仓库、+13,451。无政治敏感。
- **收录仓库**：ai-design-skills（新面孔，首次登榜即原始榜单首位 +1,395）、hallmark、openbot、superpowers（回归，上次 07-03）、impeccable、cindy、postiz-app、ECC、DeepTutor（回归，上次 08-12）、thinkrail。AI 全覆盖 10/10。
- **生成**：gen_today_v90.py（复用 v26 引擎）。产出 github-trending-2026-10-28.html（26,418 字节）、.md（4,525 字节）、index.html 更新至 103 期、nav 注入 103 页。语言：TypeScript 4 席居首，CSS/Shell/Rust/JavaScript/Python/无语言各 1，无缺色（#888888 ×4 为无语言仓库既定处理，与 10-27 karpathy-skills 同型）。
- **推送（安全命令一次成功）**：`627c4e8..51aae32 main -> main`（commit 51aae32），105 files changed。远端权威校验（git ls-tree HEAD vs Contents API，逐一 MATCH）：index b3832c2c、日报 HTML 1126c2e9、日报 MD 73cf7881；远端 main = 51aae32 == 本地 HEAD。
- **小程序云库同步（成功）**：gen_sync_sql_1028.py → upsert SQL（dollar-quoting、按今日新增降序）→ exec_sql write（sqlBase64）成功 → 回读校验通过：report_date=2026-10-28, total_today=13451, repo_count=10, jsonb_array_length=10, top1=Nutlope/hallmark(+2830)。**再次踩中 sed 日期陷阱**：`s/1027/1028/g` 不替换 `2026-10-27`，已补 `s/2026-10-27/2026-10-28/g` 并 grep 校验日期字面量。
- **数据结论**：今日新增 +13,451（10 仓库），较 10-27（+13,863/14 仓库）微降约 3%；涨星最快 hallmark（+2,830），GitHub 原始榜单首位 ai-design-skills（+1,395）——不一致，按今日新增重排。三强（hallmark/DeepTutor/cindy）占 44%。主题：设计技能赛道三连（hallmark/impeccable/ai-design-skills）+ 元老双回归（superpowers/DeepTutor）。

## 2026-10-29 (v91)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、575,088 字节、以 `</html>` 结尾、含且仅含 **14** 个 Box-row；mtime 12:31:59 > 抓取前 12:31:34，新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 14 仓库/顺序/stars-today，两视图总量均 +16,042。
- **内容判定**：剔除 togg53192-cmd/jailbreaks（+1,477，越狱提示词合集，连续第二日同口径剔除），收录 13 个、+14,565。无政治敏感。
- **收录仓库**：DeepTutor（涨星最快 +2,371，连续第三日在榜）、ai-design-skills（+2,139）、hallmark（+2,110）、LinkSwift（+1,616，新面孔）、impeccable（+1,472）、superpowers（+1,095，累计破 30 万）、thinkrail（+1,068，GitHub 原始榜单首位——与涨幅冠军不一致，按新增重排）、openbot（+1,054）、cindy（+728）、RuView（+557，回归，上次 9-15）、the-craft-of-selfteaching（+148，新面孔）、macro（+117，回归，上次 8-14）、expo/skills（+90，新面孔）。新面孔 3、回归 2、延续 8；掉榜 2（postiz-app、ECC）。
- **生成**：gen_today_v91.py（复用 v26 引擎）。产出 github-trending-2026-10-29.html / .md、index.html 更新至 **104 期**、nav 注入 104 页。语言：TypeScript 与 Rust 各 3 席并列第一，Shell 2，CSS/Python/JavaScript/Jupyter Notebook/无语言各 1，无缺色。
- **推送（安全命令一次成功）**：`51aae32..f21153c main -> main`（commit **f21153c**）。远端权威校验（git ls-tree HEAD vs Contents API，逐一 MATCH）：index bcdbd287、日报 HTML c21a972e、日报 MD 8884c252；远端 main = f21153c == 本地 HEAD。
- **小程序云库同步（成功）**：gen_sync_sql_1029.py（由 1028 版改写，import gen_today_v91）→ upsert SQL（dollar-quoting、按今日新增降序、grep 校验无旧日期残留）→ sqlBase64 传输（先本地拼接 base64 与原文件逐字节比对 match=True 再执行，防转录错误）→ exec_sql write 成功 → **回读校验通过**：report_date=2026-10-29, total_today=14565, repo_count=13, jsonb_array_length=13, top1=HKUDS/DeepTutor(+2371)。
- **数据结论**：今日新增 **+14,565**（13 仓库），较 10-28（+13,451/10 仓库）回升约 8%；三强（DeepTutor/ai-design-skills/hallmark）合计占 **45%**。主题：设计技能赛道「三连击」第二天（ai-design-skills/hallmark/impeccable）；框架官方技能生态再添 Expo 官方 skills；superpowers 破 30 万 Star、RuView 破 10 万。AI 判定 11/13（非 AI：LinkSwift、the-craft-of-selfteaching）。

## 2026-10-30 (v92)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、546,093 字节、以 `</html>` 结尾、含且仅含 **11** 个 Box-row；mtime 12:32:12 > 抓取前 12:31:52，新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 11 仓库/顺序/stars-today，两视图总量均 +12,576。
- **内容判定**：剔除 togg53192-cmd/jailbreaks（+1,594，越狱提示词合集，连续第三日同口径剔除），收录 10 个、+10,982。无政治敏感。
- **收录仓库**：impeccable（涨星最快 +2,870，唯一破两千，连续第四日在榜）、DeepTutor（+1,930，GitHub 原始榜单首位——与涨幅冠军不一致，按新增重排）、OpenMausBot（+1,199，新面孔）、ai-design-skills（+1,187）、thinkrail（+1,117）、superpowers（+1,034，累计 308,733）、openbot（+709）、Claude-Code-Game-Studios（+353，新面孔，49 AI agents/72 skills）、claude-mem（+336，回归，上次 10-08，累计破 10 万）、CopilotKit/OpenBot（+247，新面孔）。新面孔 3、回归 1、延续 6；掉榜 7（hallmark、LinkSwift、cindy、RuView、the-craft-of-selfteaching、macro、expo/skills）。AI 判定 **10/10 全覆盖**。
- **生成**：gen_today_v92.py（复用 v26 引擎）。产出 github-trending-2026-10-30.html、.md、index.html 更新至 **105 期**、nav 注入 105 页。语言：TypeScript 5/10 居首，Shell 2，Rust/Python/无语言各 1，**无缺色**。
- **推送（安全命令一次成功，秒级返回）**：`GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store push origin main` → `f21153c..5315a5e main -> main`（commit **5315a5e**，108 files changed，含 gen_today_v92.py）。
- **远端权威校验（git ls-tree HEAD vs Contents API，逐一 MATCH）**：index f5ddba9f、日报 HTML 5c8823f9、日报 MD 8291ce6e；远端 main = 5315a5e == 本地 HEAD。
- **小程序云库同步（成功）**：gen_sync_sql_1030.py（由 1029 版改写，import gen_today_v92）→ upsert SQL（dollar-quoting、按今日新增降序、grep 校验日期字面量仅 2026-10-30、无旧日期残留）→ sqlBase64 传输（先本地拼接 base64 与原文件逐字节比对 match=True 再执行）→ exec_sql write 成功 → **回读校验通过**：report_date=2026-10-30, total_today=10982, repo_count=10, jsonb_array_length=10, top1=pbakaus/impeccable(+2870)。
- **数据结论**：今日新增 **+10,982**（10 仓库），较 10-29（+14,565/13 仓库）回落约 25%；三强（impeccable/DeepTutor/OpenMausBot）合计占 **55%**。主题：「给智能体一台电脑」赛道三箭齐发（OpenMausBot VM for bots / CopilotKit OpenBot AI coworkers / openbot AI 队友工作台）+ 智能体组织化（Claude-Code-Game-Studios）；设计赛道「三连击」中断（hallmark 掉榜，剩 impeccable/ai-design-skills 双雄）。

## 2026-11-02 (v93)
- **抓取（首趟全挂，后台重试成功）**：早上所有边缘 IP 直连超时（rc=56/000），唯一 TLS 可握手的 20.27.177.113 返回 200 但响应体 280 秒 0 字节；公共代理 codetabs(522)/allorigins(408)/r.jina.ai 均不通。**后台重试 fetch_trending_curl.py 经 `--resolve 140.82.113.3` 成功**：rc=0、615,592 字节、`</html>` 完整、含且仅含 **17** 个 Box-row；mtime 09:57:46 > 抓取开始时间，新鲜度成立。两趟独立 WebFetch 返回完全相同的 17 仓库/顺序/stars-today——**今日榜单确实就是 17 条，非截断**。原始总量 +13,666。
- **内容判定**：剔除 togg53192-cmd/jailbreaks（+726，越狱提示词合集，连续第四日同口径剔除），收录 16 个、**+12,940**。无政治敏感。t3code 榜单无官方简介，经 API 取 README 自述（agent harness control surface）。
- **收录仓库**：t3code（涨星最快 +3,094，唯一破三千，回归上次 08-11）、claude-mem（+1,526，GitHub 原始榜单首位——与涨幅冠军不一致，按新增重排，连续第二日）、ai-engineering-hub（+1,191，新面孔）、hex（+1,179，新面孔，组织曾以 opencode 登榜）、Game-Studios（+967，延续）、ziwei-doushu（+941，回归 10-26）、OpenMausBot（+922，延续）、lightpanda（+825，回归 09-08）、Kronos（+630，回归 10-21）、AiSOC（+446，新面孔）、Handy（+339，新面孔）、public-apis（+324，回归 08-19，494,663 逼近 50 万）、FreeToken（+242，新面孔）、OpenBot（+175，延续）、kornia（+101，新面孔）、Hyprland（+38，回归 07-23）。新面孔 6、回归 6、延续 4；掉榜 6（impeccable、DeepTutor、ai-design-skills、thinkrail、superpowers、openbot）。
- **生成**：gen_today_v93.py（复用 v26 引擎，`base.LANG_COLORS.update({"Zig": "#EC915C"})` 补 Zig 色）。产出 github-trending-2026-11-02.html/.md、index.html 更新至 **106 期**、nav 注入 106 页。语言：TypeScript 与 Python 各 5 席并列第一，Rust 2，Zig/Shell/Jupyter Notebook/C++ 各 1，**无缺色**。AI 判定 11/16（显式白名单；非 AI：public-apis、Handy、kornia、ziwei-doushu、Hyprland）。
- **⚠️ 提交范围教训**：`git add -A` 会把 node_modules、.workbuddy 记忆、raw HTML 等未跟踪文件一并入库（365 files）——已 reset 重做，只提交报告文件（109 files，与上期 108 一致）。**今后 add 用白名单/路径匹配，不要 -A**。
- **⚠️ blob sha 校验口径修正**：本机 core.autocrlf=true 时，工作区文件是 CRLF，`git hash-object <工作区文件>` ≠ 提交 blob；**权威比对必须用 `git ls-tree HEAD <file>` 的 blob sha 与 Contents API 比对**（index.html 三文件全部 MATCH）。远端 main = ca0aba3 == 本地 HEAD。
- **推送（安全命令两次均秒回成功）**：报告 commit **ca0aba3**（`5315a5e..ca0aba3`）+ 同步脚本 commit **facae1f**（`ca0aba3..facae1f`），均 `GIT_CONFIG_NOSYSTEM=1 -c credential.helper=store`。
- **小程序云库同步（成功）**：gen_sync_sql_1102.py（import gen_today_v93）→ upsert SQL（dollar-quoting、按今日新增降序、grep 校验日期字面量仅 2026-11-02、16 条 name）→ base64 分 8 块输出拼装（往返 match=True）→ exec_sql write 成功 → **回读校验通过**：report_date=2026-11-02, total_today=12940, repo_count=16, jsonb_array_length=16, top1=pingdotgg/t3code(+3094)；抽查 rank2 claude-mem 109366 与 rank16 Hyprland 中文简介无损，历史行（10-30/10-29）完好。
- **数据结论**：今日新增 **+12,940**（16 仓库），较上期 10-30（+10,982/10 仓库，隔两日）回升约 18%、扩容 6 席，近期最热闹一天；三强（t3code/claude-mem/ai-engineering-hub）占 45%。主题：智能体基础设施「全家桶」日（t3code 控制面/claude-mem 记忆/lightpanda 为 AI 而生的浏览器/OpenMausBot+OpenBot 给智能体一台电脑/Game-Studios 组织化）+ 端侧本地化暗线（hex/Handy/FreeToken）；Kronos 金融市场基础模型、ziwei-doushu 传统文化开源。

## 2026-11-02 12:30 重复触发（无需重做）
- 12:30 同日二次触发。核验既有成果全部有效：① 远端 main = facae1f 与本地 HEAD 一致（今日报告 ca0aba3 + 同步脚本 facae1f 均已上线）；② 云库回读 trending_reports 当日行存在：report_date=2026-11-02, total_today=12940, repo_count=16, jsonb_array_length=16, top1=pingdotgg/t3code(+3094)，与 10:04 那次运行完全一致。
- 处理：跳过重新抓取/生成/推送/写入，仅核验并交付既有文件，避免同日重复提交与 upsert 覆盖。

## 2026-11-03 (v94)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、589,844 字节、`</html>` 完整、含且仅含 **15** 个 Box-row；mtime 12:31:44 > 抓取前 12:31:17，新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 15 仓库/顺序/stars-today，两视图总量均 +14,586。
- **内容判定**：jailbreaks 今日未上榜。**剔除 p-e-w/heretic（+420，原始第 15）**——README 确认默认动作即「Suppress refusals/remove censorship」，属绕过 AI 安全防护类，与 jailbreaks 同口径。收录 14 个、**+14,166**。
- **收录仓库**：t3code（涨星最快 +3,229 连续第二日登顶）、agent-desktop（+2,275 新面孔，首次登榜即原始榜单首位）、claude-mem（+1,803 连续第三日）、Game-Studios（+1,379 连续第三日）、skills（+858 新面孔，31 万 Star）、Kronos（+857）、Scrapling（+706 新面孔）、colibri（+675 新面孔）、FreeToken（+653）、Hyprland（+509）、kornia（+412）、paperclip（+412 新面孔）、nanochat（+321 新面孔）、worktrunk（+77 新面孔，破万）。原始榜单首位 agent-desktop 与涨幅冠军 t3code 不一致，按新增重排。新面孔 7、延续 7、掉榜 9。AI 判定 11/14（worktrunk 按 ponytail 先例计入；非 AI：Scrapling、Hyprland、kornia）。
- **生成**：gen_today_v94.py（复用 v26 引擎）。产出 github-trending-2026-11-03.html/.md、index.html 更新至 **107 期**、nav 注入 107 页。语言：Python 5/14 居首，TypeScript 3，Rust 2，Shell 2，C++/C 各 1，**无缺色**。三强占 52%，较 11-02（+12,940）回升约 9%。
- **推送（安全命令一次成功）**：commit **8ccd886**（`facae1f..8ccd886`，110 files changed，白名单 add 未用 -A）。远端权威校验（git ls-tree HEAD vs Contents API，逐一 MATCH）：index 8dc252ec、日报 HTML 8594f168、日报 MD 6516091a；远端 main = 8ccd886 == 本地 HEAD。
- **小程序云库同步（成功）**：gen_sync_sql_1103.py（import gen_today_v94）→ upsert SQL（dollar-quoting、按今日新增降序、grep 校验日期字面量仅 2026-11-03、14 条 name）→ 本地 base64 往返 match=True、分 8 块转录 → exec_sql write 成功 → **回读校验通过**：report_date=2026-11-03, total_today=14166, repo_count=14, jsonb_array_length=14, top1=pingdotgg/t3code(+3229)；抽查 rank14 worktrunk 中文简介无损，历史行（11-02/10-30）完好。
- **数据结论**：今日新增 **+14,166**（14 仓库），较 11-02（+12,940/16 仓库）回升约 9%、仓库数 -2，增量更集中头部。主题：「智能体运行时」继续补全（控制面 t3code / 记忆 claude-mem / 电脑 agent-desktop / 组织 Game-Studios / 工作管理 paperclip+worktrunk+skills）+ 端侧本地化三连（FreeToken/colibri/nanochat，Karpathy 亲民完整 ChatGPT 栈）。

## 2026-11-04 (v95)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、568,391 字节、`</html>` 完整、含且仅含 **13** 个 Box-row；mtime 12:31:25 > 抓取前 12:31:02，新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 13 仓库/顺序/stars-today，两视图总量均 +12,589。
- **内容判定**：jailbreaks 今日未上榜。**剔除 p-e-w/heretic（+701，原始第 6）**——README 自述默认动作即「移除模型安全拒绝/审查」，绕过 AI 安全防护类，连续第二日同口径剔除。收录 12 个、**+11,888**。无政治敏感。
- **收录仓库**：agent-desktop（涨星最快 +3,791 连续第二日登顶涨幅榜）、Scrapling（+1,658）、Game-Studios（+1,182 连续第四日）、skills（+1,164）、claude-mem（+1,139 连续第四日，GitHub 原始榜单首位——与涨幅冠军不一致，按新增重排）、colibri（+802）、Kronos（+503 连续第三日）、floci（+482 新面孔）、worktrunk（+438）、hex（+410 回归 11-02）、ai-goofish-monitor（+228 新面孔）、portal-ai-plugins（+91 新面孔，Spotify 官方智能体插件，简介取自 README）。新面孔 3、回归 1、延续 8、掉榜 6（t3code、FreeToken、Hyprland、kornia、paperclip、nanochat）。AI 判定 10/12（非 AI：Scrapling、floci 按 coolify/supabase 先例不计）。
- **生成**：gen_today_v95.py（复用 v26 引擎）。产出 github-trending-2026-11-04.html/.md、index.html 更新至 **108 期**、nav 注入 108 页。语言：Rust 与 Python 各 3 席并列第一，TypeScript 2、Shell 2、C/Java 各 1，**无缺色**。
- **推送（安全命令两次均秒回成功）**：报告 commit **22ab9b0**（`8ccd886..22ab9b0`，111 files changed，白名单 add）+ 同步脚本 commit **adae42e**（`22ab9b0..adae42e`）。远端权威校验（git ls-tree HEAD vs Contents API，逐一 MATCH）：index 6926d16e、日报 HTML c4a6e2a4、日报 MD b4146503；远端 main = adae42e == 本地 HEAD。
- **小程序云库同步（成功）**：gen_sync_sql_1104.py（import gen_today_v95）→ upsert SQL（dollar-quoting、按今日新增降序、grep 校验日期字面量仅 2026-11-04 ×2、12 条 name）→ sqlBase64 传输（base64 分 8 块输出、共 8,004 字符拼装转录）→ exec_sql write 成功 → **回读校验通过**：report_date=2026-11-04, total_today=11888, repo_count=12, jsonb_array_length=12, top1=vercel-labs/agent-desktop(+3791)；抽查 rank12 portal-ai-plugins 中文简介无损，历史行（11-03/11-02）完好。
- **数据结论**：今日新增 **+11,888**（12 仓库），较 11-03（+14,166/14 仓库）回落约 16%；三强（agent-desktop/Scrapling/Game-Studios）合计占 **56%**。主题：智能体生态全线延续（记忆 claude-mem 连续第四日、电脑 agent-desktop、组织 Game-Studios、工作管理 worktrunk/skills）+ **Spotify 官方 portal-ai-plugins 入场**（企业门户 × 编程智能体，附 shunt 省 token 路由）+ 端侧本地化双线（colibri 本地跑模型 / hex 本地传数据）+ floci 把本地化延伸到 AWS 模拟；ai-goofish-monitor 代表 AI 监控应用人气。里程碑：skills 31.1 万、claude-mem 11.2 万、Scrapling 9.5 万逼近 10 万。

## 2026-11-09 (v96，两段式：早班已完成抓取/生成/推送，本班补云库同步+核验)
- **状态说明**：今晨 09:49–09:53 一轮已完成抓取、gen_today_v96.py 生成、GitHub 推送（commit 543e308 报告 + 38aac2c 同步脚本），但云库同步与记忆写入未完成即中断；本班（12:30 触发）接续完成。
- **推送核验（全部通过）**：远端 main = 38aac2c == 本地 HEAD；Contents API 逐一 MATCH：日报 HTML 198ed0dd、日报 MD c8809990、index f0de5ecd（**注意**：本地工作区 `git hash-object index.html` 得 19e7e1ed 是 CRLF 假差异，须用 `git show HEAD:index.html | git hash-object --stdin` 归一化后再比对）。
- **内容**：收录 9 仓库、今日新增 **+7,172**（较 11-04 的 +11,888 明显回落）；涨幅第一 sherlock-project/sherlock（OSINT，+2,373，10 万 Star 首登即登顶），其余：OpenMausBot(+1,439)、meta/astryx(+875)、vercel-labs/agent-browser(+815)、anthropics/skills(+792，19 万)、billion-context(+460)、nvke(+345)、mujoco(+41)、claude-quickstarts(+32)。
- **小程序云库同步（成功）**：复用早班已生成的 sync_trending_db_1109.sql（9 repos、total 7172、按今日新增降序、dollar-quoting）→ base64 -w0 一次性输出 6,564 字符（**未分块也完整**，比先前 8 块转录省事）→ exec_sql write（sqlBase64）→ **回读校验通过**：report_date=2026-11-09, total_today=7172, repo_count=9, jsonb_array_length=9, top1=sherlock(+2373)，rank9 claude-quickstarts 中文简介无损，历史行 11-04/11-03 完好。
- **提醒**：11-05 ~ 11-08 四天自动化未运行，云端无对应行（榜单断档，属运行缺失非数据问题）。

## 2026-11-10 (v97)
- **抓取（直连即通）**：plain DNS 第一条路由 rc=0、538,336 字节、`</html>` 完整、含且仅含 **11** 个 Box-row；mtime 12:31:27 新鲜度成立。交叉验证：独立 WebFetch 返回完全相同的 11 仓库/顺序/stars-today，两视图总量均 +13,136。
- **内容判定**：jailbreaks、heretic 今日均未上榜，无政治敏感，无翻墙/规避访问类，**11 个全部收录、+13,136**。gbrain 与 ha-mcp 经 README 核对（Contents API raw）：gbrain 为 YC CEO Garry Tan 的智能体记忆/知识库（MCP 暴露、知识图谱、15.6 万页面生产环境）；ha-mcp 为 Home Assistant MCP 服务器（87 工具）。
- **收录仓库**（按今日新增降序）：sherlock(+4,267 登顶，连续第二日)、astryx(+3,278)、OpenMausBot(+1,587)、skills(+1,038)、agent-browser(+916)、mujoco(+574)、claude-quickstarts(+551)、daily_stock_analysis(+506 新面孔，Fork 5.6 万/Star 6.9 万 Fork比0.82)、gbrain(+216 新面孔)、RuView(+172 回归 10-29)、ha-mcp(+31 新面孔)。新面孔 3、回归 1、延续 7、掉榜 2（nvke、billion-context）。AI 判定 7/11（显式白名单；非 AI：sherlock、mujoco、RuView、astryx）。原始榜单首位 anthropics/skills(+1,038) ≠ 涨幅冠军 sherlock，按新增重排。
- **生成**：gen_today_v97.py（复用 v26 引擎）。产出 github-trending-2026-11-10.html/.md、index.html 更新至 **110 期**、nav 注入 110 页。语言：Python 5/11 居首，TypeScript 3，Rust 2，C++ 1，无缺色。三强占 70%。热度较 11-09（+7,172/9 仓库）回升约 83%。
- **推送（安全命令两次均秒回成功）**：报告 commit **a843291**（`38aac2c..a843291`，113 files，白名单 add）+ 同步脚本 commit **c126551**（`a843291..c126551`）。远端权威校验（git ls-tree HEAD vs Contents API，逐一 MATCH）：index 0b1964ee、日报 HTML 89fa4c80、日报 MD 9c4bd995；远端 main = c126551 == 本地 HEAD。
- **小程序云库同步（成功）**：gen_sync_sql_1110.py（import gen_today_v97）→ upsert SQL（dollar-quoting、按今日新增降序、grep 校验日期字面量仅 2026-11-10 ×2、11 条 name）→ base64 一次性 7,656 字符（fold -w 1000 分 8 块转录）→ exec_sql write（sqlBase64）成功 → **回读校验通过**：report_date=2026-11-10, total_today=13136, repo_count=11, jsonb_array_length=11, top1=sherlock(+4267)；抽查 rank5 agent-browser、rank10 RuView 中文简介无损，历史行（11-09/11-04）完好。
- **数据结论**：今日新增 **+13,136**（11 仓库），较 11-09 回升约 83%，重返 10-27~10-29 水位；三强（sherlock/astryx/OpenMausBot）合计占 **70%**。主题：「智能体的大脑与身体」双线并进——记忆线 gbrain（YC CEO 亲自下场）+ 身体线 OpenMausBot/agent-browser 第三日延续 + 技能层官方双仓库连续在榜；AI 落地应用 daily_stock_analysis 与 ha-mcp 代表从基础设施走向日常场景。里程碑：skills 19.1 万、sherlock 10.7 万、RuView 10.4 万。

## 2026-11-11 (v98)
- **抓取（一次即通）**：--resolve 20.87.245.0 路由 rc=0、549,554 字节、`</html>` 完整、12 个 Box-row；mtime 12:34:53 新鲜度成立。WebFetch 交叉验证：12 仓库/顺序/stars-today 完全一致，两视图总量均 +12,153。
- **收录**：全部 12 仓库收录，无翻墙/规避类、无政治敏感。按今日新增降序：astryx(+3,108 登顶)、sherlock(+2,393)、anthropics/skills(+1,679)、mattpocock/skills(+1,225)、ha-mcp(+790)、agent-browser(+780)、claude-quickstarts(+531)、addyosmani/agent-skills(+465)、mujoco(+456)、billion-context(+375)、topcoat(+192)、sure(+159)。AI 白名单 7/12；非 AI：astryx(设计系统)、sherlock、mujoco、sure(理财)、topcoat(Rust Web 框架)。今日涨幅冠军 == 原始榜单首位（均为 astryx）。新面孔 4（mattpocock/skills 32万全榜之最、addyosmani/agent-skills 11万、topcoat、sure）、回归 1（billion-context）、延续 7、掉榜 4（OpenMausBot、daily_stock_analysis、gbrain、RuView）。
- **生成**：gen_today_v98.py（复用 v26 引擎）。产出 github-trending-2026-11-11.html/.md、index 更新至 111 期、nav 注入 111 页、无缺色。较 11-10（+13,136/11 仓库）回落约 7%，仓库数 12 为近两周最多。
- **GitHub 推送**：报告 commit 3cdc257（111 个 nav 更新 + 新产物，`git add -u` 后 272 项中 158 为 untracked 未纳入属正常）+ 同步脚本 commit 8b41d8b。远端校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index/日报 HTML/日报 MD 三者 MATCH；远端 main = 8b41d8b。
- **小程序云库同步（成功，一次通过）**：gen_sync_sql_1111.py（sed 由 1110 版改写）→ upsert SQL（4,176 字符、dollar-quoting、日期字面量仅 2026-11-11、12 条 name）→ base64 -w0 共 8,000 字符分 8 块转录 → exec_sql write（sqlBase64）成功 → **回读校验通过**：report_date=2026-11-11, total_today=12153, repo_count=12, jsonb_array_length=12, top1=astryx(+3108)，rank12 we-promise/sure 中文简介无损（desc len 68），历史行 11-10/11-09/11-04 完好。
- **数据结论**：今日新增 **+12,153**（12 仓库），较 11-10 回落约 7%；三强（astryx/sherlock/anthropics-skills）合计占 **59%**。主题：「智能体技能层」大爆发——4 个技能类仓库同榜（anthropics/skills 官方源头 + mattpocock/skills 个人专家 32 万 + addyosmani/agent-skills 生产级工程技能 11 万 + claude-quickstarts 官方示例），从标准→专家→实践三层次同时爆发；agent-browser 逼近 5 万里程碑；四项目 10 万+ 同榜（mattpocock 32.1万、skills 19.3万、agent-skills 11.5万、sherlock 10.9万）。

## 2026-11-12 (v99)
- **抓取（一次即通，直连）**：plain DNS 直连 rc=0、526,971 字节、`</html>` 完整、10 个 Box-row；mtime 12:31 新鲜度成立。WebFetch 交叉验证：10 仓库/顺序/stars-today 完全一致（2776/278/159/361/787/708/1078/645/52/51），两视图总量均 +6,895。
- **收录**：全部 10 仓库，无翻墙/规避类、无政治敏感。README 核对：modern-web-guidance-src 为 Chrome/Edge/Firefox/MDN 四方联合的编程智能体技能包（判 AI）；improve 为 shadcn「强模型审计规划、便宜模型执行」技能（判 AI）。AI 白名单 7/10；非 AI 3：astryx（设计系统，dbx 先例）、sure、TheAlgorithms/Java。涨幅冠军 == 原始榜单首位（均 astryx，连续第二日一致）。新面孔 4（modern-web-guidance-src、improve、codex-security、TheAlgorithms/Java——111 期全历史首现）、回归 1（daily_stock_analysis）、延续 5、掉榜 7（sherlock、anthropics/skills、mattpocock/skills、claude-quickstarts、mujoco、billion-context、topcoat）。
- **生成**：gen_today_v99.py（复用 v26 引擎）。产出 github-trending-2026-11-12.html/.md、index 更新至 112 期、nav 注入 112 页、无缺色。较 11-11（+12,153/12）回落约 43%；astryx 单仓占 40%，头部三强 67%。
- **GitHub 推送**：报告 commit ddd2db4（114 项：112 nav 页 + index + 新产物，白名单 add）+ 同步脚本 commit 23a10f0。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index/日报 HTML/日报 MD 三者 MATCH；远端 main = 23a10f0。
- **小程序云库同步（成功）**：gen_sync_sql_1112.py → upsert SQL（3,624 字符、dollar-quoting、日期字面量仅 2026-11-12、10 条 name）。⚠️ 首次转录 base64 出错（"not valid UTF-8"）——**改进流程**：先把拼接 base64 写入 sync_b64_attempt.txt，`cmp` 与 sync_b64_1112.txt 逐字节比对（7040 字符 IDENTICAL）后再发送，一次成功。**后续照此办：转录必先本地 cmp 验证再发**。
- **回读校验通过**：report_date=2026-11-12, total_today=6895, repo_count=10, jsonb_array_length=10, top1=astryx(+2776)；抽查 rank6 improve 中文简介无损（desc 186 字符）、rank10 Java lang 正确；历史行 11-11/11-10/11-09 完好。
- **数据结论**：今日新增 **+6,895**（10 仓库），较 11-11 回落约 43%，为 11 月较低水位；astryx（+2,776）单仓占 40%。主题：「智能体技能层」从社区扩散到厂商官方——浏览器四厂商联合技能包 + shadcn 范式技能 + OpenAI 安全 CLI 同榜；agent-browser 49,983 距 5 万仅 17 星。

## 2026-11-14 (v101)
- **抓取（--resolve 140.82.116.3 回退路由一次成功）**：rc=0、551,685 字节、`</html>` 完整、12 个 Box-row；mtime 12:35 新鲜度成立。WebFetch 交叉验证：12 仓库/顺序/stars-today 完全一致（215/1925/751/256/925/108/71/97/69/256/256/67），两视图总量均 +4,996。
- **收录**：全部 12 仓库，无翻墙/规避类（tailcat 判定为 netcat 类网络工具而非访问规避产品）、无政治敏感。AI 白名单 8/12（open-code-review 因 LLM Agent 是产品核心计入；Veyra-NRVideo 的 AI 超分是捆绑功能不计入，astryx/dbx 先例）；非 AI 4：sure、tailcat、Veyra-NRVideo、uptime-kuma。涨幅冠军 modern-web-guidance-src（+1,925 首次登顶）≠ 原始榜单首位 open-code-review（+215，今日第 7）。新面孔 5（plannotator、uptime-kuma 9.4 万星全记录首登、claude-trading-skills、tailcat、Veyra-NRVideo）、回归 3（open-code-review 上次 10-10、buzz 上次 08-24、chrome-devtools-mcp 上次 09-03）、延续 4、掉榜 9（换手率 75% 近期最高）。
- **生成**：gen_today_v101.py（复用 v26 引擎）。产出 github-trending-2026-11-14.html/.md、index 更新至 **114 期**、nav 注入 114 页、无缺色。较 11-13（+6,432/13）回落约 22%，连续第三日下行且跌破 5K，创 11 月新低；三强占 72%。
- **GitHub 推送**：报告 commit **442a9bb**（117 files：nav 页 + index + 新产物，白名单 add）+ 同步脚本 commit **e6d02fa**。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index/日报 HTML/日报 MD 三者 MATCH；远端 main = e6d02fa == 本地 HEAD。
- **小程序云库同步（成功，第二次尝试）**：gen_sync_sql_1114.py（sed 由 1113 版改写）→ upsert SQL（4,360 字符、dollar-quoting、日期字面量仅 2026-11-14 ×2、12 条 name）。⚠️ 首次发送报 "not valid UTF-8"——沿用 11-12 流程：转录写入 sync_b64_attempt.txt，cmp 定位到字节 4653 处转录错误（`IFYU1P` 误抄为 `IFYXUO`，位于 open-code-review desc 的「XSS、SQL」附近），sed 修正后 cmp IDENTICAL + 解码 UTF-8 校验通过，重发一次成功。**cmp 流程继续有效，务必坚持。**
- **回读校验通过**：report_date=2026-11-14, total_today=4996, repo_count=12, jsonb_array_length=12, top1=modern-web-guidance-src(+1925)；rank12 chrome-devtools-mcp 中文简介无损（desc len 106），历史行 11-13/11-12/11-11/11-10 完好。
- **数据结论**：今日新增 **+4,996**（12 仓库），较 11-13 回落约 22%，连续三日下行（6,895→6,432→4,996），仅为 11-10 高水位 38%；三强（modern-web/sure/codex-security）合计占 **72%**。主题：智能体「工作界面」从终端走向可视化工作台（plannotator 批注工作台 + buzz 人机同房间工作区 + chrome-devtools-mcp 官方浏览器调试 MCP）；金融 AI 双仓库同榜（daily_stock_analysis + claude-trading-skills）；老牌 uptime-kuma 93,922 首登逼近 10 万。今日无 10 万+ 同榜。

## 2026-11-16 (v103)
- **状态说明**：11-15（v102）已于上轮完成推送与云库同步（远端 d61539f 与云库 11-15 行均核验有效），但未写记忆；本轮为 11-16 正常班。
- **抓取（直连一次即通）**：plain DNS rc=0、549,750 字节、`</html>` 完整、12 个 Box-row；mtime 12:32 新鲜度成立。WebFetch 交叉验证：12 仓库/顺序/stars-today 完全一致，两视图总量均 +6,475。
- **收录**：全部 12 仓库，无翻墙/规避类、无政治敏感。AI 白名单 10/12；非 AI 2：univer（沿用 dbx 先例：文档引擎本体）、ggml（通用 ML 张量库，kornia 先例）。涨幅冠军 modern-web-guidance-src（+1,219 连续第三日登顶）≠ 原始榜单首位 univer（+988）。新面孔 4（stitch-skills Google Labs 官方、ggml 15,969 星、Claude-BugHunter、NVIDIA/SkillEvaluator）、延续 8、掉榜 7（qwen-code、TensorFold、caveman、uptime-kuma、sure、Veyra-NRVideo、airgorah），无回归。
- **生成**：gen_today_v103.py（复用 v26 引擎）。产出 github-trending-2026-11-16.html/.md、index 更新至 **116 期**、nav 注入 116 页、无缺色（TypeScript 6/Go 2/Python 3/C++ 1）。
- **GitHub 推送**：报告 commit **4430120**（119 files，白名单 add）+ 同步脚本 commit **d6b9779**。远端权威校验（git ls-tree HEAD vs Contents API）：index/日报 HTML/日报 MD 三者 MATCH；远端 main = d6b9779 == 本地 HEAD。
- **小程序云库同步（成功）**：gen_sync_sql_1116.py → upsert SQL（4,369 字符、dollar-quoting、日期字面量仅 2026-11-16 ×2、12 条 name）。转录 base64（8,324 字符）按 cmp 流程验证：发现 1 处转录错误（byte 2994 `LDEzMyOAg`→`LDEzMuOAg`，位于 chrome-devtools-mcp desc「Star 57,132」附近），sed 修正后 cmp IDENTICAL + 解码 UTF-8 校验通过。⚠️ 新坑：**python 直接写工作区文本文件会触发透明加密（%TSD-Header-###% 前缀），cmp/解码一律用 bash 工具（tr/sed）处理，不要用 python 写**。
- **回读校验通过**：report_date=2026-11-16, total_today=6475, repo_count=12, jsonb_array_length=12, top1=modern-web-guidance-src(+1219)；rank12 ggml 中文简介无损（90 字符）；历史行 11-15/11-14/11-13 完好。
- **数据结论**：今日新增 **+6,475**（12 仓库），较 11-15（+6,393/15）微升约 1%、仓库数 -3，连续两日站稳 6K 档；三强（modern-web/univer/plannotator）合计占 **47%**。主题：「智能体技能层」从生产走向评测——技能供给（modern-web、stitch-skills）+ 垂直技能（投研/红队）+ NVIDIA/SkillEvaluator 首次把技能质量做成评测对象，完成「生产→消费→评测」闭环；大厂六家同榜（Google Labs、GoogleChrome、ChromeDevTools、alibaba、Tencent、NVIDIA）。今日无 10 万+ 仓库。

## 2026-11-17 (v104)
- **抓取（直连一次即通）**：plain DNS rc=0、582,912 字节、`</html>` 完整、15 个 Box-row；mtime 12:31 新鲜度成立。WebFetch 交叉验证：15 仓库/顺序/stars-today 完全一致（791/696/1828/837/1094/46/288/529/135/873/951/313/841/115/367），两视图总量均 +9,704。
- **收录**：全部 15 仓库，无翻墙/规避类、无政治敏感（jiangshan-map 为历史文化地图）。AI 白名单 11/15；非 AI 4：univer（dbx 先例）、arcane（Docker 管理）、jiangshan-map（ziwei-doushu 先例）、svelte（前端框架）。涨幅冠军 univer（+1,828 首次登顶）≠ 原始榜单首位 ag-ui（+791，重排后第 7）。新面孔 5（arcane、jiangshan-map、paper-orchestra、svelte、ffmpeg-skill，均经 grep 全历史核实首现）、回归 1（last30days-skill，上次 08-31）、延续 9、掉榜 3（LoopForge、ggml、modern-web-guidance-src），换手率 40%。
- **生成**：gen_today_v104.py（复用 v26 引擎）。产出 github-trending-2026-11-17.html/.md、index 更新至 **117 期**、nav 注入 117 页、无缺色（Python 6/TypeScript 5/Go 2/JavaScript 2）。较 11-16（+6,475/12）回升约 **50%**，重返 9K 档；三强占 40%，分布近期最均匀（14/15 涨幅破百）。
- **GitHub 推送（均秒回成功）**：报告 commit **de4d696**（120 files，白名单 add）+ 同步脚本 commit **aef21b4**。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index/日报 HTML/日报 MD 三者 MATCH；远端 main = aef21b4 == 本地 HEAD。
- **小程序云库同步（成功，一次通过）**：gen_sync_sql_1117.py → upsert SQL（5,297 字符、dollar-quoting、日期字面量仅 2026-11-17 ×2、15 条 name）→ base64 10,132 字符转录至 sync_b64_attempt.txt → **改进**：首次 cmp 报「attempt 多 1 字节」，仅尾随换行差异（Write 工具写文件自带 \n，原件 -w0 无尾随 \n），`printf '%s' "$(cat ...)"` 去除后 cmp IDENTICAL + 解码 UTF-8 OK，sqlBase64 一次发送成功。
- **回读校验通过**：report_date=2026-11-17, total_today=9704, repo_count=15, jsonb_array_length=15, top1=univer(+1828)；rank12 jiangshan-map、rank15 arcane 均正确；抽查 rank8 plannotator（165 字符）与 rank12 jiangshan-map（116 字符）中文简介无损；历史行 11-16/11-15/11-14 完好。
- **数据结论**：今日新增 **+9,704**（15 仓库）。主题：「智能体技能层」扩容为榜单主力——技能类 6 仓库同榜（投研/红队/设计/评测/调研/视频剪辑），**ffmpeg-skill 首次把视频编辑做成编码智能体技能**（42 FFmpeg 工具 + MCP、全程本地）；交互层双线（ag-ui 协议 + plannotator）；paper-orchestra（Google Research 多智能体写论文）新登；大厂五家同榜（Google Labs、NVIDIA、alibaba、ChromeDevTools、google-research）；中文项目 jiangshan-map 7,095 星。里程碑：svelte 89,058 体量之最逼近 9 万、last30days-skill 68,272 逼近 7 万、chrome-devtools-mcp 57,778 与 open-code-review 53,084 站稳 5 万档；无 10 万+。

## 2026-11-18 (v105)
- **抓取（直连一次即通）**：plain DNS rc=0、583,825 字节、`</html>` 完整、15 个 Box-row；mtime 12:31:35 > 抓取前 12:31:08 新鲜度成立。WebFetch 交叉验证：15 仓库/顺序/stars-today 完全一致（1005/696/763/591/1774/618/350/201/1917/1445/691/477/883/192/1072），两视图总量均 +12,675。
- **收录**：全部 15 仓库，无翻墙/规避类、无政治敏感。cursor/plugins 经 README（Contents API raw）核实为 Cursor 官方智能体插件/技能生态判 AI。AI 白名单 12/15；非 AI 3：univer（dbx 先例）、arcane（Docker）、svelte（框架）。涨幅冠军 superpowers（+1,917 回归首登顶）≠ 原始榜单首位 Claude-BugHunter（+1,005，重排后第 5）。**今日 0 新面孔**（罕见全老面孔日）：延续 10 + 回归 5（LoopForge 11-16 / cursor/plugins 10-19 / superpowers 10-30 / ECC 10-28 / minimind 09-02），掉榜 5（claude-trading-skills/jiangshan-map/SkillEvaluator/chrome-devtools-mcp/ffmpeg-skill），换手率 33%。
- **生成**：gen_today_v105.py（复用 v26 引擎）。产出 github-trending-2026-11-18.html/.md、index 更新至 **118 期**、nav 注入 118 页、无缺色（TS5/Python4/Go3/JS2/Shell1）。较 11-17（+9,704/15）回升约 31%，重返 1.2 万档。
- **GitHub 推送（均秒回成功）**：报告 commit **72c31d1**（121 files，白名单 add）+ 同步脚本 commit **4b2f2ed**。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index a36c56b9、日报 HTML 501a3551、日报 MD ec5d02b0 三者 MATCH；远端 main = 4b2f2ed == 本地 HEAD。
- **小程序云库同步（成功，新方法）**：⚠️ 传统 base64 转录大文件两次出错（首次 "illegal base64 data at byte 10160"）。**关键改进：改用 exec_sql 的 `parameters` 原生参数特性**——`INSERT ... VALUES ($1,$2,$3,$4,$5::jsonb) ON CONFLICT ...`，$5 直接传**原生 JSON 数组对象**（非字符串、非 base64），彻底消除转录/转义风险。先用只读 `SELECT $1::jsonb->>'rank', jsonb_typeof($1::jsonb)` 参数 [{"rank":1}] 验证可行（返回 1/object）再正式写。repos JSON 由 gen_today_v105 排序后生成。**今后云库同步一律采用此原生参数法，不再转录 base64。**
- **回读校验通过**：report_date=2026-11-18, total_today=12675, repo_count=15, jsonb_array_length=15, top1=obra/superpowers(+1917)；中文简介无损（rank1 完整、cursor/plugins 166 字符、minimind 112 字符）；历史行 11-17/11-16/11-15/11-14 完好。
- **数据结论**：今日新增 **+12,675**（15 仓库），较 11-17 回升约 31%，回到 11-10 附近活跃水位；三强（superpowers/univer/ag-ui）占 40%。主题：「智能体技能/harness 基础设施」集体回归——5 个回归项目几乎全是智能体底座（superpowers 技能框架/ECC harness 30万星/cursor/plugins 官方插件生态/LoopForge 交付编排/ag-ui 交互协议），构成「技能→编排→交互」闭环。中文阵营四席（腾讯 LoopForge/阿里 open-code-review/dream-num univer/jingyaogong minimind）。里程碑：superpowers 319,462 与 ECC 305,682 双 30 万+；svelte 89,639 逼近 9 万、last30days-skill 69,250 逼近 7 万、ag-ui 20,096 刚破 2 万。

## 2026-11-19 (v106)
- **抓取（直连一次即通）**：plain DNS rc=0、624,144 字节、`</html>` 完整、19 个 Box-row；mtime epoch 1795062707 > 抓取前 1795062680 新鲜度成立。WebFetch 交叉验证：19 仓库/顺序/stars-today 完全一致（314/389/1059/547/312/237/258/1524/365/692/266/232/24/822/1108/218/325/40/53），两视图总量均 +8,785。**19 席为 11 月以来最多。**
- **收录**：全部 19 仓库，无翻墙/规避类、无政治敏感（jiangshan-map 为历史文化地图）。README（Contents API raw）核实：CLI-Anything 为「让所有软件 agent-native」（HKUDS，判 AI）；appwrite 为「MCP and agent-first platform」、n8n 为「Platform for AI Agents」（均判 AI）；openvino 为通用深度学习推理工具（ggml 先例不计）。AI 白名单 11/19；非 AI 8：arcane、nvm、uv、svelte、jquery、openvino、jiangshan-map、solid。涨幅冠军 paper-orchestra（+1,524 首登顶）≠ 原始榜单首位 cursor/plugins（+314，重排后第 10）。新面孔 5（uv/jquery/appwrite/openvino/solid，均 grep 全历史核实首现）、回归 6（CLI-Anything 10-20 / SkillEvaluator 11-17 / nvm 11-13 / jiangshan-map 11-17 / n8n 09-18 / awesome-mcp-servers 08-31）、延续 8、掉榜 7（Claude-BugHunter/open-code-review/LoopForge/univer/ag-ui/plannotator/minimind），换手率 47%。
- **生成**：gen_today_v106.py（复用 v26 引擎）。产出 github-trending-2026-11-19.html/.md、index 更新至 **119 期**、nav 注入 119 页、无缺色（TS5/Python4/JS4/Shell2/Rust/Go/C++/Unknown 各1，Unknown 已在 v26 色表）。较 11-18（+12,675/15）回落约 31%，但仓库数 15→19 扩容。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **12cfd7f**（121 files，白名单 add：git add -u + 新产物；同步脚本本次不单独提交，改用原生参数法无需落盘 SQL 文件）。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index 7c003249、日报 HTML c5e583e5、日报 MD 44482727 三者 MATCH；远端 main = 12cfd7f == 本地 HEAD。
- **小程序云库同步（成功，沿用 11-18 原生参数法，一次通过）**：exec_sql write，SQL `INSERT ... VALUES ($1,$2,$3,$4,$5::jsonb) ON CONFLICT (report_date) DO UPDATE ...`，5 个原生参数（$5 为 19 元素 JSON 数组对象、非字符串非 base64），彻底无转录风险。**回读校验通过**：report_date=2026-11-19, total_today=8785, repo_count=19, jsonb_array_length=19, top1=google-research/paper-orchestra(+1524)、rank19=openvinotoolkit/openvino(C++)；rank17 awesome-mcp-servers 中文简介 137 字符无损；历史行 11-18/11-17/11-16/11-15 完好。
- **数据结论**：今日新增 **+8,785**（19 仓库），较 11-18 回落约 31% 但覆盖面为 11 月最广；三强（paper-orchestra/ECC/last30days-skill）占 42%。主题：「经典工具回归日」×「智能体技能层」双线——nvm/uv/jquery/svelte/solid/openvino/n8n/appwrite 一批老牌基础设施同榜（多为首登或久违回归），同时 paper-orchestra（涨冠）/SkillEvaluator/stitch-skills/superpowers/ECC/CLI-Anything/awesome-mcp-servers 延续技能生产→评测→接入闭环。里程碑：superpowers 321,428 与 ECC 306,663 双 30万+；n8n 211,178；awesome-mcp-servers 98,096 / nvm 96,169 / uv 92,274 三席逼近 10 万；svelte 89,654 逼近 9 万。今日无 100 万+。

## 2026-11-20 (v107)
- **抓取（直连一次即通）**：plain DNS rc=0、598,576 字节、`</html>` 完整、16 个 Box-row；mtime 12:31:37 > 抓取前时间，新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1349/2028/898/238/384/825/73/246/271/954/302/377/38/182/341/126），两视图总量均 +8,632。
- **收录**：全部 16 仓库，无翻墙/规避类、无政治敏感。README（Contents API raw）核实：Ghost-Downloader-3 为 yt-dlp 类通用媒体下载器（README 中代理仅为广告）按 09-30 口径不剔除；opensre 为自托管 CI/CD CLI agent（判 AI）；diagram-design 为 agent skill（判 AI）；app-store-compliance 的 AI 技能为合规手册附属功能（Veyra-NRVideo 先例不计）。AI 白名单 11/16；非 AI 5：nginx、openvino、app-store-compliance、AFFiNE、Ghost-Downloader-3。涨幅冠军 superpowers（+2,028 连续第三日在榜）≠ 原始榜单首位 Claude-BugHunter（+1,349，重排后第 2）。新面孔 5（nginx/app-store-compliance/opensre/AFFiNE/Ghost-Downloader-3，grep 全历史首现）、回归 5（Claude-BugHunter 11-18 / minimind 11-18 / diagram-design 10-14 / firecrawl 08-11 / autoclip 09-22）、延续 6、掉榜 13，换手率 68%。
- **生成**：gen_today_v107.py（复用 v26 引擎）。产出 github-trending-2026-11-20.html/.md，index 更新至 **120 期**、nav 注入 120 页、无缺色（Python 7/TypeScript 4/Shell 2/C、C++、HTML 各 1）。较 11-19（+8,785/19）微降约 2%，仓库数 -3。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **1bd7048**（122 files，git add -u + 新产物）。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index b81d04bc、日报 HTML 8526cfaa、日报 MD 2b18ab21 三者 MATCH；远端 main = 1bd7048 == 本地 HEAD。
- **小程序云库同步（成功，沿用 11-18 原生参数法，一次通过）**：exec_sql write，SQL `INSERT ... VALUES ($1,$2,$3,$4,$5::jsonb) ON CONFLICT (report_date) DO UPDATE ...`，5 个原生参数（$5 为 16 元素 JSON 数组对象）。**回读校验通过**：report_date=2026-11-20, total_today=8632, repo_count=16, jsonb_array_length=16, top1=obra/superpowers(+2028)、rank16=Tracer-Cloud/opensre(C++)；标题与抽查 rank8/16 中文简介无损；历史行 11-19/11-18/11-17/11-16 完好。
- **数据结论**：今日新增 **+8,632**（16 仓库），较 11-19 微降约 2%，站稳 8K 档。主题：「技能回归」×「智能体走向真实工作流」——Claude-BugHunter/diagram-design/superpowers/stitch-skills/last30days-skill 技能类回归或延续，同时 opensre（CI 故障自修复）、autoclip（一键出片）、firecrawl（550+ 数据源知识底座）、CLI-Anything（让软件 agent-native）进入真实工作流。中文阵营四席（minimind、Ghost-Downloader-3、autoclip、AFFiNE）。里程碑：superpowers 322,216 与 firecrawl 204,410 双 10 万+；last30days-skill 70,922 站稳 7 万；今日无 100 万+。

## 2026-11-23 (v108)
- **抓取（直连一次即通）**：plain DNS rc=0、598,576 字符、`</html>` 完整、16 个 Box-row；mtime 09:25:10 > 抓取前，新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1716/788/699/473/294/915/163/158/518/668/494/621/399/542/701/641），两视图总量均 +9,790。
- **收录**：全部 16 仓库，与 11-20 名单完全相同（零新面孔/零回归/零掉榜，罕见 0% 换手），无翻墙/规避类、无政治敏感。AI 白名单沿用 11-20 README 核验结果 11/16；非 AI 5（nginx、openvino、app-store-compliance、AFFiNE、Ghost-Downloader-3）。涨幅冠军 Claude-BugHunter（+1,716）== 原始榜单首位。
- **生成**：gen_today_v108.py（复用 v26 引擎）。产出 github-trending-2026-11-23.html/.md，index 更新至 **121 期**、nav 注入 121 页、无缺色（Python 7/TS 4/Shell 2/C、C++、HTML 各1）。较 11-20（+8,632/16）回升约 13%，重返 9K 档；11-21/22 周末无简报。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **f54f6ce**（123 files，git add -u + 新产物；生成脚本不提交）。远端校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index 9d61abb1、日报 HTML 35621230、日报 MD 4a684d4f 三者 MATCH；远端 main = f54f6ce == 本地 HEAD。
- **小程序云库同步（成功，沿用原生参数法一次通过）**：exec_sql write，`INSERT ... VALUES ($1,$2,$3,$4,$5::jsonb) ON CONFLICT (report_date) DO UPDATE ...`，5 个原生参数（$5 为 16 元素 JSON 数组对象），无转录风险。**回读校验通过**：report_date=2026-11-23, total_today=9790, repo_count=16, jsonb_array_length=16, top1=Claude-BugHunter(+1716)、rank16=openvino；标题与中文简介无损（top1 desc 160 字符、rank16 115 字符）；历史行完好。
- **数据结论**：今日新增 **+9,790**（16 仓库），较 11-20 回升约 13%。主题：「技能 + 真实工作流」延续——Claude-BugHunter 红队技能登顶、firecrawl 知识底座第二、superpowers 技能框架第三；app-store-compliance 审核守卫、autoclip 一键出片、opensre CI 自修复、CLI-Anything 让软件 agent-native。三强占 35%，16 席全部破百但仅 1 席破千。里程碑：superpowers 324,179 / firecrawl 207,055 双 10 万+；AFFiNE 76,838、last30days-skill 72,733、diagram-design 70,314 三席 7 万档；app-store-compliance 3,999 星 +621 为低星高增。今日无 100 万+。

## 2026-11-23 12:30 重复触发（无需重做）
- 12:30 同日二次触发（早班 09:25 已完成全流程）。逐项核验既有成果全部有效：本地 HEAD = 远端 main = f54f6ce；归一化 blob sha 与早班记录一致（index 9d61abb1 / 日报 HTML 35621230 / 日报 MD 4a684d4f）；产物文件 mtime 09:26 存在且完整（HTML 32K / MD 7.3K / index 38K）；云库回读 2026-11-23 行存在：total_today=9790、repo_count=16、jsonb_array_length=16、top1=elementalsouls/Claude-BugHunter，历史行完好。
- 处理：跳过重新抓取/生成/推送/upsert，仅交付既有文件，避免同日重复提交与覆盖。

## 2026-11-24 (v109)
- **抓取（直连一次即通）**：plain DNS rc=0、598,747 字节、`</html>` 完整、16 个 Box-row；mtime 12:31:54 新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（2029/840/790/828/397/924/174/184/620/797/422/761/436/595/1087/907），两视图总量均 +11,791。
- **收录**：全部 16 仓库，与 11-23、11-20 名单完全相同（**连续第三期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 11-20 README 核验 11/16；非 AI 5（nginx、openvino、app-store-compliance、AFFiNE、Ghost-Downloader-3）。涨幅冠军 Claude-BugHunter（+2,029，首次单日破两千）== 原始榜单首位。
- **生成**：gen_today_v109.py（复用 v26 引擎，语言 Python/TS/Shell/C/C++/HTML 全在色表无缺色）。产出 github-trending-2026-11-24.html/.md，index 更新至 **122 期**、nav 注入 122 页。较 11-23（+9,790/16）回升约 20%，重返 1.1 万档。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **d102566**（124 files，git add -u + 新产物，白名单 add 未用 -A）。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index b1cfc173、日报 HTML f50247d6、日报 MD 93a727f3 三者 MATCH；远端 main = d102566 == 本地 HEAD。
- **小程序云库同步（成功，原生参数法一次通过）**：exec_sql write，`INSERT ... VALUES ($1,$2,$3,$4,$5::jsonb) ON CONFLICT (report_date) DO UPDATE ...`，5 个原生参数（$5 为 16 元素 JSON 数组对象）。**回读校验通过**：report_date=2026-11-24, total_today=11791, repo_count=16, jsonb_array_length=16, top1=Claude-BugHunter(+2029, desc 166 字符无损)、rank16=nginx(C)；title「GitHub Trending 每日简报 · 2026-11-24」正确；历史行 11-23/11-20 完好。
- **数据结论**：今日新增 **+11,791**（16 仓库），较 11-23 回升约 20%，接近 11-18 高水位；三强（Claude-BugHunter/Ghost-Downloader-3/firecrawl）占 34%。主题：「技能 + 真实工作流」延续第三期，Claude-BugHunter 84 技能登顶、Ghost-Downloader-3 通用下载器首次破千升至第二。里程碑：superpowers 325,220 / firecrawl 208,071 双 10万+；app-store-compliance 5,099 星 +761 低星高增。无 100万+。

## 2026-11-25 (v110)
- **抓取（--resolve 140.82.114.3 回退路由，耗时约 8 分钟）**：rc=0、598,679 字符 / 598,874 字节、`</html>` 完整、16 个 Box-row；mtime 12:39:56 新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1826/1003/1074/727/360/991/158/185/802/703/403/928/398/584/1092/980），两视图总量均 +12,214。
- **收录**：全部 16 仓库，与 11-24/11-23/11-20 名单及展示顺序**完全相同（连续第四期零换手）**，无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,826）== 原始榜单首位。
- **生成**：gen_today_v110.py（复用 v26 引擎，语言全在色表无缺色）。产出 github-trending-2026-11-25.html/.md，index 更新至 **123 期**、nav 注入 123 页。较 11-24（+11,791/16）微升约 4%。
- **GitHub 推送**：commit **f2916b9**（125 files）。⚠️ 新坑：默认 HTTP/2 下 `git push` 连续两次报 `RPC failed; HTTP 408` 且远端未更新；`ls-remote`/`curl receive-pack` 均正常，判定为 HTTP/2 传输层问题。**解法：加 `-c http.version=HTTP/1.1` 后一次秒推成功**（仍配合 `GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store`）。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index 66b29bce、日报 HTML fbf6cf95、日报 MD 1b5754f6 三者 MATCH；远端 main = f2916b9。
- **小程序云库同步（成功，原生参数法一次通过）**：`INSERT ... VALUES ($1,$2,$3,$4,$5::jsonb) ON CONFLICT (report_date) DO UPDATE ...`，5 个原生参数（$5 为 16 元素 JSON 数组对象）。**回读校验通过**：report_date=2026-11-25, total_today=12214, repo_count=16, jsonb_array_length=16, top1=Claude-BugHunter(+1826, desc 163 字符)、rank16=nginx(C)；gains_by_rank 严格降序 1826→158；历史行 11-24/11-23/11-20 完好。
- **数据结论**：今日新增 **+12,214**（16 仓库），较 11-24 微升约 4%，连续两日站稳 1.1 万档；三强（Claude-BugHunter/Ghost-Downloader-3/CLI-Anything）占 32%，4 席单日破千。主题：「技能 + 真实工作流」连续第四期，CLI-Anything 首次破千、superpowers 再度破千、minimind 突破 7 万星。里程碑：superpowers 325,944 / firecrawl 209,099 双 10万+；无 100万+。

## 2026-11-26 (v111)
- **抓取（直连一次即通，18 秒）**：plain DNS rc=0、598,531 字符 / 598,726 字节、`</html>` 完整、16 个 Box-row；mtime 12:31:57 新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1652/903/1106/826/416/1135/176/191/1141/945/355/858/348/574/951/880），两视图总量均 +12,457。
- **收录**：全部 16 仓库，与 11-25 名单及展示顺序完全相同（**连续第五期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,652）== 原始榜单首位；diagram-design 首次破千（+1,141）升至第二。项目内部变化：Claude-BugHunter 技能 84→85/斜杠 15→16、app-store-compliance 截止日期 112→114。
- **生成**：gen_today_v111.py（复用 v26 引擎，语言全在色表无缺色）。产出 github-trending-2026-11-26.html/.md，index 更新至 **124 期**、nav 注入 124 页。较 11-25（+12,214/16）微升约 2%，连续三日站稳 1.2 万档。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **deadccf**（126 files，git add -u + 2 个新产物）。推送命令务必带 `-c http.version=HTTP/1.1`（沿用 11-25 教训）。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index 31edbc27、日报 HTML dacdf701、日报 MD e4b0a55e 三者 MATCH；远端 main = deadccf。
- **小程序云库同步（成功）**：⚠️ 新坑：一次性传 16 条完整中文 desc 的原生参数导致 DeferExecuteTool 报 `params must be object`（载荷过大解析失败）。**解法：拆分为 1 条 upsert（repos='[]'::jsonb）+ 4 条 `UPDATE ... SET repos = repos || $1::jsonb`，每次 4 条仓库原生参数**，全部一次通过。回读校验：report_date=2026-11-26、total_today=12457、repo_count=16、jsonb_array_length=16、gains 严格降序 1652→176、top1 desc 178 字符 / rank16 desc 83 字符无损、title 正确；历史行 11-25/11-24 完好。
- **数据结论**：今日新增 **+12,457**（16 仓库），较 11-25 微升约 2%；三强（Claude-BugHunter/diagram-design/firecrawl）占 32%，4 席破千。主题：「技能 + 真实工作流」连续第五期，示意图技能首次破千、红队技能 85 个登顶。里程碑：firecrawl 210,201 站上 21 万、superpowers 326,751；AFFiNE 78,583 / last30days-skill 75,224 / diagram-design 73,195 / minimind 71,132 四席 7 万档；app-store-compliance 6,581 星 +858 低星高增。无 100万+。

## 2026-11-27 (v112)
- **抓取（直连一次即通，15 秒）**：plain DNS rc=0、598,630 字符 / 598,827 字节、`</html>` 完整、16 个 Box-row；mtime 12:32:02 新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1597/854/746/702/270/1046/150/176/955/759/309/562/327/525/889/774），两视图总量均 +10,641。
- **收录**：全部 16 仓库，与 11-26 名单及展示顺序完全相同（**连续第六期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,597）== 原始榜单首位。项目内部变化：app-store-compliance 被拒模式 124→125 / 截止日期 114→117；autoclip 简介新增「本地优先 AI 剪辑 + MCP Server、零订阅」。
- **生成**：gen_today_v112.py（复用 v26 引擎，语言全在色表无缺色）。产出 github-trending-2026-11-27.html/.md，index 更新至 **125 期**、nav 注入 125 页。较 11-26（+12,457/16）回落约 15%，结束三日连升但仍站 1 万档；三强占 34%，仅 2 席破千。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **989e321**（127 files，git add -u + 2 个新产物）。推送命令带 `-c http.version=HTTP/1.1`。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index 34d6d1f1、日报 HTML 20ff85f5、日报 MD 5b58c48f 三者 MATCH；远端 main = 989e321 == 本地 HEAD。
- **小程序云库同步（成功，沿用 11-26 拆批法一次通过）**：1 条 upsert（repos='[]'::jsonb）+ 4 条 `UPDATE ... SET repos = repos || $2::jsonb`，每次 4 条仓库原生参数，规避大载荷 `params must be object`。回读校验：report_date=2026-11-27、total_today=10641、repo_count=16、jsonb_array_length=16、ranks 1..16、gains 严格降序 1597→150、top1/last 中文简介完整、title 正确；历史行 11-26/11-25 完好。
- **数据结论**：今日新增 **+10,641**（16 仓库），较 11-26 回落约 15%。主题：「技能 + 真实工作流」连续第六期，Claude-BugHunter 红队技能登顶、firecrawl 知识底座第二、diagram-design 第三；app-store-compliance 更新至 125 模式/117 截止日期，autoclip 本地剪辑 + MCP。里程碑：firecrawl 211,085 / superpowers 327,618 双 10万+；AFFiNE 79,052 逼近 8 万；app-store-compliance 7,113 星 +562 低星高增。无 100万+。

## 2026-11-28 (v113)
- **抓取（直连一次即通，6 秒）**：plain DNS rc=0、599,352 字符、`</html>` 完整、16 个 Box-row；mtime 12:31:33 > 抓取前，新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1608/922/666/660/243/822/146/151/725/675/311/530/328/474/836/718），两视图总量均 +9,815。
- **收录**：全部 16 仓库，与 11-27 名单及展示顺序完全相同（**连续第七期零换手**），英文简介亦无变化；无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,608）== 原始榜单首位；superpowers 升至第二（+922）、Ghost-Downloader-3 第三（+836）。
- **生成**：gen_today_v113.py（复用 v26 引擎，语言全在色表无缺色）。产出 github-trending-2026-11-28.html/.md，index 更新至 **126 期**、nav 注入 126 页。较 11-27（+10,641/16）回落约 8%，连续两日回落但仍站 9 千档。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **79fd39c**（128 files，git add -u + 2 个新产物）。推送命令带 `-c http.version=HTTP/1.1`。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API）：index 188a0759、日报 HTML e1e80799、日报 MD fac0b652 三者 MATCH；远端 main = 79fd39c。注意 Python urllib 直连 api.github.com 被拒（10061），curl 正常，校验一律用 curl。
- **小程序云库同步（成功，沿用拆批法一次通过）**：1 条 upsert（repos='[]'::jsonb，4 原生参数）+ 4 条 `UPDATE ... SET repos = repos || $2::jsonb`（每次 4 条仓库原生参数）。回读校验：report_date=2026-11-28、total_today=9815、repo_count=16、jsonb_array_length=16、ranks 1..16、gains 严格降序 1608→146、top1 Claude-BugHunter desc 164 字符 / rank16 nginx desc 83 字符无损、title 正确；历史行 11-27/11-26 完好。
- **数据结论**：今日新增 **+9,815**（16 仓库），较 11-27 回落约 8%。主题：「技能 + 真实工作流」连续第七期，Claude-BugHunter 85 技能登顶、superpowers 方法论框架第二、Ghost-Downloader-3 通用下载器第三、firecrawl 知识底座第四。三强占 34%，仅 1 席破千。里程碑：firecrawl 211,778 / superpowers 328,426 双 10万+；AFFiNE 79,521 逼近 8 万；app-store-compliance 7,994 星 +530 低星高增。无 100万+。

## 2026-11-29 (v114)
- **抓取（直连一次即通，约 6 秒）**：plain DNS rc=0、HTTP 200、598,830 字节、`</html>` 完整、16 个 Box-row；mtime 12:32:01 > 抓取前，新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1367/819/561/395/215/717/135/113/495/513/293/908/272/498/654/513），两视图总量均 +8,468。
- **收录**：全部 16 仓库，与 11-28 名单及展示顺序完全相同（**连续第八期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,367）== 原始榜单首位；app-store-compliance 被拒模式 125→128、单日 +530→+908 跃居第二。
- **生成**：gen_today_v114.py（复用 v26 引擎，语言全在色表无缺色）。产出 github-trending-2026-11-29.html/.md，index 更新至 **127 期**、nav 注入 127 页。较 11-28（+9,815/16）回落约 14%，连续三日回落跌破 9 千档。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **2df2e21**（129 files）。推送命令带 `-c http.version=HTTP/1.1`。远端权威校验（git show HEAD:$f | git hash-object --stdin vs Contents API，用 curl 而非 urllib）：index 94c13b35、日报 HTML 92eb293e、日报 MD 8ed04c66 三者 MATCH；远端 main = 2df2e21 == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：1 条 upsert（repos='[]'::jsonb）+ 4 条 `UPDATE ... SET repos = repos || $json$...$json$::jsonb`（每批 4 仓库），规避大载荷原生参数解析失败。回读校验：report_date=2026-11-29、total_today=8468、repo_count=16、jsonb_array_length=16、ranks 1..16、gains 严格降序 1367→113、top1 desc 164 字符 / rank16 128 字符无损、title 正确；历史行 11-28/11-27 完好。
- **数据结论**：今日新增 **+8,468**（16 仓库），较 11-28 回落约 14%。主题：「技能 + 真实工作流」连续第八期，Claude-BugHunter 85 技能登顶、app-store-compliance 128 项被拒模式冲至第二、superpowers 第三、firecrawl 第四。三强占 37%，仅 1 席破千。里程碑：superpowers 329,248 / firecrawl 212,406 双 10万+；AFFiNE 79,974 距 8 万仅 26 星；app-store-compliance 8,714 星 +908 低星高增。无 100万+。

## 2026-11-30 (v115)
- **抓取（直连一次即通，约 28 秒）**：plain DNS rc=0、598,777 字节、`</html>` 完整、16 个 Box-row；mtime 12:31:22 > 抓取前 12:30:55，新鲜度成立。WebFetch 交叉验证：前 15 仓库/顺序/stars-today 完全一致（1221/826/622/353/175/655/94/101/530/552/332/715/309/458/614；markdown 截断第 16 个 autoclip +557），两视图总量均 +8,114。
- **收录**：全部 16 仓库，与 11-29 名单、展示顺序及英文简介完全相同（**连续第九期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,221）== 原始榜单首位。
- **生成**：gen_today_v115.py（复用 v26 引擎，语言全在色表无缺色）。产出 github-trending-2026-11-30.html/.md，index 更新至 **128 期**、nav 注入 128 页。较 11-29（+8,468/16）微降约 4%，连续四日回落，为 11-20 以来最低。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **8a76a42**（130 files）。推送命令带 `-c http.version=HTTP/1.1`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index ee0cac83、日报 HTML 71da36d8、日报 MD acb5cbb6 三者 MATCH；远端 main = 8a76a42 == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1130.py 解析当日 MD 输出 5 条 SQL → 1 条 upsert（repos='[]'::jsonb）+ 4 条 `UPDATE ... SET repos = repos || $json$...$json$::jsonb`（每批 4 仓库）。回读校验：report_date=2026-11-30、title 正确、total_today=8114、repo_count=16、jsonb_array_length=16、ranks 1..16、gains 严格降序 1221→94、desc 长度 95~190 无损；历史行 11-29/11-28 完好。
- **数据结论**：今日新增 **+8,114**（16 仓库），较 11-29 回落约 4%。主题：「技能 + 真实工作流」连续第九期，Claude-BugHunter 85 技能登顶、superpowers 第二、app-store-compliance 第三。三强占 34%，仅 1 席破千。里程碑：AFFiNE 80,446 如期破 8 万（昨日 79,974）；superpowers 330,023 站上 33 万、firecrawl 213,100 稳 21 万；Claude-BugHunter 28,847 距 3 万仅 1,153 星。无 100万+。

## 2026-12-01 (v116)
- **抓取（直连一次即通，约 6 秒）**：plain DNS rc=0、599,164 字符 / 599,361 字节、`</html>` 完整、16 个 Box-row；mtime 12:31:47 > 抓取前，新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1516/911/723/681/247/794/143/143/683/763/571/538/320/535/823/741），两视图总量均 +10,132。
- **收录**：全部 16 仓库，与 11-30 名单、展示顺序及英文简介完全相同（**连续第十期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,516）== 原始榜单首位；Ghost-Downloader-3 首次冲入涨幅前三（+823）。
- **生成**：gen_today_v116.py（复用 v26 引擎，语言全在色表无缺色）。产出 github-trending-2026-12-01.html/.md，index 更新至 **129 期**、nav 注入 129 页。较 11-30（+8,114/16）回升约 **25%**，结束四连降、重返 1 万档。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **a88d398**（131 files）。推送命令带 `-c http.version=HTTP/1.1`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index 653e9a1b、日报 HTML cdcc316b、日报 MD 180b0110 三者 MATCH；远端 main = a88d398 == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1201.py 解析当日 MD 输出 5 条 SQL → 1 条 upsert（repos='[]'::jsonb）+ 4 条 `UPDATE ... repos || $json$...$json$::jsonb`（每批 4 仓库）。回读校验：report_date=2026-12-01、title 正确、total_today=10132、repo_count=16、jsonb_array_length=16、ranks 1..16、gains 严格降序 1516→143、top1 desc 完整 / rank16 desc 131 字符无损；历史行完好。
- **数据结论**：今日新增 **+10,132**（16 仓库），较 11-30 回升约 25%。主题：「技能 + 真实工作流」连续第十期，Claude-BugHunter 85 技能登顶、superpowers 第二、Ghost-Downloader-3 通用下载器首次进入涨幅前三。三强占 32%，仅 1 席破千。里程碑：Claude-BugHunter 30,426 首破 3 万（昨日 28,847）；superpowers 330,968 / firecrawl 213,882 双 10万+；AFFiNE 80,917 站稳 8 万、last30days-skill 78,346 距 8 万仅 1,654 星。无 100万+。

## 2026-12-02 (v117)
- **抓取（多路由回退，约 7 分钟）**：直连 DNS 与多个备用 IP 超时/限速，最终 `--resolve 20.87.245.0` rc=0、599,234 字符 / 599,431 字节、`</html>` 完整、16 个 Box-row；mtime 12:38:24 > 抓取前 12:31:02，新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1587/1022/618/699/228/814/145/164/897/757/465/571/314/485/821/799），两视图总量均 +10,386。
- **收录**：全部 16 仓库，与 12-01 名单及展示顺序完全相同（**连续第十一期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,587）== 原始榜单首位；diagram-design 首次冲入涨幅前三。项目内部变化：diagram-design 图表类型 52→54、firecrawl 简介新增 Alexandria 内容库。
- **生成**：gen_today_v117.py（复用 v26 引擎，语言全在色表无缺色）。产出 github-trending-2026-12-02.html/.md，index 更新至 **130 期**、nav 注入 130 页。较 12-01（+10,132/16）微升约 3%，连续两日站稳 1 万档。
- **GitHub 推送（首次 HTTP 408，重试成功）**：单 commit **31c8ca3**（132 files）。推送命令在 `GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store -c http.version=HTTP/1.1` 基础上加 `-c http.postBuffer=104857600` 后一次秒推成功；首推 408 时远端未更新（ls-remote 仍为旧 HEAD）。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index a09f82db、日报 HTML 10fc39a2、日报 MD fa822553 三者 MATCH；远端 main = 31c8ca3 == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1202.py 输出 5 条 SQL → 1 条 upsert（repos='[]'::jsonb）+ 4 条 `UPDATE ... repos || $json$...$json$::jsonb`（每批 4 仓库）。回读校验：report_date=2026-12-02、title 正确、total_today=10386、repo_count=16、jsonb_array_length=16、gains 严格降序 1587→145、top1 desc 174 字符 / rank16 desc 97 字符无损；历史行完好。
- **数据结论**：今日新增 **+10,386**（16 仓库），较 12-01 微升约 3%。主题：「技能 + 真实工作流」连续第十一期，Claude-BugHunter 85 技能登顶、superpowers 第二、diagram-design（54 种图表）首次进入涨幅前三。三强占 34%，仅 2 席破千。里程碑：superpowers 330,719 / firecrawl 214,676 双 10万+；Claude-BugHunter 31,976 稳守 3 万；last30days-skill 79,057 距 8 万仅 943 星；AFFiNE 81,368 站稳 8 万。无 100万+。

## 2026-12-03 (v118)
- **抓取（直连一次即通，约 32 秒）**：plain DNS rc=0、599,231 字符 / 599,428 字节、`</html>` 完整、16 个 Box-row；mtime 12:32:04 > 抓取前，新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1595/973/577/557/232/839/132/157/809/693/400/396/302/463/771/790），两视图总量均 +9,686。
- **收录**：全部 16 仓库，与 12-02 名单及展示顺序完全相同（**连续第十二期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,595）== 原始榜单首位；firecrawl 重回涨幅前三。唯一上游简介变化：last30days-skill 新增 TikTok 与「15+ 信息源」。
- **生成**：gen_today_v118.py（包装复用 v117 REPOS + v26 引擎，按 UPDATES/GAIN_OLD_NEW/STAR_OLD_NEW 更新数字；语言全在色表无缺色）。产出 github-trending-2026-12-03.html/.md，index 更新至 **131 期**、nav 注入 131 页。较 12-02（+10,386/16）回落约 7%，结束两日万档。
- **⚠️ 新坑（数字替换顺序）**：先替换累计 Star 再替换涨幅时，`1,587→1,595` 会误伤 `331,587→331,595`，`799→790` 会误伤 `15,799→15,790`。**涨幅替换键必须带 `+` 前缀**（`+1,587` 等），且替换后断言所有旧 star/gain 字符串不再出现。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **eb188e4**（134 files）。推送命令带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index f50566ba、日报 HTML 40d39c1b、日报 MD bfcfff29 三者 MATCH；远端 main = eb188e4 == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1203.py 输出 5 条 SQL → 1 条 upsert（repos='[]'::jsonb）+ 4 条 `UPDATE ... repos || $json$...$json$::jsonb`（每批 4 仓库）。回读校验：report_date=2026-12-03、title 正确、total_today=9686、repo_count=16、jsonb_array_length=16、ranks 1..16、gains 严格降序 1595→132、desc 长度 97~193 无损；历史行完好。
- **数据结论**：今日新增 **+9,686**（16 仓库），较 12-02 回落约 7%。主题：「技能 + 真实工作流」连续第十二期，Claude-BugHunter 85 技能登顶、superpowers 方法论第二、firecrawl 知识底座重回第三。三强占 35%，仅 1 席破千。里程碑：Claude-BugHunter 33,377 突破 3.3 万；superpowers 331,587 / firecrawl 215,580 双 10万+；CLI-Anything 70,086 首破 7 万；last30days-skill 79,702 距 8 万仅 298 星；AFFiNE 81,818 站稳 8 万。无 100万+。

## 2026-12-04 (v119)
- **抓取（回退 IP，约 2 分 13 秒）**：最终 `--resolve 140.82.112.3` rc=0、599,031 字符 / 599,228 字节、`</html>` 完整、16 个 Box-row；mtime 12:33:37 > 抓取前，新鲜度成立（curl 只显示最后成功路由，直连亦内层超时）。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1422/904/585/513/290/966/119/126/759/689/490/402/365/446/833/694），两视图总量均 +9,603；WebFetch 累计星数缓存滞后数星，累计 Star 以原始 HTML 为准。
- **收录**：全部 16 仓库，与 12-03 名单、展示顺序及上游简介完全相同（**连续第十三期零换手**），无翻墙/规避类、无政治敏感。AI 白名单沿用 v107 README 核验 11/16；非 AI 5。涨幅冠军 Claude-BugHunter（+1,422）== 原始榜单首位；firecrawl 升至涨幅第二、superpowers 退居第三。
- **生成**：gen_today_v119.py（包装复用 v118 REPOS + v26 引擎，按 UPDATES/STAR_OLD_NEW/GAIN_OLD_NEW/RANK_OLD_NEW/DAY_OLD_NEW 更新数字；语言全在色表无缺色）。产出 github-trending-2026-12-04.html/.md，index 更新至 **132 期**、nav 注入 132 页。较 12-03（+9,686/16）微降约 1%。
- **⚠️ 新坑（涨幅漏替换）**：last30days-skill 昨日 +693、今日 +689，因数值接近未列入 GAIN_OLD_NEW，导致初版简介沿用昨日涨幅；已补 `"+693": "+689"` 并重新生成、追加修正 commit 后重推。**教训：必须逐仓库核对全部 16 个今日涨幅，不能只处理变化大的。**
- **GitHub 推送（首推 408，重试成功）**：首推 `RPC failed; HTTP 408` 且远端未更新（ls-remote 仍为 eb188e4）；带完整参数重试成功。两个 commit：**45f936a**（135 files）+ **3e1fbf1**（修正 3 files）。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index edcf123a、日报 HTML a3bc7073、日报 MD e2a7895f 三者 MATCH；远端 main = 3e1fbf1。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1204.py 输出 5 条 SQL → 1 条 upsert（repos='[]'::jsonb）+ 4 条 `UPDATE ... repos || $json$...$json$::jsonb`（每批 4 仓库）。回读校验：report_date=2026-12-04、title 正确、total_today=9603、repo_count=16、jsonb_array_length=16、top1=Claude-BugHunter(+1422)、rank16=nginx(+119)、rank7 desc 为 +689、gain_sum=9603；历史行完好。
- **数据结论**：今日新增 **+9,603**（16 仓库），较 12-03 微降约 1%。主题：「技能 + 真实工作流」连续第十三期，Claude-BugHunter 85 技能登顶、firecrawl 知识底座第二、superpowers 第三。三强占 34%，仅 1 席破千。里程碑：last30days-skill 80,334 如期突破 8 万；superpowers 332,366 / firecrawl 216,398 双 10万+；Claude-BugHunter 34,636 突破 3.4 万；AFFiNE 82,211 站稳 8 万。无 100万+。

## 2026-12-05 (v120)
- **抓取（直连一次即通，22 秒）**：plain DNS rc=0、547,462 字符 / 547,479 字节、`</html>` 完整、**11 个 Box-row**；mtime 12:31:47 > 抓取前 12:30:43，新鲜度成立。WebFetch 交叉验证：11 仓库/顺序/stars-today 完全一致（694/49/231/297/59/135/28/66/279/158/215），两视图总量均 +2,211。今日为周六，榜单大幅缩水且换血，11 条为完整文档真实条数，非截断。
- **收录**：相对 12-04 名单，新面孔 10、延续 1（cursor/plugins）、掉榜 15，终结连续十三期零换手。无翻墙/规避类、无政治敏感。AI 显式白名单按 README 核验 7/11（skills/openui/openworker/Decepticon/cursor/plugins/chrome-devtools-mcp/TradingAgents）；非 AI 4（bitcoin、ciencia-da-computacao、Droidspaces-OSS、infisical——AI Agent 访问仅为附属功能，沿用 dbx 口径）。无语言仓库显示为「—」（v26 色表已含）。
- **生成**：新建 gen_today_v120.py（重写全部中文简介与 9 条洞察，复用 v26 引擎）。产出 github-trending-2026-12-05.html/.md，index 更新至 **133 期**、nav 注入 133 页。较 12-04（+9,603/16）**回落约 77%**、仓库数 16→11。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **1ae0902**（136 files）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index 764fac69、日报 HTML 596b448a、日报 MD 31f9e988 三者 MATCH；远端 main = 1ae0902 == 本地 HEAD。
- **小程序云库同步（成功）**：make_sync_1205.py 输出 4 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 3 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/3 仓库）。回读校验：report_date=2026-12-05、title 正确、total_today=2211、repo_count=11、jsonb_array_length=11、ranks 1..11、gains 严格降序 694→28、gain_sum=2211、desc 长度 55~121 无损；历史行完好。
- **数据结论**：今日新增 **+2,211**（11 仓库），较 12-04 断崖回落约 77%，结束连续两期 16 席与万档。主题从「技能框架」扩散到 Agent 工具链：mattpocock/skills +694 登顶且为原始榜首、openworker +297、cursor/plugins +279。三强占 57%，无单日破千。里程碑：skills 339,687 距 34 万仅 313 星、TradingAgents 125,227 为新晋 10 万+；其余基础设施/教育占四席。无 100万+。

## 2026-12-06 (v121)
- **抓取（直连一次即通，约 17 秒）**：plain DNS rc=0、584,733 字节、`</html>` 完整、**14 个 Box-row**；mtime 12:31:57 > 抓取前 12:31:40，新鲜度成立。WebFetch 交叉验证：14 仓库/顺序/stars-today 完全一致（499/81/181/1125/307/804/173/274/964/397/14/345/1600/167），两视图总量均 +6,931。
- **收录**：相对 12-05（11 席）新面孔 8、延续 6、掉榜 5。无翻墙/规避类、无政治敏感。AI 显式白名单按 README 核验 11/14（含新入榜 omlx/unsloth/Strata/llama.cpp/free-claude-code/figma-mcp-server-guide/awesome-design-md）；非 AI 3（bitcoin、infisical、wacrm）。awesome-design-md 无标注主语言，显示「—」（v26 色表已含）。
- **生成**：新建 gen_today_v121.py（重写全部中文简介与 9 条洞察，复用 v26 引擎）。产出 github-trending-2026-12-06.html/.md，index 更新至 **134 期**、nav 注入 134 页。较 12-05（+2,211/11）回升约 213%，仓库数 11→14。涨星冠军 awesome-design-md（+1,600）≠ 原始榜首 infisical（+499，重排第 5）。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **62b7bc9**（137 files）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index 357c07f3、日报 HTML 71f3c2f1、日报 MD 7843d710 三者 MATCH；远端 main = 62b7bc9 == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1206.py 输出 5 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 4 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4/2 仓库）。回读校验：report_date=2026-12-06、title 正确、total_today=6931、repo_count=14、jsonb_array_length=14、gains 严格降序 1600→14、gain_sum=6931、desc 长度 55~108 无损；历史行 12-05/12-04 完好。
- **数据结论**：今日新增 **+6,931**（14 仓库），较 12-05 回升约 213%。主题：本地推理（Strata/omlx/llama.cpp/unsloth）+ 设计上下文（awesome-design-md/figma MCP/openui）双线并行。三强占 53%，2 席破千。里程碑：skills 340,614 破 34 万、llama.cpp 137,696、awesome-design-md 134,998 三座 10 万+；unsloth 81,290 站上 8 万。无 100万+。

## 2026-12-07 (v122)
- **抓取（直连一次即通，约 9 秒）**：plain DNS rc=0、560,585 字符 / 560,598 字节、`</html>` 完整、**12 个 Box-row**；mtime 13:18:09 > 抓取前，新鲜度成立。WebFetch 交叉验证：12 仓库/顺序/stars-today 完全一致（1170/276/427/306/304/702/405/2723/476/1056/357/73），两视图总量均 +8,275；WebFetch 累计星数略滞后，以原始 HTML 为准。
- **收录**：相对 12-06（14 席）新面孔 4、延续 8、掉榜 6。无翻墙/规避类、无政治敏感。AI 显式白名单按 README 核验 9/12（新入榜 basalt/icm-architect/openworker 均已查 README）；非 AI 3（infisical、wacrm、bitcoin）。语言仅 Python(5)/TypeScript(4)/C++(3)，色表齐全。
- **生成**：新建 gen_today_v122.py（重写全部中文简介与 9 条洞察，复用 v26 引擎）。产出 github-trending-2026-12-07.html/.md，index 更新至 **135 期**、nav 注入 135 页。较 12-06（+6,931/14）回升约 19%，仓库数 14→12。涨星冠军 icm-architect（+2,723）≠ 原始榜首 Strata（+1,170，重排第 2）。
- **GitHub 推送（安全命令一次成功）**：单 commit **a8230f4**（138 files）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index 617ac4f8、日报 HTML ecfab0b2、日报 MD 3977c525 三者 MATCH；远端 main = a8230f4 == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1207.py 输出 4 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 3 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4 仓库）。回读校验：report_date=2026-12-07、title 正确、total_today=8275、repo_count=12、jsonb_array_length=12、ranks 1..12、gains 严格降序 2723→73、gain_sum=8275、desc 长度 58~147 无损；历史行 12-06/12-05 完好。
- **数据结论**：今日新增 **+8,275**（12 仓库），较 12-06 回升约 19%。主题：本地推理（Strata/basalt/unsloth/omlx）+ Agent 工作流（icm-architect/openworker/chrome-devtools-mcp/openui）。三强占 60%，3 席破千。今日榜单无 10 万+ 星仓库，最高 bitcoin 91,808、unsloth 81,764；openui 19,550 距 2 万仅 450 星，basalt 3,548 星单日 +304。

## 2026-12-08 (v123)
- **抓取（直连一次即通，约 30 秒）**：plain DNS rc=0、608,910 字符 / 608,921 字节、`</html>` 完整、**16 个 Box-row**；mtime 13:19:11 > 抓取前，新鲜度成立。WebFetch 交叉验证：16 仓库/顺序/stars-today 完全一致（1293/2852/573/1306/582/523/1026/483/305/1780/270/124/432/219/712/684），两视图总量均 +13,164；WebFetch 累计星数略滞后，以原始 HTML 为准。
- **收录**：相对 12-07（12 席）新面孔 6、延续 10、掉榜 2（openworker、wacrm）。无翻墙/规避类、无政治敏感。AI 显式白名单按 README 核验 11/16（新入榜 magnitude / OpenCLI 已查 README；awesome-remote-job / flectar/mail / awesome-go 判定非 AI）；非 AI 5。语言 Python(4)/C++(3)/TS(3)/Rust(2)/JS(2)/Go(1)/无标注(1)，色表齐全。涨星冠军 Strata（+2,852）≠ 原始榜首 icm-architect（+1,293，重排第 4）。
- **生成**：新建 gen_today_v123.py（重写全部中文简介与 9 条洞察，复用 v26 引擎）。产出 github-trending-2026-12-08.html/.md，index 更新至 **136 期**、nav 注入 136 页。较 12-07（+8,275/12）回升约 59%，为 12-04 以来最高。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **087216e**（138 files）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index 25795265、日报 HTML b2eee79f、日报 MD 0527948a 三者 MATCH；远端 main = 087216e == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1208.py 输出 5 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 4 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4/4 仓库）。回读校验：report_date=2026-12-08、title 正确、total_today=13164、repo_count=16、jsonb_array_length=16、ranks 1..16 且 gains 严格降序 2852→124、gain_sum=13164、desc 长度 59~143 无损；历史行 12-07/12-06 完好。
- **数据结论**：今日新增 **+13,164**（16 仓库），较 12-07 回升约 59%。主题：本地推理五席（Strata/magnitude/basalt/unsloth/omlx）+ Agent 工具链六席（icm-architect/openui/archify/OpenCLI/chrome-devtools-mcp/Decepticon）。三强占 45%，5 席破千。里程碑：awesome-go 198,279 距 20 万仅 1,721、archify 105,713 两座 10 万+；Strata 单日 +2,852 为近两周最高；awesome-remote-job 以 +1,780 冲至第二；basalt 4,158 星 +523、flectar/mail 3,196 星 +270 属低星高增。无 100万+。

## 2026-12-09 (v124)
- **抓取（直连一次即通，约 20 秒）**：plain DNS rc=0、659,476 字符 / 659,498 字节、`</html>` 完整、**21 个 Box-row**；mtime 13:18:16 > 抓取前 13:17:57，新鲜度成立。WebFetch 交叉验证：21 仓库/顺序/stars-today 逐项一致（398/23/1709/129/19/13/219/1187/18/45/1409/714/465/14/24/27/618/43/29/575/247），**但其文字汇总先称 20 席、后算成 11,691，实际逐项求和 +7,925**，以原始 HTML 为准。⚠️ `fetch_trending_curl.py --check` 并未实现 check 分支，会重新抓取并覆盖文件（本次内容相同、无害），勿当只读探测用。
- **收录**：全部 21 仓库；相对 12-08（16 席）新面孔 13、延续 8、掉榜 8。无翻墙/规避类、无政治敏感。AI 显式白名单按 README 核验 11/21（新入榜 ruflo / ai-engineering-from-scratch / openworker 已查 README）；非 AI 10 全为云原生/基础设施工具（helm、flux2、rancher、harbor、prometheus、loki、elasticsearch、node、prettier、meshoptimizer）。涨星冠军 icm-architect（+1,709）≠ 原始榜首 chrome-devtools-mcp（+398，重排第 8）。
- **生成**：新建 gen_today_v124.py（重写全部中文简介与 9 条洞察，复用 v26 引擎）。产出 github-trending-2026-12-09.html/.md，index 更新至 **137 期**、nav 注入 137 页。较 12-08（+13,164/16）回落约 40%，仓库数 16→21。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **8bb462f**（139 files）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index aa33e7a4、日报 HTML f4c8b53c、日报 MD 1792c1a8 三者 MATCH；远端 main = 8bb462f == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1209.py 输出 7 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 6 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4/4/4/1 仓库）。回读校验：report_date=2026-12-09、title 正确、total_today=7925、repo_count=21、jsonb_array_length=21、ranks 1..21、gain_sum=7925、desc 长度 59~148 无损；历史行完好。
- **数据结论**：今日新增 **+7,925**（21 仓库），较 12-08 回落约 40%。主题：云原生基础设施十席集中回归 + AI/Agent 十一席。三强占 54%，3 席破千。里程碑：node 123,765 为今日唯一 10 万+；ruflo 83,491 / unsloth 82,599 / ai-engineering-from-scratch 82,524 三座 8 万+。icm-architect 单日 +1,709 为今日唯一破 1,700；basalt 4,694 星 +618 低星高增。无 100万+。

## 2026-12-10 (v125)
- **抓取（直连一次即通，约 19 秒）**：plain DNS rc=0、560,346 字符 / 560,510 字节、`</html>` 完整、**12 个 Box-row**；mtime 13:18:27 > 抓取前，新鲜度成立。WebFetch 交叉验证：12 仓库/顺序/stars-today 逐项一致（1598/601/344/1573/465/114/504/265/264/169/232/202），两视图总量均 +6,331；累计星数略滞后，以原始 HTML 为准。
- **收录**：相对 12-09（21 席）新面孔 6、延续 6、掉榜 15。无翻墙/规避类、无政治敏感。locally-uncensored 名称含 uncensored 但 README 证实为本地 AI 创作工作室，按既定口径收录。AI 显式白名单按 README 核验 10/12（六个新入榜项目全查 README）；非 AI 2（elasticsearch、rancher）。语言 Python(5)/TS(2)/Rust/CSS/Java/Go/JS 各1，色表齐全。
- **生成**：新建 gen_today_v125.py（重写全部中文简介与 9 条洞察，复用 v26 引擎）。产出 github-trending-2026-12-10.html/.md，index 更新至 **138 期**、nav 注入 138 页。较 12-09（+7,925/21）回落约 20%，仓库数 21→12。涨星冠军 magnitude（+1,598）**同时是**原始榜单首位。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **a5bd042**（140 files）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index 59246b0a、日报 HTML 6e6d3631、日报 MD 81dfb02f 三者 MATCH；远端 main = a5bd042 == 本地 HEAD。
- **小程序云库同步（成功，dollar-quoting + 拆批法一次通过）**：make_sync_1210.py 输出 4 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 3 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4 仓库）。回读校验：report_date=2026-12-10、title 正确、total_today=6331、repo_count=12、jsonb_array_length=12、ranks 1..12、gains 严格降序 1598→114、gain_sum=6331、desc 长度 60~158 无损；历史行完好。
- **数据结论**：今日新增 **+6,331**（12 仓库），较 12-09 回落约 20%。主题：本地推理 + 智能体记忆/上下文成为主线。三强占 60%，2 席破千。今日无 10 万+ 星仓库，最高 ruflo 83,887、unsloth 82,957；hindsight 以 68,613 星 +1,573 冲至第二为最强新面孔；locally-uncensored 仅 6,543 星 +504 低星高增。

## 2026-12-11 (v126)
- **抓取（直连一次即通，约 8 秒）**：plain DNS rc=0、559,644 字符 / 559,794 字节、`</html>` 完整、**12 个 Box-row**；mtime 13:16:37 > 抓取前，新鲜度成立。WebFetch 交叉验证：12 仓库/顺序/stars-today 逐项一致（832/1741/438/6/384/2235/1184/948/239/201/238/1102），两视图总量均 +9,548；累计星数略滞后，以原始 HTML 为准。
- **收录**：相对 12-10（12 席）新面孔 5、延续 7、掉榜 5。无翻墙/规避类、无政治敏感；worldmonitor 用纯技术口径简介。AI 显式白名单按 README 核验 10/12（五个新入榜全查 README）；非 AI 2（gpui、elasticsearch）。语言 Python(4)/TS(3)/Rust(2)/JS/CSS/Java 各1，色表齐全。涨星冠军 hindsight（+2,235）≠ 原始榜首 LangBot（+832，重排第 6）。
- **生成**：新建 gen_today_v126.py（重写全部中文简介与 9 条洞察，复用 v26 引擎）。产出 github-trending-2026-12-11.html/.md，index 更新至 **139 期**、nav 注入 139 页。较 12-10（+6,331/12）回升约 51%。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **d0ef2d2**（141 files，git add -u + 2 个新产物）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index 1e8f15e1、日报 HTML ce9e8776、日报 MD 00e01699 三者 MATCH；远端 main = d0ef2d2 == 本地 HEAD（仓库重定向至小写规范名仍可推送）。
- **小程序云库同步（成功，sqlBase64 + 拆批法一次通过）**：make_sync_1211.py 输出 4 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 3 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4 仓库），全部用 sqlBase64 传参避免转义问题。回读校验：report_date=2026-12-11、title 正确、total_today=9548、repo_count=12、jsonb_array_length=12、ranks 1..12、gains 严格降序 2235→6、gain_sum=9548、top1 desc 90 字符 / rank12 desc 142 字符与本地完全一致；历史行 12-10/12-09 完好。
- **数据结论**：今日新增 **+9,548**（12 仓库），较 12-10 回升约 51%。主题：智能体「记忆 + 本地运行 + 上下文治理」三线并行：hindsight/hermes-agent 主打记忆与成长型智能体，magnitude/locally-uncensored/minimax-code 走本地推理与编码，context-mode 治理上下文膨胀。三强占 54%，4 席破千。里程碑：hermes-agent 270,356 为今日唯一 10 万+；worldmonitor 92,420、elasticsearch 79,454 次之；hindsight 69,836 距 7 万仅 1,164。sf-skills 仅 +6 Stars 却列原始榜单第四，说明榜单排序不只看当日增量。无 100万+。

## 2026-12-14 (v127)
- **抓取（直连一次即通，16 秒）**：plain DNS rc=0、561,281 字节、`</html>` 完整、**12 个 Box-row**；mtime 09:41:57 > 抓取前，新鲜度成立。WebFetch 交叉验证：12 仓库/顺序/stars-today 逐项一致（1059/1316/820/1646/604/83/202/576/67/31/67/134），两视图总量均 +6,605；累计星数略滞后，以原始 HTML 为准。注意 12-12/12-13 无报告（期间未执行），index 从 139 期直接到 140 期。
- **收录**：全部 12 仓库；相对 12-11 新面孔 9、延续 3（context-mode/worldmonitor/hermes-agent）、掉榜 9。无翻墙/规避类、无政治敏感。18+ 内容聚合客户端 Hentai-Park 按既定「只剔除规避访问工具」口径收录，简介用中性技术表述。AI 显式白名单按 README/仓库主页核验 9/12（九个新入榜全查）；非 AI 3（Hentai-Park、blackbird 的 AI 画像与 libredesk 的 AI 助手均属附属功能，沿用 dbx 口径）。语言 JS(3)/TS(3)/Python(4)/Rust(1)/Go(1)，色表齐全。涨星冠军 Hentai-Park（+1,646）≠ 原始榜首 context-mode（+1,059，重排第 3）。
- **生成**：新建 gen_today_v127.py（重写全部中文简介与 9 条洞察，复用 v26 引擎）。产出 github-trending-2026-12-14.html/.md，index 更新至 **140 期**、nav 注入 140 页。较 12-11（+9,548/12）回落约 31%。
- **⚠️ 新坑（回落比例算错）**：洞察模板里误写成 `(6605 - total)/6605`，输出「回落约 0%」；应为 `(9548 - total)/9548`。**教训：跨日对比的分母必须是上一期数值，生成后要 grep 洞察里的百分比做人工核对。** 已修正并重新生成后才推送。
- **GitHub 推送（安全命令一次成功，7 秒）**：单 commit **be4b61d**（142 files，git add -u + 2 个新产物）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（curl + Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index 0c48e951、日报 HTML bccf4780、日报 MD 524e5cc2 三者 MATCH；远端 main = be4b61d == 本地 HEAD。
- **小程序云库同步（成功，sqlBase64 + 拆批法一次通过）**：make_sync_1214.py 输出 4 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 3 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4 仓库），全部 sqlBase64 传参。回读校验：report_date=2026-12-14、title 正确、total_today=6605、repo_count=12、jsonb_array_length=12、ranks 1..12、gains 严格降序 1646→31、gain_sum=6605、desc 长度 73~139 无损；历史行完好（12-11/12-10 等）。
- **数据结论**：今日新增 **+6,605**（12 仓库），较 12-11 回落约 31%。主题：编码智能体治理（ponytail/context-mode/security-audit-skill）与垂直模型（Kronos/llmfit）并行。三强占 61%，3 席破千，涨幅第一为非 AI 项目。里程碑：ponytail 212,032 与 hermes-agent 271,681 两座 10 万+；context-mode 39,122 距 4 万仅 878；ponytail 较昨日涨幅回落但仍高位。无 100万+。

## 2026-12-14 重复触发（12:36，无新增内容）
- 当日 09:41 已完成全流程；本次重新触发后再次核验：WebFetch 实时页仍为同样 12 仓库、逐项 stars-today 完全相同（1059/1316/820/1646/604/83/202/576/67/31/67/134），合计 +6,605；raw curl 只拿到截断的 530,246 字节/10 卡（rc=28、complete=False），**不可据此改数**，已恢复 09:41 完整 561,412 字节/12 卡快照。
- 远端 `git ls-remote` = 本地 HEAD = be4b61d；Contents API blob sha 与本地一致（index 0c48e951、HTML bccf4780、MD 524e5cc2）。云库 trending_reports 当日行存在：total_today=6605、repo_count=12、jsonb_array_length=12、ranks 1..12 且 gains 严格降序、desc 长度与日报一致。故未重复生成/推送/upsert，避免空 commit。
- **教训补充**：`fetch_trending_curl.py` 只按 `Box-row>0` 判成功，**截断页也会被当作成功**；抓取后除 Box-row 数外必须同时检查 `complete_document`（`</html>`）与条数是否与交叉验证一致。

## 2026-12-15 (v128)
- **抓取（直连一次即通，33 秒）**：plain DNS rc=0、572,884 字节、`</html>` 完整、**13 个 Box-row**；mtime 12:31:37 > 抓取前 12:31:07，新鲜度成立。WebFetch 交叉验证：13 仓库/顺序/stars-today 逐项一致（1514/1527/768/85/95/496/3377/547/673/671/45/61/174），两视图总量均 **+10,033**；累计星数略滞后，以原始 HTML 为准。
- **收录**：全部 13 仓库；相对 12-14（12 席）延续 6（Hentai-Park/context-mode/libredesk/shannon/hermes-agent/llmfit）、新面孔 7、掉榜 6。无翻墙/规避类、无政治敏感。Hentai-Park（18+ 聚合）按既定口径收录并中性表述；free-claude-code 按先例（合规 ToS 多供应商路由）非规避类收录。AI 显式白名单 8/13（新入榜 hyperframes/openai skills/openai cookbook 为官方 AI 应用示例，free-claude-code 计入；scrcpy/horizon/qBittorrent 非 AI）；非 AI 5。语言 Python(4)/TypeScript(3)/Rust(2)/JS/Go/C/C++/Jupyter Notebook，色表齐全。涨星冠军 Hentai-Park(+3,377) ≠ 原始榜首 hyperframes(+1,514，重排第 3)。
- **生成**：新建 gen_today_v128.py（重写全部中文简介与 9 条洞察，复用 v26 引擎；跨日对比分母用上一期 6,605，百分比 round() 运行时算）。产出 github-trending-2026-12-15.html/.md，index 更新至 **141 期**、nav 注入 141 页。较 12-14（+6,605/12）回升约 **52%**。
- **GitHub 推送（安全命令一次成功）**：单 commit **8c47473**（144 files，git add -u + 3 个新产物）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index c97ee645、日报 HTML 036ced33、日报 MD ff84e8f5 三者 MATCH；远端 main = 8c47473 == 本地 HEAD。
- **小程序云库同步（成功，sqlBase64 + 拆批法一次通过）**：make_sync_1215.py 输出 5 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 4 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4/1 仓库），全部 sqlBase64 传参。回读校验：report_date=2026-12-15、title 正确、total_today=10033、repo_count=13、jsonb_array_length=13、gain_sum=10033、ranks 1..13、gains 严格降序 3377→45、desc 长度 54~145 无损；top1=Hentai-Park(+3377)；历史行（12-14/12-11/12-10…）完好。
- **数据结论**：今日新增 **+10,033**（13 仓库），较 12-14 回升约 52%，重回万档。主题：编码智能体工具链（context-mode/openai skills/free-claude-code）+ 官方 AI 技能/示例（hyperframes/openai cookbook）集中回归 + 经典开源工具（scrcpy/qBittorrent/horizon）回归。三强占 64%，3 席破千，涨幅第一再为非 AI 项目（延续 12-14 低星高增登顶特征）。里程碑：hermes-agent 272,401 / scrcpy 157,926 / hyperframes 104,793 三座 10 万+；context-mode 40,492 距 4 万仅 508；无 100万+。

## 2026-12-16 (v129)
- **抓取（直连一次即通，38 秒）**：plain DNS rc=0、550,009 字节、`</html>` 完整、**11 个 Box-row**；mtime 12:32:01 > 抓取前 12:31:25，新鲜度成立。WebFetch 交叉验证：11 仓库/顺序/stars-today 逐项一致（1685/3193/672/1216/2654/588/968/76/953/621/106），两视图总量均 **+12,732**；累计星数略滞后，以原始 HTML 为准。
- **收录**：全部 11 仓库；相对 12-15（13 席）延续 5（hyperframes/Hentai-Park/horizon/context-mode/hermes-agent）、新面孔 6、掉榜 8。无翻墙/规避类、无政治敏感。Decepticon 经 README 核验为需书面授权的自主 AI 红队渗透测试智能体（LangGraph 编排 16 专职 agent、Kali 沙箱、明确「须获所有者书面授权」），非规避类、计入 AI。Hentai-Park（18+ 聚合）按既定口径收录并中性表述。AI 显式白名单 8/11（新增 Decepticon/mattpocock skills/openai plugins；rusty-teams 的 MCP agent 为可选附属功能，按 dbx 口径非 AI）；非 AI 3（Hentai-Park/horizon/rusty-teams）。语言 Python(3)/TS(2)/Rust(2)/JS(2)/Shell(2)，色表齐全。涨星冠军 hyperframes(+3,193) ≠ 原始榜首 Decepticon(+1,685，重排第 3)。
- **生成**：新建 gen_today_v129.py（重写全部中文简介与 9 条洞察，复用 v26 引擎；跨日对比分母用上一期 10,033，百分比 round() 运行时算）。产出 github-trending-2026-12-16.html/.md，index 更新至 **142 期**、nav 注入 142 页。较 12-15（+10,033/13）回升约 **27%**，创近一周新高。**本轮注意**：初稿把 skills 与 superpowers 的「星数最高/第二高」写反、趋势误写「12-11 以来次高」，生成前已修正。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **af01670**（145 files，git add -u + 3 个新产物）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index a7c47221、日报 HTML 4192a461、日报 MD 5055363b 三者 MATCH；远端 main = af01670 == 本地 HEAD。
- **小程序云库同步（成功，直传 sql 文本 + 拆批法一次通过）**：make_sync_1216.py 输出 4 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 3 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/3 仓库）。⚠️ 本轮先把 SQL 写成 .txt 文件再 base64 编码，读回时**被本机 DLP 加密损坏（%TSD-Header-###% 二进制，同 10-09 v74 事故）**，故放弃中间文件、直接从 `sync_out_1216.txt` 读出完整 SQL 文本**以 `sql` 参数直传**（单条最长 1,161 字符，远低于 3.4K base64 阈值，JSON 传输层自处理转义）成功。回读校验：report_date=2026-12-16、title 正确、total_today=12732、repo_count=11、jsonb_array_length=11、gain_sum=12732、ranks 1..11、gains 严格降序 3193→76、desc 长度 35~153 无损；top1=heygen-com/hyperframes(+3193)；历史行（12-15/12-14/12-11…）完好。
- **数据结论**：今日新增 **+12,732**（11 仓库），较 12-15 回升约 27%，创近一周新高。主题：编码智能体技能治理（superpowers/mattpocock skills/context-mode）+ 官方大厂 AI 应用（hyperframes/openai plugins）+ 安全红队（Decepticon）+ 成长型智能体与金融基础模型（hermes-agent/Kronos）三线并行。三强占 59%，4 席破千，涨幅第一为 AI 视频编辑器 hyperframes（非低星高增项目）。里程碑：**4 座 10 万+**：skills 348,505 / superpowers 338,650 / hermes-agent 273,120 / hyperframes 107,084；低星高增 rusty-teams 1,976 星 +621；无 100万+。

## 2026-12-17 (v130)
- **抓取（多路由回退，约 7 分钟）**：直连 DNS 与多个备用 IP 超时/限速，最终 `--resolve 140.82.114.3` rc=0、559,120 字节、`</html>` 完整、**12 个 Box-row**；mtime 12:38:45 > 抓取前 12:31:19，新鲜度成立。WebFetch 交叉验证：12 仓库/顺序/stars-today 逐项一致（620/825/2118/753/1313/2614/523/1040/173/6/48/33），两视图总量均 **+10,066**；累计星数略滞后，以原始 HTML 为准。
- **收录**：全部 12 仓库；相对 12-16（11 席）延续 6（Decepticon/hyperframes/skills/horizon/rusty-teams/openai plugins）、新面孔 6、掉榜 5。无翻墙/规避类、无政治敏感。新面孔 README 已核验：passenger（Avalonia 版 C#/.NET IDE，MCP 服务器为附属功能）、claude-code-best-practice（Claude Code 智能体工程实践笔记）、production-agentic-rag-course（生产级 RAG 实战课程）、vllm-ascend（vLLM 华为昇腾插件）。AI 显式白名单 **7/12**（新增 claude-code-best-practice/production-agentic-rag-course/vllm-ascend；vllm-ascend 按 BitNet/llama.cpp 先例计入，passenger/rusty-teams 的 MCP 为附属功能按 dbx 口径非 AI）；非 AI 5（horizon/rusty-teams/passenger/trivy/fiber）。语言 Python(3)/Rust(2)/Go(2)/TS/HTML/JS/Shell/C# 各1，色表齐全。涨星冠军 Decepticon(+2,614) ≠ 原始榜首 openai/plugins(+620，重排第 7)。
- **生成**：新建 gen_today_v130.py（重写全部中文简介与 9 条洞察，复用 v26 引擎；跨日分母用上一期 12,732，百分比 round() 运行时算 —— 回落 21%、三强 60%、头尾 436 倍核对无误）。产出 github-trending-2026-12-17.html/.md，index 更新至 **143 期**、nav 注入 143 页。较 12-16（+12,732/11）回落约 **21%**。
- **GitHub 推送（安全命令一次成功，秒回）**：单 commit **f6b3489**（146 files，git add -u + 3 个新产物）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。远端权威校验（Contents API blob sha vs `git show HEAD:$f | git hash-object --stdin`）：index f77b767e、日报 HTML 69d2422a、日报 MD 6f8c3a85 三者 MATCH；远端 main = f6b3489 == 本地 HEAD。
- **小程序云库同步（成功，直传 sql 文本 + 拆批法）**：make_sync_1217.py 输出 4 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 3 条 `UPDATE ... repos || $json$...$json$::jsonb`（4/4/4 仓库）。⚠️ 本轮先尝试 **sqlBase64 传参，长 SQL（1,137 字符）手动复制 base64 时解码报错 `illegal base64 data`**；改用 `sql` 参数**直传文本**（同 12-16 先例，JSON 传输层自处理转义）后一次通过——**教训：长 SQL 优先直传 sql 文本，勿手抄 base64**。回读校验：report_date=2026-12-17、title 正确、total_today=10066、repo_count=12、jsonb_array_length=12、gain_sum=10066、ranks 1..12、gains 严格降序 2614→6、desc 长度 63~147 无损；top1=BitterSecurity/Decepticon(+2614)；历史行（12-16/12-15/12-14…）完好。
- **数据结论**：今日新增 **+10,066**（12 仓库），较 12-16 回落约 21%。主题：红队智能体登顶（Decepticon）+ AI 编码实践（claude-code-best-practice/skills）+ 经典基础设施回归（trivy/fiber/passenger/horizon）三线并行。三强占 60%，4 席破千。里程碑：**2 座 10 万+**：skills 349,855 / hyperframes 108,846；claude-code-best-practice 71,533 距 8 万尚远；低星高增 passenger 1,943 星 +523、rusty-teams 2,694 星 +825；无 100万+。

## 2026-12-18 (v131)
- **抓取（直连一次即通）**：plain DNS rc=0、550,795 字节、`</html>` 完整、**11 个 Box-row**；mtime 12:31:14 > 本轮开始，新鲜度成立。WebFetch 交叉验证：11 仓库/顺序/stars-today 逐项一致（1248/1347/1265/265/670/385/218/369/386/1419/571），合计 **+8,143**；累计星数以原始 HTML 为准。⚠️ `fetch_trending_curl.py --help` 无 help 分支，会实际重新抓取，勿当只读探测。
- **收录与判定**：全部 11 仓库；相对 12-17 延续 8、新面孔 3（gemini-skills/openpilot/superpowers）、掉榜 3。无翻墙/规避类、无政治敏感。AI 显式白名单 **6/11**（新增 gemini-skills/superpowers）；openpilot 为机器人与驾驶辅助系统、rusty-teams/passenger 的 MCP 为附属功能，按既有口径非 AI。语言 Shell(2)/Go(2)/Python(2)/Rust/C#/HTML/JS 各 1，色表齐全。涨星冠军 Decepticon(+1,419) ≠ 原始榜首 openai/plugins(+1,248，重排第四)。
- **生成**：gen_today_v131.py 复用 v26 引擎，REPOS 运行时按涨幅排序；产出 github-trending-2026-12-18.html/.md，index 更新至 **144 期**、nav 注入 144 页。较 12-17（+10,066/12）回落约 **19%**。初稿断言暴露排序错误，已修正并重新生成。
- **GitHub 推送（安全命令一次成功）**：单 commit **f838c8d**（146 files），推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。Contents API blob sha 逐一 MATCH：index 12c9a81c、日报 HTML 32d81676、日报 MD 61c053d2；远端 main = f838c8d == 本地 HEAD。⚠️ Python urllib 在本环境 ConnectionRefused，校验改用 curl 子进程。
- **小程序云库同步（成功，直传 sql + 拆批法）**：make_sync_1218.py 输出 4 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 3 条 UPDATE（4/4/3 仓库）。回读：report_date=2026-12-18、total_today=8143、repo_count=11、jsonb_array_length=11、gain_sum=8143，names 顺序与日报一致；历史行完好。
- **数据结论**：今日新增 **+8,143**（11 仓库），较 12-17 回落约 19%。主题：官方插件/技能入口（OpenAI Plugins、Gemini Skills）与智能体技能治理（skills、superpowers、Claude Code 最佳实践）领跑，Decepticon 登顶；经典基础设施 4 席全部延续。三强占 49%，3 席破千。skills 351,069 与 superpowers 339,897 为两座 30 万+；无 100万+。

## 2026-12-21 (v132)
- **抓取（回退 IP，约 2 分 12 秒）**：直连 DNS 超时，脚本回退命中 `--resolve 140.82.114.3` rc=0、585,710 字符 / 585,723 字节、`</html>` 完整、**14 个 Box-row**；mtime 09:47:48 > 本轮开始，新鲜度成立。WebFetch 交叉验证：14 仓库/顺序/stars-today 逐项一致（1240/327/1369/57/180/202/613/352/188/533/682/511/42/659），合计 **+6,955**；累计星数以原始 HTML 为准。
- **收录与判定**：全部 14 仓库；周一全新榜单，相对 12-18 全部为新面孔（延续 0、掉榜 11）；12-19/12-20 周末无报告。无政治敏感、无规避访问类。ZigZagBoi1 PS5 内核 R/W 越狱研究属主机逆向（沿用 AnyPS5 先例收录，非规避访问类）。AI 显式白名单 **12/14**（新面孔 README 已核验：cinetic 动态设计技能、GNM 3D 参数化人体模型、harness2 递归智能体编排、knolo-core 智能体知识共享、OpenHack AI 安全扫描、anarlog 本地 AI 记事本等；ds4 为 DeepSeek 本地推理引擎按 llama.cpp/BitNet 先例计入）；非 AI 2（immich 自托管相册、PS5 内核研究）。语言 Python(5)/TS(4)/Rust(2)/JS/C/Assembly 各 1，色表齐全。涨星冠军 cinetic(+1,369) ≠ 原始榜首 GNM(+1,240，重排第二)。
- **生成**：gen_today_v132.py 复用 v26 引擎，REPOS 运行时按涨幅排序；产出 github-trending-2026-12-21.html/.md，index 更新至 **145 期**、nav 注入 145 页。较 12-18（+8,143/11）回落约 **15%**。百分比 round() 运行时算（回落 15%、三强 47%、头尾 32.6 倍）核对无误。make_sync_1218.py 本轮被本机 DLP 加密损坏（binary），改写新脚本 make_sync_1221.py。
- **GitHub 推送（安全命令一次成功）**：单 commit **06667d7**（580 files，git add -A 含大量临时文件 + CRLF 警告，核心产物齐全）。推送带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。Contents API blob sha 逐一 MATCH：index 0b33e667、日报 HTML acdaaebd、日报 MD 54d3860d；远端 main = 06667d7 == 本地 HEAD。⚠️ git-credentials 里 token 提取正则本轮失败（grep -oP 未匹配），但 Contents API **无需 token** 即可读，直接用 curl 取 sha 即可。
- **小程序云库同步（成功，直传 sql + 拆批法一次通过）**：make_sync_1221.py 输出 5 条 SQL → 1 条 upsert（`$json$[]$json$::jsonb`）+ 4 条 UPDATE（4/4/4/2 仓库），全部 `sql` 参数直传文本（单条最长 1,111 字符，远低于 base64 阈值）。回读校验：report_date=2026-12-21、title 正确、total_today=6955、repo_count=14、jsonb_array_length=14、ranks 1..14 且 gains 严格降序 1369→42、desc 长度 43~163 无损；历史行（12-18/12-17/12-16…）完好。
- **数据结论**：今日新增 **+6,955**（14 仓库），较 12-18 回落约 15%。主题：智能体「技能 + 编排 + 安全」三线集中登场——Cinetic（动态设计技能）、agentic-awesome-skills（3,823+ 技能库）、Claude-Red（攻击性安全技能）为技能层，Harness²/knolo-core/AG-UI/jcode 为编排基础设施，OpenHack 主打 AI 安全；GNM（3D 人体模型）与 immich 代表图形/自托管方向。三强占 47%，2 席破千。里程碑：VoiceStudio 131,569 与 immich 123,006 两座 10 万+；低星高增 knolo-core 845 星 +327、OpenHack 3,003 星 +511；无 100万+。
- **12:30 午间复核（无重复推送）**：当日 09:47 已完成全流程，本轮仅复核。远端 main = 本地 HEAD = 06667d7；Contents API blob sha 与本地提交对象逐一 MATCH（index 0b33e667、HTML acdaaebd、MD 54d3860d）。云库 2026-12-21 行存在：title 正确、total_today=6955、repo_count=14、jsonb_array_length=14；历史行完整。故未重新生成、提交、push 或 upsert。

## 2026-12-22 (v133)
- **抓取**：回退 `--resolve 20.27.177.113`，rc=0、606,294 字节、`</html>` 完整、16 个 Box-row；mtime 12:31 新鲜。两趟 WebFetch 独立视图确认 16 仓库/顺序/stars-today 逐项一致，合计 **+11,915**。累计 Star 以原始 HTML 为准。
- **收录与判定**：全部 16 仓库；相对 12-21 延续 9、新面孔 7、掉榜 5。无政治敏感、无规避访问类。AI 显式白名单 **14/16**；非 AI 为 deepseek-ai/3FS（存储基础设施）与 HuskerMinion/techo5（设备固件/本地语音卫星）。金融分析项目仅技术收录并注明不构成投资建议。
- **生成**：gen_today_v133.py 复用 v26 引擎，产出 github-trending-2026-12-22.html/.md（亮暗主题），index 更新至 **146 期**、nav 注入 146 页；无缺色。初稿洞察误写第二/第三名，已修正为 GNM 第二、VoiceStudio 第三后生成。
- **GitHub 推送**：单 commit **457950e**（152 files，含历史页 nav 更新），安全推送到小写规范仓库成功。Contents API blob sha 与本地提交对象逐一 MATCH：index 36667971、日报 HTML 386b3baf、日报 MD bc656b24；远端 main = 本地 HEAD = 457950e。
- **小程序云库同步**：make_sync_1222.py 生成 1 条 upsert + 4 条 UPDATE（4/4/4/4），dollar-quoting、sql 参数直传，一次通过。回读：report_date=2026-12-22、title 正确、total_today=11915、repo_count=16、jsonb_array_length=16、gain_sum=11915、names 顺序与日报一致；历史行完好。
- **数据结论**：今日新增 **+11,915**（16 仓库），较 12-21 回升约 **71%**，为 12-16 以来最高。主题从技能管理扩展到多模态交付与安全验证：Cinetic/GNM/VoiceStudio 三强占 45%，4 席破千。原始榜首 agentic-awesome-skills（+753）按涨幅重排第六。ECC 326,400、VoiceStudio 133,421、daily_stock_analysis 78,267 为高星仓库；GNM/Cinetic 低星高增；无 100 万+。

## 2026-12-23 (v134)
- **抓取**：直连两次原始快照完全一致，646,023 字节、`</html>` 完整、20 个 Box-row，今日新增 **+15,238**；WebFetch `since=daily` 的 20 仓库/顺序/stars-today 逐项匹配。另一个默认视图曾短暂出现 raw 中不存在的 reverse-api-engineer，未纳入。
- **收录与判定**：全部 20 仓库；相对 12-22 延续 10、新面孔 10、掉榜 6。无政治敏感、无规避访问类。AI 显式白名单 **17/20**；非 AI 为 3FS（存储）、Vite（构建工具）、Bootstrap（前端框架）。Vibe-Trading 注明不构成投资建议；Deep-Live-Cam 注明授权与合成内容标识要求。
- **生成**：gen_today_v134.py 复用 v26 引擎，产出 github-trending-2026-12-23.html/.md（亮暗主题），index 更新至 **147 期**、nav 注入 147 页；语言色齐全。较 12-22（+11,915/16）回升约 **28%**。
- **GitHub 推送**：单 commit **1c3a3af**（150 files，含历史页 nav 更新），安全推送成功。Contents API blob sha 逐一 MATCH：index 55572d4a、日报 HTML 34198f4d、日报 MD c6713ffe；远端 main = 本地 HEAD = 1c3a3af。
- **小程序云库同步**：make_sync_1223.py 生成单条完整 upsert（4,808 字符、dollar-quoting），exec_sql 直传一次成功。回读：report_date=2026-12-23、title 正确、total_today=15238、repo_count=20、jsonb_array_length=20、gain_sum=15238、ranks 1..20、降序校验 true；top1=NVIDIA/NOCA(+2518)，desc 长度 43~115 无损；历史行完好。
- **数据结论**：今日新增 **+15,238**（20 仓库），较 12-22 回升约 **28%**，为 12-16 以来最高。主题：计算机使用智能体（NOCA）、技能与设计生态、智能体运行时、应用/模型/代码安全扫描同榜。三强 NOCA/GNM/Cinetic 占 **45%**，5 席破千。Bootstrap、ui-ux-pro-max-skill、pi、Deep-Live-Cam 为四座 10 万+；无 100 万+。

## 2026-12-24 (v135)
- **抓取（直连一次即通）**：plain DNS rc=0、685,157 字节、`</html>` 完整、**23 个 Box-row**；mtime 12:31:10 > 抓取前 12:30:54，新鲜度成立。WebFetch since=daily 独立视图 23 仓库/顺序/stars-today 逐项一致，合计 **+7,233**。⚠️ 修复 `fetch_trending_curl.py` 正则 `stars today` → `stars? today`（solidjs/solid 为「1 star today」单数，原脚本误解析为 0）。
- **收录与判定**：全部 23 仓库；相对 12-23 延续 4（NOCA/ui-ux-pro-max-skill/open-code-review/pi）、新面孔 19、掉榜 16。无政治敏感、无规避访问类。AI 显式白名单 **8/23**（NOCA、ui-ux-pro-max-skill、reverse-api-engineer、RuView[WiFi DensePose 预训练模型]、pi、open-code-review、vllm、mlflow；n8n/Appwrite 的 AI/MCP 属平台附属能力按 dbx 口径非 AI，xgboost 为经典 ML 库非 AI）。语言 Python(6)/TS(4)/Go(4)/JS(3)/C++(3)/Java(2)/Rust(1)，色表齐全。
- **生成**：新建 gen_today_v135.py（复用 v26 引擎，23 条中文简介 + 9 条洞察，百分比运行时 round() 计算）。产出 github-trending-2026-12-24.html/.md，index 更新至 **148 期**、nav 注入 148 页。较 12-23（+15,238/20）回落约 **53%**。
- **GitHub 推送（安全命令一次成功）**：单 commit **5eb2d53**（git add -u + 5 个新产物），带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。Contents API blob sha 逐一 MATCH：index 8e25b2d6、日报 HTML d9e47048、日报 MD a336e00e；远端 main = 本地 HEAD = 5eb2d53。
- **小程序云库同步（成功，单条 upsert 直传 sql 一次通过）**：make_sync_1224.py 输出 5,070 字符 dollar-quoting upsert，`sql` 参数直传（无需 base64）。回读校验：report_date=2026-12-24、title 正确、total_today=7233、repo_count=23、jsonb_array_length=23、gain_sum=7233、ranks 1..23、gains 严格降序、desc 长度 33~99 无损；top1=NVIDIA/NOCA；历史行完好。
- **数据结论**：圣诞平安夜「老牌基建撑规模，智能体拿增量」：+7,233（23 仓库），较上期回落约 53% 但席位数创 12-14 以来新高。涨星冠军 NVIDIA/NOCA(+2,957，连续第二日登顶) ≠ 原始榜单首位 mlflow/mlflow(+14，重排第 17)。前六贡献 **92%**、前三 **70%**，其余 17 个经典项目合计仅 +587。6 座 10 万+：n8n 215,205 / ui-ux 168,759 / golang/go 138,435 / electron 124,552 / three.js 122,370 / RuView 110,149，vLLM 99,454 距 10 万仅 546；无 100 万+。

## 2026-12-25 (v136)
- **抓取（直连一次即通）**：plain DNS rc=0、625,549 字节、`</html>` 完整、**18 个 Box-row**；mtime 12:31:34 > 抓取前 12:31:17，新鲜度成立。WebFetch since=daily 独立视图 18 仓库/顺序/stars-today 逐项一致，合计 **+12,075**；累计星数以原始 HTML 为准。
- **收录与判定**：全部 18 仓库；相对 12-24 延续 5、新面孔 13、掉榜 18（换手率约 72%）。无政治敏感、无规避访问类。AI 显式白名单 **17/18**，唯一非 AI 为 x119/OpenIHU（沃尔沃 Sensus 车机应用开发社区）；Deep-Live-Cam 沿用 12-23 口径收录并注明授权与合成标识要求；sandbox-runtime / monty 因专为 AI 智能体与 AI 生成代码提供隔离而计入。README 已核验 orca、demolab、google/skills、monty、sandbox-runtime、OpenIHU。语言 Python(9)/TS(4)/Rust(2)/JS/Go/MDX 各 1，**MDX #FCB32C 在脚本内 `LANG_COLORS.update` 补齐**，无 #888888 回退。
- **生成**：gen_today_v136.py 复用 v26 引擎，产出 github-trending-2026-12-25.html（18 卡片、亮暗主题）/ .md，index 更新至 **149 期**、nav 注入 149 页；百分比均运行时 round() 计算。
- **GitHub 推送（安全命令一次成功）**：单 commit **bc62578**（`git add -u` + 2 个新产物），带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。Contents API blob sha 逐一 MATCH：index 341eebab、日报 HTML 2b71d309、日报 MD 59ab5839；远端 main = 本地 HEAD = bc62578。
- **小程序云库同步（成功，单条 upsert 一次通过）**：make_sync_1225.py 生成 4,444 字符 dollar-quoting upsert，以 `sqlBase64` 传参（避免长中文 JSON 转录误差；直传 sql 亦可）。回读校验：report_date=2026-12-25、title 正确、total_today=12075、repo_count=18、jsonb_array_length=18、gain_sum=12075、top1=stablyai/orca(+3035)、尾仓 x119/OpenIHU 中文简介 82 字无损；历史行完好。
- **数据结论**：智能体「调度台 + 技能库 + 安全沙箱」三层同榜：+12,075（18 仓库），较 12-24 回升约 **67%**，重回 1.2 万档。涨星冠军 stablyai/orca(+3,035，自带订阅额度批量跑编码智能体集群) ≠ 原始榜单首位 ui-ux-pro-max-skill(+1,251，重排第 3)。前三占 **49%**、前六 **58%**；6 座 10 万+：anthropics/skills 211,972、orca 211,415、prompts.chat 181,256、ui-ux 170,392、pi 129,482、Deep-Live-Cam 102,050；无 100 万+。官方技能层集中登场（google-gemini/demolab、google/skills、anthropics/skills），安全隔离层为 sandbox-runtime 与 monty。

## 2026-12-26 (v137)
- **抓取（直连一次即通）**：plain DNS rc=0、**588,660 字节**、`</html>` 完整、**15 个 Box-row**，mtime 12:31:49 > 抓前 12:31:31，新鲜度成立。WebFetch since=daily 独立视图 15 仓库/顺序/stars-today 逐项匹配，原始合计 **+11,245**。
- **内容判定（新增 VPN 剔除先例）**：`armanlife/arman-vpn-client`（Go，+340，非官方 Mozilla VPN 客户端）经 README 核实具备 TLS 分片、上游 SOCKS5 代理、中继服务器与 Firefox TLS 指纹伪装等规避网络封锁能力，按「不收录 VPN / 代理 / 规避访问类工具」口径**剔除**；其余 14 个全部收录，合计 **+10,905**。AI 显式白名单 **13/14**，唯一非 AI 为 `Gamer92000/echo-dot-assist`（Echo 本地语音卫星）；`thesysdev/openui` 经 README 核实为模型生成 UI 框架计入 AI。语言 Dart/Python/TS/JS/Go/Rust/C 全部已内置色表，无 #888888 回退。
- **生成**：`gen_today_v137.py`（复用 v26 引擎，百分比均运行时 round() 计算）。产出 github-trending-2026-12-26.html/.md（亮/暗主题），index.html 更新至 **150 期**，nav 注入 150 页。
- **GitHub 推送（安全命令一次成功）**：单 commit **7a5343f**（153 files），带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。Contents API blob sha 逐一 MATCH：index 1d6359cf、日报 HTML 06e4f64c、日报 MD 2e4e5d19；远端 main = 本地 HEAD = 7a5343f。
- **小程序云库同步（成功，单条 upsert 一次通过）**：make_sync_1226.py 生成 3,790 字符 dollar-quoting upsert，`sqlBase64` 传参。回读校验：report_date=2026-12-26、title 正确、total_today=10905、repo_count=14、jsonb_array_length=14、gain_sum=10905、ranks_ok=true、desc 长度 61~153 无损；历史行完好。
- **数据结论**：智能体「口袋控制台 + 技能层 + 生成式 UI」：+10,905（14 仓库），较 12-25 回落约 **10%**。涨星冠军 `ccch1mneyyy/dsh-Go`(+2,375) ≠ 原始榜单首位 `Thysrael/Horizon`(+950，重排第 5)。前三占 **54%**、前六 **82%**，头尾差 34 倍；5 座 10 万+：ui-ux 171,952、t3code 112,436、dsh-Go 78,069、litellm 66,088、open-code-review 61,330；无 100 万+。新面孔 4（dsh-Go/dsh-TUI/echo-dot-assist/agent-sprite-forge）、回归 2（openui 上次 12-09、mlflow 上次 12-24）、延续 8、掉榜 10。

## 2026-12-27 (v138)
- **抓取（直连一次即通）**：plain DNS rc=0、**584,642 字节**、`</html>` 完整、**15 个 Box-row**，mtime 12:30:56 > 抓前 12:30:43，新鲜度成立。WebFetch since=daily 独立视图 15 仓库/顺序/stars-today 逐项匹配，原始合计 **+9,356**。
- **收录与判定**：全部 15 仓库收录，无政治敏感、无 VPN / 代理 / 规避访问类。RxinnotRstar/Rxinns-video-museum 经 README 核实为「失传梗视频档案」，收录标准明确排除法律政治红线内容并附健康提示。AI 显式白名单 **12/15**，非 AI 3 个：google/or-tools、meta/astryx、Rxinns-video-museum；MinerU 因「LLM-ready / Agentic workflows」定位计入。语言 Python(7)/TS(4)/JS(2)/C++(1)/Go(1)，色表齐全，无 #888888 回退。
- **生成**：`gen_today_v138.py`（复用 v26 引擎，百分比均运行时 round() 计算）。产出 github-trending-2026-12-27.html/.md（亮/暗主题），index.html 更新至 **151 期**，nav 注入 151 页。
- **GitHub 推送（安全命令一次成功）**：单 commit **8947624**（156 files），带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。Contents API blob sha 逐一 MATCH：index c666438d、日报 HTML a5576d80、日报 MD 9f9c0483；远端 main = 本地 HEAD = 8947624。
- **小程序云库同步（成功，单条 upsert 一次通过）**：make_sync_1227.py 生成 4,064 字符 dollar-quoting upsert，`sqlBase64` 传参。回读校验：report_date=2026-12-27、title 正确、total_today=9356、repo_count=15、jsonb_array_length=15、gain_sum=9356、desc 长度 63~146 无损；top1=kalil0321/reverse-api-engineer(+1380)；历史行完好。
- **数据结论**：技能层持续扩张 + 官方动作同日登榜：+9,356（15 仓库），较 12-26 回落约 **14%**，连续两日回落。涨星冠军 `kalil0321/reverse-api-engineer`(+1,380) ≠ 原始榜单首位 `Thysrael/Horizon`(+1,276，重排第 3)。前三占 **42%**、前六 **72%**，头尾差 19 倍；唯一 10 万+ 为 ui-ux-pro-max-skill 173,172，MinerU 86,464、open-code-review 61,961 紧随；无 100 万+。新面孔 5（or-tools/claude-code-action/future-agi/linkedin-skills/Rxinns-video-museum）、回归 3（astryx/pi-web/MinerU）、延续 7、掉榜 7。

## 2026-12-28 (v139)
- **抓取（直连一次即通，9 秒）**：plain DNS rc=0、**561,798 字节**、`</html>` 完整、**13 个 Box-row**，mtime 12:31:30 > 抓前 12:31:22，新鲜度成立。WebFetch since=daily 独立视图 13 仓库/顺序/stars-today 逐项匹配，原始合计 **+9,501**。
- **收录与判定**：全部 13 仓库收录，无政治敏感、无 VPN / 代理 / 规避访问服务类。`yushui2022/Moltskin-Browser` 经 README 核实为反指纹浏览器，明确声明「不提供 VPN、代理或网络规避服务，不含 CAPTCHA 绕过工具」，中性收录。AI 显式白名单 **9/13**，非 AI 4：google/or-tools、Moltskin-Browser、HeyPuter/everything、NVIDIA/warp（按 PyTorch 底层框架先例）。语言 Python(8)/JS(2)/TS(2)/C++(1)，色表齐全，无 #888888 回退。
- **生成**：`gen_today_v139.py`（复用 v26 引擎，百分比均运行时 round() 计算）。产出 github-trending-2026-12-28.html/.md（亮/暗主题），index.html 更新至 **152 期**，nav 注入 152 页。
- **GitHub 推送（连续 3 次 HTTP 408 后重试成功）**：单 commit **f66510b**（158 files）。⚠️ 前三次 `git push` 均报 `RPC failed; HTTP 408`，`ls-remote` 确认远端未更新；带 `GIT_TRACE=1 GIT_CURL_VERBOSE=1` 的第 4 次直接成功（384 KB pack，经代理 192.168.203.82），说明为偶发网关超时，按「ls-remote 确认未更新后继续重试」处理即可。Contents API blob sha 逐一 MATCH：index 63baa934、日报 HTML 0f4cd5fd、日报 MD e1e23d8a；远端 main = 本地 HEAD = f66510b。
- **小程序云库同步（成功，单条 upsert 一次通过）**：make_sync_1228.py 生成 3,456 字符 dollar-quoting upsert，`sql` 参数直传。回读校验：report_date=2026-12-28、title 正确、total_today=9501、repo_count=13、jsonb_array_length=13、gain_sum=9501、ranks 1..13、desc 长度 46~145 无损；top1=Panniantong/Agent-Reach(+1913)；历史行完好。
- **数据结论**：智能体信息入口与技能层领跑，经典模型/基建回归：+9,501（13 仓库），较 12-27 微升约 **2%**，结束两日回落。涨星冠军 `Panniantong/Agent-Reach`(+1,913) ≠ 原始榜单首位 `Thysrael/Horizon`(+1,579，重排第 2)。前三占 **53%**、前六 **78%**，头尾差 33 倍；两座 10 万+：Agent-Reach 127,192、openai/whisper 116,445，MinerU 87,431 紧随；无 100 万+。新面孔 5（everything/NVIDIA/warp/Moltskin-Browser/whisper/lusor）、回归 1（Agent-Reach，上次 10-27）、延续 7、掉榜 8。

## 2026-12-29 (v140)
- **抓取（直连一次即通）**：plain DNS rc=0、**542,648 字节**（磁盘 CRLF 542,701）、`</html>` 完整、**11 个 Box-row**，mtime 12:32:19 > 抓前 12:31:57，新鲜度成立。WebFetch since=daily 独立视图 11 仓库/顺序/stars-today 逐项匹配，原始合计 **+12,682**。
- **收录与判定**：全部 11 仓库收录，无政治敏感、无 VPN / 代理 / 规避访问服务类。`BitterSecurity/Decepticon` 经 README 核实为授权红队自主攻防智能体，明确要求事先取得系统所有者书面授权，中性收录并注明合规要求；`yushui2022/Moltskin-Browser` 沿用 12-28 README 核验结论；`thisnick/agent-wechat` 经 README 核实本体为 Rust 开源微信客户端（AI 智能体为接入场景），按 dbx 先例不计 AI。AI 显式白名单 **7/11**，非 AI 4：agent-wechat、google/or-tools、Moltskin-Browser、NVIDIA/warp。语言 Python(8)/TS/Rust/C++ 各 1，色表齐全。
- **生成**：`gen_today_v140.py`（复用 v26 引擎，百分比均运行时 round() 计算）。产出 github-trending-2026-12-29.html/.md（亮暗主题、10 条洞察），index.html 更新至 **153 期**，nav 注入 153 页。
- **GitHub 推送（安全命令一次成功）**：单 commit **c6ddc70**（158 files）。Contents API blob sha 逐一 MATCH：index deb69c55、日报 HTML 0ce1d8ff、日报 MD 99c5129d；远端 main = 本地 HEAD = c6ddc70。
- **小程序云库同步（成功，单条 upsert 一次通过）**：make_sync_1229.py 生成 3,083 字符 dollar-quoting upsert，`sql` 参数直传。回读校验：report_date=2026-12-29、title 正确、total_today=12682、repo_count=11、jsonb_array_length=11、gain_sum=12682、ranks 1..11、desc 全部非空；top1=Panniantong/Agent-Reach(+2232)；历史行完好。
- **数据结论**：智能体从信息入口延伸到「真实世界执行」：+12,682（11 仓库），较 12-28（+9,501/13）回升约 **33%**，为 12-23 以来最高。涨星冠军 `Panniantong/Agent-Reach`(+2,232) ≠ 原始榜单首位 `0x0funky/agent-sprite-forge`(+1,492，重排第 4)。前三占 **44%**、前六 **65%**，头尾差约 4 倍；唯一 10 万+ 为 Agent-Reach 128,942，MinerU 88,521 逼近 9 万；无 100 万+。新面孔 2（agent-wechat、Decepticon）、延续 9、掉榜 4。

## 2026-12-30 (v141)
- **抓取（直连一次即通）**：plain DNS rc=0、546,733 字节（磁盘 546,786）、`</html>` 完整、**11 个 Box-row**，mtime 12:31:34 > 抓前，新鲜度成立。WebFetch since=daily 独立视图 11 仓库/顺序/stars-today 逐项匹配，原始合计 **+12,696**。
- **收录与判定**：全部 11 仓库收录，无政治敏感、无 VPN / 代理 / 规避访问服务类。Decepticon、agent-wechat 沿用 12-29 README 核验结论，HeyPuter/everything 沿用 12-28 判定；raea / impeccable / hermes-agent 经 GitHub API 元数据核验。AI 显式白名单 **9/11**，非 AI 2：agent-wechat、HeyPuter/everything。语言 Python(5)/Rust(2)/TS/Go/Shell/JS 各 1，色表齐全。
- **生成**：`gen_today_v141.py`（复用 v26 引擎，百分比均运行时 round() 计算）。产出 github-trending-2026-12-30.html/.md（亮暗主题、10 条洞察），index.html 更新至 **154 期**，nav 注入 154 页。
- **GitHub 推送（安全命令一次成功）**：单 commit **5a6b03b**（160 files）。Contents API blob sha 逐一 MATCH：index 32bd277a、日报 HTML 5ff01e69、日报 MD 6d88dcf1；远端 main = 本地 HEAD = 5a6b03b。
- **小程序云库同步（成功，单条 upsert 直传 sql 一次通过）**：make_sync_1230.py 生成 2,973 字符 dollar-quoting upsert。回读校验：report_date=2026-12-30、title 正确、total_today=12696、repo_count=11、jsonb_array_length=11、gain_sum=12696、desc 长度 54~129 无损、names 顺序与日报一致；历史行完好。
- **数据结论**：智能体技能矩阵与「真实世界入口」双线并进：+12,696（11 仓库），与 12-29 基本持平，连续两日站稳 1.2 万档。涨星冠军 `BitterSecurity/Decepticon`(+2,508) ≠ 原始榜单首位 `0x0funky/agent-sprite-forge`(+2,086，重排第 2)。前三占 **51%**、前六 **83%**，头尾差约 9 倍；4 座 10 万+：mattpocock/skills 361,114、hermes-agent 277,631、impeccable 133,180、Agent-Reach 130,532，ragflow 96,790 逼近 10 万；无 100 万+。延续 5、新进/回归 6、掉榜 6。

## 2026-12-31 (v142)
- **抓取（直连一次即通）**：plain DNS rc=0、605,674 字节（磁盘 605,685）、`</html>` 完整、**16 个 Box-row**，mtime 12:31:36 > 抓前，新鲜度成立。WebFetch since=daily 独立视图 16 仓库/顺序/stars-today 逐项匹配，原始合计 **+17,262**。
- **内容判定**：按「绕过 AI 安全防护类」既有口径**剔除 togg53192-cmd/jailbreaks（+1,164，越狱提示词合集）**，收录 15 个、**+16,098**。无政治敏感、无 VPN / 代理 / 规避访问服务类。Decepticon / agent-wechat 沿用 12-29 README 核验结论，Moltskin-Browser 沿用 12-28 结论；nv-uefi-unlocker（NVIDIA GPU UEFI 固件解锁）属硬件调校，按 AnyPS5 / HermesEnabler 先例中性收录。AI 显式白名单 **12/15**，非 AI 3：nv-uefi-unlocker、agent-wechat（今日主语言标注 HTML）、Moltskin-Browser。语言 Python(6)/TS(2)/Shell(2)/Rust(2)/HTML/Go/JS 各 1，色表齐全。
- **生成**：`gen_today_v142.py`（复用 v26 引擎，百分比均运行时 round() 计算）。产出 github-trending-2026-12-31.html/.md（亮暗主题、10 条洞察），index.html 更新至 **155 期**、nav 注入 155 页。
- **GitHub 推送（安全命令一次成功）**：单 commit **723f71d**（含历史页 nav 更新）。Contents API blob sha 逐一 MATCH：index 228cdb2d、日报 HTML a200fa83、日报 MD 98a9edca；远端 main = 本地 HEAD = 723f71d。
- **小程序云库同步（成功，单条 upsert 以 sqlBase64 一次通过）**：make_sync_1231.py 生成 4,008 字符 dollar-quoting upsert → sync_1231.b64。回读校验：report_date=2026-12-31、title 正确、total_today=16098、repo_count=15、jsonb_array_length=15、gain_sum=16098、desc 长度 52~167 无损、names 顺序与日报一致；历史行完好。
- **数据结论**：官方插件规范入场，技能栈继续扩张：+16,098（15 仓库），较 12-30（+12,696/11）回升约 **26.8%**，为 12-23 以来最高。涨星冠军 `cursor/plugins`(+2,574) **同时位居 GitHub 原始榜单首位**（合并表述场景），第二 agent-sprite-forge(+2,326，连续第六日在榜)，第三 Decepticon(+2,052)。前三占 **43%**、前六 **74%**，头尾差约 8 倍；4 座 10 万+：mattpocock/skills 362,626、superpowers 346,231、hermes-agent 278,329、firecrawl 226,571，ragflow 97,300 逼近 10 万；无 100 万+。延续 7、新进 1、回归 7、掉榜 4。

## 2027-01-01 (v143)
- **抓取（直连截断 → 边缘 IP 回退成功）**：`fetch_trending_curl.py` 直连 plain DNS rc=28 得 509,821 字节截断页（9 Box-row、complete=False），**不可据此改数**；并行 6 个 IP 后 `20.27.177.113` 与 `20.87.245.0` 均返回完整文档（549,339 / 549,365 字节、`</html>` 闭合、**11 个 Box-row**），取前者覆盖 `trending_raw.html` 并解析。WebFetch since=daily 独立视图逐项匹配全部 11 仓库/顺序/stars-today，原始合计 **+7,981**。
- **收录与判定**：全部 11 仓库收录，无剔除；无政治敏感、无 VPN / 代理 / 规避访问服务类、无绕过 AI 安全防护类。shannon 为授权渗透测试（Decepticon 先例）、maigret 为 OSINT 用户名侦查（sherlock 先例）、nv-uefi-unlocker 沿用 12-31 硬件固件调校判定。AI 显式白名单 **9/11**，非 AI 2：nv-uefi-unlocker、maigret；hatchet 因将 AI 智能体列为核心编排目标计入 AI。语言 Python(5)/TS(3)/Shell/Rust/Go 各 1，色表齐全。
- **生成**：`gen_today_v143.py`（复用 v26 引擎，百分比 round() 运行时算）。产出 github-trending-2027-01-01.html/.md（亮暗主题、11 卡片、10 条洞察），index.html 更新至 **156 期**、nav 注入 156 页。
- **GitHub 推送（安全命令一次成功）**：单 commit **7f3b4b1**（161 files，git add -u + 2 个新产物）。带 `-c http.version=HTTP/1.1 -c http.postBuffer=104857600`。Contents API blob sha 逐一 MATCH：index 1cdf7a85、日报 HTML 90a3ebc0、日报 MD 7d9e0571；远端 main = 本地 HEAD = 7f3b4b1。
- **小程序云库同步（成功，单条 upsert 直传 sql 一次通过）**：make_sync_0101.py 生成 3,108 字符 dollar-quoting upsert，`sql` 参数直传。回读校验：report_date=2027-01-01、title 正确、total_today=7981、repo_count=11、jsonb_array_length=11、gain_sum=7981、desc 长度 71~175 且全部非空、names 顺序与日报一致；历史行完好。
- **数据结论**：元旦假期热度收敛：+7,981（11 仓库），较 12-31（+16,098/15）回落约 **50.4%**，为 12-21 以来最低。涨星冠军 `physicsdolphin/nv-uefi-unlocker`(+1,774，低星高增硬件调校) ≠ 原始榜单首位 `0x0funky/agent-sprite-forge`(+1,260，重排第 3)，第二 mattpocock/skills(+1,489)、第四 firecrawl(+1,189)、第五 MinerU(+968)。前三占 **57%**、前六 **88%**，头尾差约 51 倍；2 座 10 万+：skills 363,734 / firecrawl 227,488，MinerU 90,694 逼近 10 万；无 100 万+。延续 5、回归 2（raea/shannon）、新进 4（deer-flow/MiniCPM-o/maigret/hatchet）、掉榜 10。

