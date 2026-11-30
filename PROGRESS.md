# 公共发布进度

更新时间：2026-11-30，Asia/Shanghai。

- 仓库：ufolong-bot/software-releases，公开，统一保存各软件的下载入口与Release资产。
- 电子纸助手Windows 0.9.0-rc3：已公开发布epaper-windows-v0.9.0-rc3，单文件EXE/便携ZIP/许可ZIP/校验文件四项资产长度与服务器SHA-256全部一致；未登录的下载检查HTTP200。
- 电子纸助手Mac 1.0.2：已由Mac端公开发布epaper-macos-v1.0.2，首页已提供独立入口；Apple Silicon/macOS26+、临时签名未公证，详见后文Mac发布记录。
- 不公开私有开发仓库、设备资料、配对凭据或日志。其他软件未获本次发布授权。
- 下一步：维护两端独立下载入口及测试边界；只有用户指定其他软件公开后才新增产品。保留其他产品/平台的并行修改。

## 2026-11-30 Mac 1.0.2 公开发布

- 标签：epaper-macos-v1.0.2；平台独立预览版，不替换Windows标签或全仓库latest。
- 来源：Mac本机已构建/安装验证的1.0.2/build2026113002；Apple Silicon arm64、macOS26+，ad-hoc签名、未Apple公证。
- 发布内容：DMG、ZIP、中文使用说明、发布元数据、第三方许可ZIP、SHA-256清单；仅Release资产，二进制不进入Git历史。
- 验证：既有61项Mac回归（60通过、1平台跳过）；本次另核对版本、ZIP完整性、DMG校验、签名完整性、资源中的本机私有文件及上传资产摘要，并匿名下载核对。新版设备写入、覆盖清理和长期稳定性仍未验收。
- 未发布私有应用源码、凭据、设备资料或日志。首页与产品页增加Mac独立下载入口，保留Windows并行发布记录。
- 后续：Developer ID签名/Apple公证及新增文件操作实机验收；Windows状态由对应发布任务维护。

## 2026-11-30 Windows 0.9.0-rc3 公开发布

- 发布页：https://github.com/ufolong-bot/software-releases/releases/tag/epaper-windows-v0.9.0-rc3 ，候选版/Pre-release。
- 单文件EXE 54,351,237字节，SHA-256 9a06241a5fe05b55fb914a208d6f14724a98148890325fa0f4b478684db82938；便携ZIP 54,296,941字节，SHA-256 73812f88248338b45fa72fd27a881c0285b8065a12c4232fed73939c44392939。
- 同时提供第三方许可ZIP、对应上游源码入口和SHA-256清单。源码57项测试通过；单文件/便携版隔离启动自检通过；ZIP CRC完整，未包含配对/研究密钥等个人资料。设备覆盖流程的新增实机验证仍未完成。
- 四项Release资产状态uploaded，服务器SHA-256/大小与本地逐项一致；匿名Release API及EXE/便携包下载HEAD均HTTP200，文件长度正确。
- 下载仓库从最初空仓库改名为software-releases，作为统一公开软件目录；没有更改私有源码仓库可见性。Mac资产由Mac任务独立维护，本次合入其首页/进度修改，没有覆盖。

## 2026-11-30 补充公开软件介绍

- 按用户要求在首页下载表增加用途说明，并直接介绍电子纸助手的定位、适用人群、PDF乐谱/书籍/文档场景、USB配对方式和主要功能。
- 产品说明页增加用途/功能对照、支持设备及实测边界、首次使用步骤；保留Windows/Mac下载链接、签名/系统条件和现有Mac发布内容。
- 仅更新公开说明与Windows发布页开头，不修改或重新上传安装包，不声称增加了AI找谱、格式转换或未验收的设备功能。

## 2026-11-30 补充开发初衷

- 用户要求说明Sony官方Digital Paper App不够好用；首页与产品页以个人使用感受描述开发动机，说明希望改善PDF乐谱/文档整理体验，不编造官方软件缺陷、性能对比或故障结论。
- Windows发布说明同步补充动机；安装包、版本及Mac发布内容保持原样。

## 2026-11-30 软件下载站：电子纸助手分版本页面

- 分支：main。新增公开页面源码 `site/epaper-assistant/`，目标地址 `https://software.piano.com.cn/epaper-assistant/`；截至本记录尚未发布到该域名，不能宣称已上线。
- Windows 0.9.0-rc3 的单文件 EXE、便携 ZIP，以及 Mac 1.0.2 的 DMG、ZIP 各有独立下载按钮；准确标注候选/预览状态、架构、系统要求、签名状态、版本说明和 SHA-256 入口。Mac 仍仅 Apple Silicon/macOS 26+。
- 页面包含用途、USB 配对步骤、文件操作、测试边界及开发初衷；采用站点现有配色与独立 CSS，不覆盖 Synco 正在并行调整的样式和内容。
- 实际验证：Chrome 桌面和 400px 响应式预览已查看，平台/按钮/说明显示正常；页面引用的 10 个 GitHub URL（含四项安装包、两份校验、版本和说明入口）匿名 HEAD 均 HTTP 200，安装包长度与既有发布记录一致；静态设计检测无发现，git diff --check 通过。本次只改网站，不增加客户端实机验证结论。
- 首页入口通过 `site/add-catalog-entry.py` 合入既有目录，遇已有入口或未知布局会停止；原目录和 Synco 资产逐字节保留。未修改 Synco 工作区中其他任务的文件，也未上传其源码或二进制到本公开仓库。
- 本地待部署包：`D:/Codex/software-releases/.staging/software-downloads-with-epaper.zip`。包含现有站点全部内容与新增电子纸页面，ZIP CRC 检查通过，已确认除首页增加入口外原有文件字节不变；构建包与检查脚本在被忽略的 .staging 中，不入 Git。
- 以上为页面准备阶段记录；上线结果及后续维护要求见下一节。

## 2026-11-30 11:46（Asia/Shanghai）软件下载站已上线

- 用户确认放到 `https://software.piano.com.cn/` 下面。登录恢复后更新原有 software-downloads 服务，部署版本 software-downloads-003（11:45:42 提交），控制台已确认成功。没有新建站点或改变域名。
- 首页已经增加“电子纸助手”入口；独立页面为 https://software.piano.com.cn/epaper-assistant/ ，Windows 0.9.0-rc3 的 EXE/便携 ZIP 与 Mac 1.0.2 的 DMG/ZIP 分别下载。页面源码功能提交61e185c，当前记录是后续部署交接提交。
- 发布前核对既有整站包8项文件与最新线上内容逐字节一致。部署后从公网读取：首页、电子纸3项资源、原网站CSS、Synco页面/图片/CSS/隐私政策/签名APK，共11项与部署包逐字节一致。四项安装包、两份校验和版本/说明链接再次匿名HTTP200。Chrome已经观察到正式域名上的电子纸页面内容。
- 目录及客户端产物未更换；没有新增客户端功能或实机验证结论。页面、安装包均仍保留候选/预览版和系统/芯片/签名说明。
- 为避免下次Synco整站发布覆盖入口，已把新增电子纸入口和独立页面合入原网站源码目录 `D:/Codex/synco/Release/filing/piano-deployment/`，并向其HANDOFF.md追加本次上线及保留要求；没有提交其原有不相关改动。公开权威源码仍为本仓库site/epaper-assistant/，后续两处页面变更须核对同步。
- 后续维护：客户端两平台独立发版时更新相应下载链接；整站重建必须保留全部软件目录与资源，不重新上传旧站点包。公网验证记录位于本地 `.staging/website-verification.json`；无当前发布阻碍。
