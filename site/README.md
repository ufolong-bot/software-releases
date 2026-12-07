# 软件下载站页面

- 首页 `index.html`：选择软件、查看用途与可用平台；“了解软件”进入介绍，“版本下载”可直达下载页。首页不堆放指南、许可和未发布平台链接。
- 本站“返回主站”就是返回软件下载首页 `https://software.piano.com.cn/`，不要链接到外部主域名；首页自身不显示重复返回入口。
- `epaper-assistant/`：电子纸助手，Windows/Mac/iOS/安卓/鸿蒙五个平台位置。
- `synco/`：节拍器，iOS/安卓/鸿蒙三个位置；iOS 链接官方 App Store。未提供的平台保留位置，无下载按钮。鸿蒙官方产品链接核验后设置 `build_pages.py` 的 HUAWEI。
- 每款软件均有 `index.html`（默认介绍）、`download.html`（平台/版本/安装包）、`guide.html`（使用与安装）、`copyright.html`（版权许可）。四页属于同一软件，有统一导航和带当前位置的面包屑。共享白蓝样式为 `assets/catalog-v3.css`；旧CSS保留兼容缓存中的旧页。
- 介绍页使用独立 `assets/product-v1.css`，按官网式首屏展示真实产品界面；目录/下载/指南/版权页维持简洁样式。设计约定及图片来源见 `DESIGN.md`。
- 安装包直接链接到各平台独立的 GitHub Release，禁止使用全仓库 latest 或源码 ZIP 作为安装包。
- 生成：`python site/build_pages.py`。下载链接使用静态 HTML，设备推荐与统计由浏览器脚本增强。
- 打包：`python site/package_site.py <已核对的现有整站包.zip> <新包.zip>`。仅覆盖此目录中的公开网页/图片/CSS，保留原隐私政策、签名 APK 及其他资源，不复制私有源码。勿上传旧整站包覆盖新版本。
- 检查：`python site/check_site.py <新包.zip>`；再查看桌面/手机布局并核对真实下载链接和平台条件。
- 原网站工程同步位置为 `D:/Codex/synco/Release/filing/piano-deployment/`；下载站的 Synco 页面对应其 `synco/android.html`，不要覆盖另一个支持站使用的 `synco/index.html`。
- 组件版本、源码与许可说明直接在 `epaper-assistant/copyright.html#components` 阅读，修改时与 `products/epaper-assistant/THIRD_PARTY.md` 保持一致。最近完整检查见 `AUDIT-2026-11-30.md`，该次发布包为 `.staging/software-audit-fixes.zip`。

## Synco 下载页

- 模板在 `build_pages.py`，用 `python site/build_pages.py` 生成 `synco/download.html`。无脚本时仍可使用四个入口和平台锚点。
- `synco/download-preferences.js` 排列已识别的移动设备入口，明确的平台锚点优先。朋友圈固定使用 [安卓下载入口](https://software.piano.com.cn/synco/download.html?utm_source=wechat_moments#android)。
- `synco/download-stats.js` 继续使用现有同源接口 `/synco/download-stats`。统计服务由 CloudBase 单独维护。
- 单独发布 Synco 下载页时，在核验过的最新线上包中覆盖 `synco/download.html`、`synco/download-preferences.js`、`synco/download-stats.js`、`assets/synco-download.css` 和 `assets/site-v1.css`。保留同一站点的其他软件、原签名 APK 和旧站点资源。用 `python site/check_site.py <新包.zip>` 检查内部链接，再核对公开页面。
