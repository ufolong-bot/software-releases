# 电子纸助手

通过 USB 数据线管理 Sony DPT-RP1、DPT-CP1 和富士通 QUADERNO 电子纸中的 PDF 文件，无需安装 Python。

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

安装包已在 Mac 构建并本机安装验证，正等待上传到本仓库。目标为 Apple Silicon（arm64）、macOS 26 或更高版本；当前采用临时签名，未通过 Apple 公证。下载链接会在上传完成后补充。

## 校验与第三方组件

下载页提供 SHA-256 校验文件。Windows 可用 PowerShell `Get-FileHash -Algorithm SHA256 <文件路径>` 核对。

[第三方组件、许可与对应源码](THIRD_PARTY.md)。便携版提供动态库替换入口；请保留解压出的整个目录。
