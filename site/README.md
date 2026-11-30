# 软件下载站页面

- 首页 `index.html`：软件目录、功能摘要、各平台版本及使用/版权入口。
- `epaper-assistant/`：电子纸助手，Windows/Mac/iOS/安卓/鸿蒙五个平台位置。
- `synco/`：节拍器，iOS/安卓/鸿蒙三个位置；iOS 链接官方 App Store。未提供的平台保留位置，无下载按钮。鸿蒙官方产品链接核验后设置 `build_pages.py` 的 HUAWEI。
- 每款软件均有 `index.html`（介绍与版本下载）、`guide.html`（使用与安装）、`copyright.html`（版权许可）。共享样式在 `assets/`。
- 安装包直接链接到各平台独立的 GitHub Release，禁止使用全仓库 latest 或源码 ZIP 作为安装包。
- 生成：`python site/build_pages.py`。页面是静态 HTML，不需要浏览器执行脚本。
- 打包：`python site/package_site.py <已核对的现有整站包.zip> <新包.zip>`。仅覆盖此目录中的公开网页/图片/CSS，保留原隐私政策、签名 APK 及其他资源，不复制私有源码。勿上传旧整站包覆盖新版本。
- 检查：`python site/check_site.py <新包.zip>`；再查看桌面/手机布局并核对真实下载链接和平台条件。
- 原网站工程同步位置为 `D:/Codex/synco/Release/filing/piano-deployment/`；下载站的 Synco 页面对应其 `synco/android.html`，不要覆盖另一个支持站使用的 `synco/index.html`。
