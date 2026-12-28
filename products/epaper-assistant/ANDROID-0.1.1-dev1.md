# Android 0.1.1-dev1 公开测试版

需要 Android 8.0 或以上，通过同一 Wi-Fi 或电子纸热点连接 Sony DPT / 富士通兼容设备，预览、传输及管理 PDF。不支持手机 USB 直连；原生鸿蒙版尚未提供。

- [下载测试 APK](https://github.com/ufolong-bot/software-releases/releases/download/epaper-android-v0.1.1-dev1/EPaperAssistant-phone-0.1.1-dev1.apk)
- [SHA-256 清单](https://github.com/ufolong-bot/software-releases/releases/download/epaper-android-v0.1.1-dev1/SHA256SUMS.txt)
- [第三方许可](https://github.com/ufolong-bot/software-releases/releases/download/epaper-android-v0.1.1-dev1/THIRD_PARTY_ANDROID.txt)
- [安装与连接指南](https://software.piano.com.cn/epaper-assistant/guide.html#android)
- [隐私说明](PRIVACY-ANDROID.md)

APK 为 86,705 字节，SHA-256：`8d1434c79a4a73df70e950a01bd02e10aeb272e24a3b5fc678cb5f8c02c61505`。versionCode 2，最低 API 26，目标 API 35。

本次改善设备切换后的旧操作失效、取消与资源清理、下载暂存、预览和文件路径校验；单个 PDF 上限 250 MiB。可发现设备，必要时手动输入地址；请先在系统 Wi-Fi 设置中连接网络。

已通过 Java 宿主测试 41 项断言、既有固定协议向量测试、完整 APK 构建及 v2/v3 签名验证。尚未进行 Android 手机、模拟器 UI 或真实配对/传输实测，不保证所有手机或电子纸型号兼容。建议先使用独立测试 PDF，取消或失败后刷新检查，不重复提交可能已执行的写入。

当前使用开发签名，不是应用市场正式版。正式版若更换签名，可能需要卸载重装、重新配对；卸载会移除应用私有设置及配对资料，请保留原始 PDF。安装时仅在需要时允许本次来源，不要关闭系统安全防护。

iOS 独立通过 App Store 提供。本次本地 iOS 优化尚未完成 Xcode 验证，不包含在当前商店版本中。
