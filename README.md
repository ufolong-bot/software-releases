# 软件发布与下载

这里统一提供公开软件的安装包、使用说明和版本记录。请从下表进入对应产品；以后发布的新软件也会在这里列出。

| 软件 | 用途 | Windows | macOS | 使用说明 |
| --- | --- | --- | --- | --- |
| 叮咚修图 | 人像精修、参考图追色与批量导出 | [2026.12.29 便携预览版](https://software.piano.com.cn/deeptone/download.html) | [2026.12.29 Apple Silicon 预览版](https://software.piano.com.cn/deeptone/download.html#mac) | [使用说明](products/deeptone/README.md) |
| 会影 | 图片浏览、相机 RAW 预览与标注 | [1.0.11 便携版](https://software.piano.com.cn/huiying/download.html) | — | [使用说明与源码](products/huiying/README.md) |
| 电子纸助手 | 在电脑上管理电子纸中的 PDF 乐谱、书籍和文档 | [0.9.0-rc3 下载](https://github.com/ufolong-bot/software-releases/releases/tag/epaper-windows-v0.9.0-rc3) | [1.0.2 预览版下载](https://github.com/ufolong-bot/software-releases/releases/tag/epaper-macos-v1.0.2) | [查看说明](products/epaper-assistant/README.md) |

## 电子纸助手

**把电子纸接到电脑上，直接整理里面的 PDF 文件。**

电子纸助手是一款 Windows / Mac 桌面软件，面向 Sony DPT-RP1、DPT-CP1 和富士通 QUADERNO 用户。适合整理 PDF 乐谱、电子书、工作文档和阅读资料：传入新文件、按文件夹分类、下载到电脑备份，也能把放错位置的文件移到合适的目录。

开发电子纸助手的起因很简单：日常使用中，觉得 Sony 官方 Digital Paper App 不够好用，整理大量 PDF 乐谱和文档时不够顺手。因此，希望做一个更贴近电脑文件管理习惯的工具，让传文件、分文件夹和移动资料这些常用操作更直接。

- **传文件**：把电脑里的 PDF 上传到电子纸，或把设备文件下载到电脑。
- **整理资料**：浏览与搜索当前文件夹，新建目录，重命名、移动或删除文件。
- **熟悉的操作**：右键剪切、复制、粘贴，逐层选择移动目录；同名文件覆盖前会询问，剪切状态会以灰色文件名提示。
- **查看内容**：查看 PDF 预览，双击文件可在电脑上打开副本。

使用时通过 **USB 数据线连接**，首次按提示输入设备屏幕上的配对码，不需要在电子纸上安装辅助 APK。

[查看完整介绍、支持范围和使用方法](products/epaper-assistant/README.md)

当前下载均为预览/候选版本。Mac 包适用于 Apple Silicon、macOS 26 或更高版本；具体系统要求、签名状态和功能限制见对应说明。

## 下载方式

打开对应版本页面，在 **Assets** 中选择程序。Windows 单文件版下载 EXE 后直接运行；便携版 ZIP 需要完整解压后运行。不要把 GitHub 自动生成的 Source code 压缩包当作软件安装包。

各产品独立使用版本号。这个仓库提供公开下载，不包含私有开发仓库、账号、设备配对资料或用户文档。
