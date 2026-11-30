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
