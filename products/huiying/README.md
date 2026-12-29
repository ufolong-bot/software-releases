# 会影 Windows x64

[软件介绍](https://software.piano.com.cn/huiying/) · [官方下载](https://software.piano.com.cn/huiying/download.html) · [使用指南](https://software.piano.com.cn/huiying/guide.html) · [版权说明](https://software.piano.com.cn/huiying/copyright.html)

[1.0.18 快捷编辑版](https://github.com/ufolong-bot/software-releases/releases/tag/huiying-windows-v1.0.18)于 2026-12-29 发布。完整解压未签名的 Windows x64 便携包，运行会影.exe。打开图片后，点击标题栏的铅笔可标注图片，窄窗口可从「编辑与输出」进入。一键关联需要 Windows 11 22H2 或更高版本。

[对应 Windows 源码及构建说明](https://github.com/ufolong-bot/software-releases/releases/download/huiying-windows-v1.0.18/Huiying-1.0.18-source.zip)基于 PicView，按 GNU GPLv3 提供。发行页自动生成的源码归档只包含发布仓库。1.0.10、1.0.11 和 1.0.12 便携包已撤下，保留对应源码和历史计数。

## 下载管理

运行 `python products/huiying/manage.py` 或在装有 Python 3.12 的 Windows 上双击 downloads.cmd。脚本读取官网链接及 GitHub Release，核对[清单](release.json)中的大小和 SHA-256。若公开 API 限流，可将已登录的 GitHub CLI 加入 PATH。资产下载次数包含重复和测试下载。官网显示按钮点击次数，两者均不能代表安装人数。

维护时先审核新版本便携包、对应源码、许可及校验文件。更新版本清单和站点模板，参考[站点增量说明](../../site/updates/README.md)。发布后复查匿名下载、官网链接和各版本计数。
