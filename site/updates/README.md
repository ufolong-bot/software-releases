# 当前站点的移动下载增量

2026-12-28：本仓库原 site/ 生成器对应旧站，勿用其覆盖现行四产品软件站。当前源码位于维护电脑的 D:/Codex/软件下载；021 生产包已逐文件从公网验证。本目录仅保存本轮经过授权的移动下载增量，不包含其他任务尚未提交的全部源码。

mobile-downloads-20261228.patch 修改该最新源码的 10 个文件：catalog.js、build.py、电子纸 4 个 source/ 模板及其 4 个生成页。先在完整源码目录运行 git apply --unidiff-zero --check /path/to/mobile-downloads-20261228.patch，通过后使用 git apply --unidiff-zero /path/to/mobile-downloads-20261228.patch 应用；基线不符时停止并人工合并，不能强行覆盖。运行 PYTHONUTF8=1 python build.py 生成，发布时只把 catalog.js 和电子纸 4 个 HTML 叠加到最新完整生产包，其余 50 个文件需保持原样。Windows PowerShell 使用环境变量 $env:PYTHONUTF8='1'。

iOS 指向 Apple 已发布商店版；Android 指向独立预发布测试 APK。本轮不改桌面版本、其他软件或计数后台；新增手机入口不参与旧桌面下载计数。更新 Android 正式签名/版本时应重新检查 APK、校验、隐私及安装说明。

## 页面回归

设置 PUBLIC_DIR 为完整发布目录，PLAYWRIGHT_PATH 为已安装的 playwright 模块路径，运行 node site/updates/mobile-downloads.test.cjs。测试在隐藏浏览器中以本地文件响应页面，拦截统计写入，检查 320/390/768/1440px 共 20 个页面宽度组合、首页四平台下载和安卓筛选、指南跳转、旧四个统计目标保留。截图写入 OUTPUT_DIR 或系统临时目录，不写入 Git。测试页面布局不代表手机 APK 实机验收。

## 会影 1.0.11（024）

[会影补丁](huiying-1.0.11.patch)基于 023 的可编辑源码，包含模板、生成页、下载目录、统计映射和测试。使用完整源码目录，不在本仓库旧版 site 生成器上运行。对已包含 024 的工作区请跳过。其他产品可能有并行改动，先检查补丁上下文。

1. 在源码工作副本执行 `git apply --check <补丁路径>`，通过后执行 `git apply <补丁路径>`。补丁使用 LF，应在 LF 工作副本应用。
2. 将 [icon.png](../../products/huiying/icon.png) 同时复制为 assets/huiying.png 和 huiying/icon.png，将 [home.png](../../products/huiying/home.png) 复制为 huiying/home.png。运行 `python -X utf8 build.py` 并核对生成文件，只采用会影相关改动。
3. 运行 `node tests/backend.cjs`。设置 PUBLIC_DIR 指向完整静态包目录、PLAYWRIGHT_PATH 指向 Playwright 模块，再运行 `node tests/browser.cjs`。验证首页和下载页共用新版计数，旧版仅保留历史数据。下载与对应源码见[会影](../../products/huiying/README.md)。

## 会影 1.0.12 白边版（026）

[下载更新补丁](huiying-1.0.12.patch)合并 025 的外观与 026 的下载更新，基于 024 对应的可编辑工作副本，按 024 的步骤检查和测试。按上节第 2 步复制本仓库新版白边图标和首页截图。后端 targets.json 新增 1.0.12 并保留历史计数，前端仅展示最新便携包。从 025 部署到 026 时只更新 catalog.js、stats-v2.js 和会影的首页、下载页、版权页。

## 会影 1.0.18

[下载补丁](huiying-1.0.18.patch)基于 026，沿用上一版图标。按 024 的方法在 LF 工作副本检查补丁并测试。更新统计目标时保留原始计数，再更新 catalog.js、stats-v2.js 和会影的介绍、下载及版权页。前端只关联 1.0.18 便携包。

## 叮咚修图 Windows 便携预览版

[站点增量](deeptone-preview.patch)基于 027 的静态文件及当时的 backend/targets.json，文本统一为 LF 并保留末尾换行。先执行 git apply --check --unidiff-zero，确认后用 git apply --unidiff-zero 应用。另从官网保存 [图标](https://software.piano.com.cn/assets/deeptone.png) 和 [界面图](https://software.piano.com.cn/deeptone/home.png) 到同名路径。backend/targets.json 仅供计数服务使用，不放入静态站。保留多开助手 Mac 入口和会影 1.0.18。

## 叮咚修图 Mac 独立预览版

[Mac 下载补丁](deeptone-macos.patch)以官网 030 完整静态目录为基线。下载清单见 [Mac 版](../../products/deeptone/release-macos.json)。请保留 [Windows 版](../../products/deeptone/release.json) 的下载链接和统计键。Mac 使用单独的 DMG 和校验文件，本次不增加统计目标。

1. 使用 030 的副本，统一待修改文件换行为 LF。在静态目录执行 `git apply --check --unidiff-zero <补丁路径>`，通过后执行 `git apply --unidiff-zero <补丁路径>`。仅修改 catalog.js 与 deeptone 下的 index、download、guide、copyright 四页。不要用旧生成器覆盖生产站。已有更新时先逐项比对，避免覆盖并行发布。
2. 从本仓库运行 `node site/updates/deeptone-macos.test.cjs`。设置 PUBLIC_DIR 为完整静态目录的绝对路径。可用 PLAYWRIGHT_PATH 指定已安装的 Playwright，CHROME_PATH 指定 Chrome，OUTPUT_DIR 指定已有的截图目录。
3. [页面回归](deeptone-macos.test.cjs)检查五个产品页面、平台排序、快捷下载、Mac 指南和两端校验入口。线上只读复查时移除 PUBLIC_DIR 并设置 CHECK_LIVE=1。测试拦截统计请求，安装包仍需单独核对摘要。

本次 Mac DMG 与校验文件经授权改为官网直下，对应目录为 `deeptone/downloads/2026.12.29-preview-V02B/`。公开清单中的 tag 用作版本标识。重建或切换整站时，按清单核对并保留这两份文件，勿只应用文字补丁。安装包与校验文件不进入 Git。Windows 直下改动见下节。

## 叮咚修图 Windows 官网直下

在上述 Mac 增量已应用的 70 项目录上使用 [Windows 补丁](deeptone-windows-direct.patch)，按相同方式以 LF 重放。先按 [Windows 清单](../../products/deeptone/release.json) 上传 ZIP 和 SHA256SUMS-V02B.txt，匿名下载并核对摘要后再更新 stats-v2.js、catalog.js 和 deeptone/download.html。保留原 GitHub 镜像、统计键与 Mac 文件。整站重建需同时保留两端共四个下载文件，合计 72 项。用上节的页面回归同时验证两端。
