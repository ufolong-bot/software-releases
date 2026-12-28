# 电子纸助手

[使用与反馈](SUPPORT.md)

**电子纸助手用于连接电子纸设备，预览、传输和整理 PDF。电脑版提供 Windows / Mac；手机版提供 iOS 商店入口及安卓测试版。**

- [各平台下载](https://software.piano.com.cn/epaper-assistant/download.html)
- [iOS 官方 App Store](https://apps.apple.com/us/app/id6840841343)：当前 1.1.1，iOS / iPadOS 16+；中国大陆暂未提供，地区供应以商店为准。
- [安卓 0.1.1-dev1 测试版](ANDROID-0.1.1-dev1.md)：Android 8.0+，开发签名，尚未完成手机实测。

以下文件管理介绍以电脑版为主。手机端使用局域网或电子纸热点，安装与功能边界见对应下载说明。

如果你平时把乐谱、PDF 电子书或工作资料放在电子纸上，可以用它在电脑的大屏幕上浏览目录、传输文件、分类整理和下载备份。软件通过 USB 数据线与设备通信，无需安装 Python，也不需要在电子纸上安装辅助 APK。

## 开发初衷

开发电子纸助手的起因很简单：日常使用中，觉得 Sony 官方 Digital Paper App 不够好用，整理大量 PDF 乐谱和文档时不够顺手。因此，希望做一个更贴近电脑文件管理习惯的工具，让传文件、分文件夹和移动资料这些常用操作更直接。

## 能帮你做什么

| 你想做的事 | 软件提供的操作 |
| --- | --- |
| 把新乐谱、书籍或资料放进电子纸 | 选择 PDF 上传，或将 PDF 拖进文件列表 |
| 把设备里的文件保存到电脑 | 下载 PDF，选择电脑上的保存位置 |
| 整理越来越多的文件 | 浏览文件夹、搜索当前目录、新建文件夹、重命名和删除 |
| 把文件分类到其他目录 | 剪切/复制后粘贴，或点击“移动”逐层选择目标文件夹 |
| 判断哪些文件准备移动 | 剪切后的文件名变灰，按 Esc 可取消剪切 |
| 处理目标目录的同名文件 | 先询问是否覆盖，确认后再替换 |
| 确认文件内容 | 查看 PDF 预览，双击在电脑上打开副本 |

电脑打开的是下载副本，电脑上的编辑不会自动传回电子纸。当前文件整理功能以 PDF 为主，详细限制见下面各版本说明。

## 支持哪些设备

适配 Sony **DPT-RP1、DPT-CP1** 和富士通 **QUADERNO A4/A5 系列**。RP1、CP1、FMVDP53C 的 Windows 基本连接与文件操作有历史实机记录，Mac 有 CP1/A5C 的连接与目录读取记录；其他富士通型号主要完成识别和协议适配，不能视作所有型号、所有新功能都已实测。

## 第一次使用

1. 根据电脑系统下载下面对应的版本，启动软件。
2. 用支持数据传输的 USB 线连接电子纸，保持设备唤醒。
3. 首次连接时，在电脑上输入电子纸屏幕显示的配对验证码。
4. 连接成功后浏览设备目录，选择文件进行上传、下载或整理。


## Windows 0.9.0-rc3

- [单文件 EXE：下载后直接运行](https://github.com/ufolong-bot/software-releases/releases/download/epaper-windows-v0.9.0-rc3/EPaperAssistant-Windows-x64-v0.9.0-rc3.exe)
- [便携版 ZIP：完整解压后运行](https://github.com/ufolong-bot/software-releases/releases/download/epaper-windows-v0.9.0-rc3/EPaperAssistant-Windows-x64-portable-v0.9.0-rc3.zip)
- [版本说明与全部文件](https://github.com/ufolong-bot/software-releases/releases/tag/epaper-windows-v0.9.0-rc3)

面向 Windows x64，已在 Windows 11 x64 构建和检查；本版本是尚未进行代码签名的候选版。Windows 10 和不同驱动环境仍可能需要适配。

1. 使用支持数据传输的 USB 线接入设备。
2. 首次连接时输入电子纸屏幕上的配对码；之后使用本机保存的配对资料连接。
3. 可上传/下载 PDF、新建目录、重命名、删除及在设备内整理文件。
4. PDF 右键支持剪切、复制、粘贴，Ctrl+X/C/V；剪切后文件名变灰，Esc 可取消剪切。
5. “移动”可逐层选择目标目录。移动/粘贴遇同名先询问是否覆盖，默认取消。

确认覆盖后会暂存旧文件，新文件核对完成后才清理备份。遇到异常请按提示刷新源和目标目录、核对可能保留的“覆盖备份”文件。请勿在其他客户端同时改动同一批文件；不确定写入不会自动重试。

真实设备的文件夹递归移动/复制、跨设备剪贴板、拖出到资源管理器和自动同步尚未开放。剪贴板操作只用于当前设备内的 PDF。电脑打开的是副本，修改不会自动传回。

本次 Windows 源码自动化检查 57 项通过；单文件及便携版均通过独立环境启动自检。新增覆盖流程尚未完成各型号实机验收。RP1/CP1/FMVDP53C 的旧版 USB 认证与基本文件操作曾实测，其他富士通型号不能据识别支持视作实机通过。

## Mac 1.0.2

- [DMG 安装包](https://github.com/ufolong-bot/software-releases/releases/download/epaper-macos-v1.0.2/EPaperAssistant-1.0.2-macOS-arm64.dmg)
- [ZIP 应用包](https://github.com/ufolong-bot/software-releases/releases/download/epaper-macos-v1.0.2/EPaperAssistant-1.0.2-macOS-arm64.zip)
- [版本说明、使用说明及 SHA-256 校验](https://github.com/ufolong-bot/software-releases/releases/tag/epaper-macos-v1.0.2)

适用 Apple Silicon（arm64）、macOS 26 或更高版本，不适用于 Intel Mac。打开 DMG，将“电子纸助手”拖入 Applications；或解压 ZIP 后移动应用，无需安装 Python。

这是采用 ad-hoc 临时签名、尚未通过 Apple 公证的预览版，其他 Mac 可能受到 Gatekeeper 拦截；不是已公证稳定版，请勿关闭系统安全功能。升级只替换应用，保留本机配对资料。

支持设备内 PDF 剪切/复制/粘贴（Command+X/C/V）、移动目录选择、同名覆盖确认、剪切灰色状态和 Esc 取消。覆盖保护及限制与上述 Windows 说明一致；上传和下载仍不覆盖同名文件。

Mac 本地回归共61项：60通过、1项平台专用用例跳过；已完成打包/安装后的启动与PDF渲染、签名完整性及文件校验。本版新增设备写入、覆盖清理及长期稳定性尚待实机验收；历史CP1/A5C连接验证不代表新增功能已全部验收。第三方许可与实际依赖清单包含在应用 Contents/Resources/licenses 以及本次发布的 ThirdPartyNotices ZIP 中。

Mac 可运行 `shasum -a 256 <文件路径>` 核对下载文件。

## 校验与第三方组件

下载页提供 SHA-256 校验文件。Windows 可用 PowerShell `Get-FileHash -Algorithm SHA256 <文件路径>` 核对。

[第三方组件、许可与对应源码](THIRD_PARTY.md)。便携版提供动态库替换入口；请保留解压出的整个目录。
