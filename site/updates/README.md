# 当前站点的移动下载增量

2026-12-28：本仓库原 site/ 生成器对应旧站，勿用其覆盖现行四产品软件站。当前源码位于维护电脑的 D:/Codex/软件下载；021 生产包已逐文件从公网验证。本目录仅保存本轮经过授权的移动下载增量，不包含其他任务尚未提交的全部源码。

mobile-downloads-20261228.patch 修改该最新源码的 10 个文件：catalog.js、build.py、电子纸 4 个 source/ 模板及其 4 个生成页。先在完整源码目录运行 git apply --unidiff-zero --check /path/to/mobile-downloads-20261228.patch，通过后使用 git apply --unidiff-zero /path/to/mobile-downloads-20261228.patch 应用；基线不符时停止并人工合并，不能强行覆盖。运行 PYTHONUTF8=1 python build.py 生成，发布时只把 catalog.js 和电子纸 4 个 HTML 叠加到最新完整生产包，其余 50 个文件需保持原样。Windows PowerShell 使用环境变量 $env:PYTHONUTF8='1'。

iOS 指向 Apple 已发布商店版；Android 指向独立预发布测试 APK。本轮不改桌面版本、其他软件或计数后台；新增手机入口不参与旧桌面下载计数。更新 Android 正式签名/版本时应重新检查 APK、校验、隐私及安装说明。

## 页面回归

设置 PUBLIC_DIR 为完整发布目录，PLAYWRIGHT_PATH 为已安装的 playwright 模块路径，运行 node site/updates/mobile-downloads.test.cjs。测试在隐藏浏览器中以本地文件响应页面，拦截统计写入，检查 320/390/768/1440px 共 20 个页面宽度组合、首页四平台下载和安卓筛选、指南跳转、旧四个统计目标保留。截图写入 OUTPUT_DIR 或系统临时目录，不写入 Git。测试页面布局不代表手机 APK 实机验收。
