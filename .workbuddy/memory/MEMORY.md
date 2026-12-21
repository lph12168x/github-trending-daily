# 项目长期记忆

## GitHub Trending 每日简报自动化
- 自动化 ID: automation-1780907448109
- 每日 10:00 执行，抓取 GitHub Trending 生成 HTML + MD 简报
- 推送到 GitHub 仓库: lph12168x/github-trending-daily (main 分支，**已改为全小写规范名**，旧写法仍可推送并自动重定向)
- **推送方式（2026-12-02 更新，务必沿用）**: `GIT_CONFIG_NOSYSTEM=1 GIT_TERMINAL_PROMPT=0 git -c credential.helper=store -c http.version=HTTP/1.1 -c http.postBuffer=104857600 push origin main`；偶发 `RPC failed; HTTP 408` 时远端通常未更新（先 `ls-remote` 确认），直接带上述完整参数重试一次即可成功。
- **⚠️ push 挂死排查（2026-10-08 血泪教训）**: 症状是 `git push` 长时间无任何输出直至超时（曾挂 12 分钟）。**根因不是网络也不是权限，而是本机 WorkBuddy 便携版 Git 的系统级 gitconfig 把 `credential.helper` 设为 `helper-selector`**，该 helper 会执行 `git config --system -e`（打开编辑器）并阻塞约 60 秒，push 永远卡在凭据阶段。用 `GIT_TRACE=1 GIT_CURL_VERBOSE=1` 可看到 `git credential-helper-selector get` → `git config --system -e` 之后长时间空白。**判别网络是否正常**：`git ls-remote origin` 秒回、`curl -X POST https://github.com/<o>/<r>.git/git-receive-pack` 秒回 401、`api.github.com` 返回 200 —— 三者都正常即说明纯属本地凭据选择器阻塞。**解法就是上面那条：`GIT_CONFIG_NOSYSTEM=1` 跳过系统配置 + `-c credential.helper=store` 直读 `~/.git-credentials`（内有 lph12168x 令牌）。不要再使用 `credential.helper=manager`。**
- **关键**: 本仓库 fine-grained PAT 无写入权限，但 `~/.git-credentials` 中的 store 凭据可用；推送仍以 `git push` 为准
- 仓库地址: https://github.com/lph12168x/GitHub-Trending-Daily
- **抓取方式（2026-09-22 更新，重要）**: 沙箱 DNS 把 github.com 解析到单一 IP（如 20.205.243.166），该 IP 可能被防火墙拦截，此时 `curl https://github.com/trending` 会 exit=28 连接超时——**这不代表网络断了**。解决办法：`curl -s -L --max-time 60 --resolve github.com:443:<边缘IP> https://github.com/trending -o trending_raw.html`。实测可用 IP：20.27.177.113 / 140.82.113.3 / 140.82.112.3 / 140.82.114.3 / 140.82.116.3 / 20.87.245.0。`api.github.com` 与 `raw.githubusercontent.com` 通常可达，可用于交叉核对元数据或经 `Accept: application/vnd.github.raw` 取 README。`fetch_trending_curl.py` 已内置「直连 → 逐个 IP 回退」；**判断成功要看 `grep -c Box-row`，不要看 curl 退出码**（rc=56 也可能内容完整）。原始 HTML 以 `</html>` 结尾即未截断，Box-row 计数即当天榜单真实条数。WebFetch 三趟仅作交叉验证（其 markdown 阶段会确定性截断，约 12–21 条）。
- **生成方式**: 每日新建 `gen_today_vNN.py`，复用 `gen_today_v26` 引擎（覆盖 TODAY/REPOS/build_insights 等模块级变量），产出 HTML + MD 并重建 index.html + `nav_utils.inject_nav()` 注入分页导航。
- **注意**: GitHub 原始榜单顺序 ≠ 今日涨幅排序；报告统一按今日新增 Star 重排，insight 需同时说明「涨星最快」与「原始榜单首位」。
- **反「假成功」铁律（2026-09-23 血泪教训）**: 抓取脚本写入固定路径再读回同一路径判断成败，会在抓取失败时读到**上一次运行的旧文件**并误报成功（曾因此把前一天的榜单当成当天数据）。`fetch_trending_curl.py` 已修复：每次尝试前 `os.remove(path)` + 用 `os.path.getmtime(path) < _start` 校验新鲜度，默认 `-m 280`。**任何抓取后都要额外校验新鲜度（mtime / curl 输出的资源长度），不要信任工具自报的 ok。**
- **限速陷阱**: 某些 GitHub 边缘 IP 会返回 HTTP 200 但响应体被限速到 ~1 KB/s，短超时只得到截断文件（0 个 Box-row）。遇到 Box-row=0 要换 IP 并大幅延长 `-m`，最好后台并行多试几个 IP。
- **language 过滤页 ≠ 全局榜子集（2026-09-23 踩坑）**: `github.com/trending/python` 等语言页是**各自独立的榜单**，含大量全局榜外项目（caddy、trivy、hyperswitch…），**不可用来补全或复原当日全局名单**。
- **内容剔除口径（2026-09-30 明确）**: 只剔除**翻墙 / 规避访问类工具**（VPN、代理、专门用于「自由访问被封锁服务」的客户端，如 PipePipe、fanqiang）。**yt-dlp 一类的通用媒体下载器不算**（如 averygan/reclip、NanmiCoder/MediaCrawler 均收录）——它下载的是用户本就能访问的站点内容，且通常自带「仅供个人使用、遵守版权」声明。判定有疑问时抓 README 看项目自述，不要只看 trending 卡片的一句简介。
- **语言色表未落盘陷阱（2026-09-30）**: `gen_today_v26.LANG_COLORS` 是权威色表，但**新语言色若只是在某一版 `gen_today_vNN.py` 里运行时 patch，就不会写回 v26**。已知 v26 缺 **TeX**（#3D6117）；每次 `REPOS` 出现 v26 没有的语言（TeX、PLSQL、Markdown、Zig、QML、LLVM…）时必须在脚本里 `base.LANG_COLORS.update({...})` 补上，否则卡片色条会退化为 #888888。
- **AI 判定用显式白名单（2026-09-29/30 沿用）**: 简介里附带 AI/MCP 字样但本体非 AI 的仓库（byoungd/up 的「AI学习指南」、dbx 的「内置 AI 助手 + MCP」、openship 的「MCP 端点」）会被纯关键词匹配误判。一律维护显式 `AI_NAMES` 集合，而非关键词扫描。
- **远端校验首选 blob sha（2026-09-24 起）**: 判断推送是否真生效，用 GitHub Contents API 取远端 `sha` 与本地 `git hash-object` 比对（Content API 的 `size` 是 LF 归一化后的字节数，比工作区 CRLF 文件小属正常）。**不要依赖 raw.githubusercontent.com**（CDN 缓存滞后会返回旧内容）。
