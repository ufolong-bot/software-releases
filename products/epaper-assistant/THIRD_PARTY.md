# 第三方组件与对应源码

本页对应 Windows 0.9.0-rc3 的组件。Mac 版本请同时参阅其发布页随附的第三方许可和对应源码说明。

电子纸助手使用第三方组件；它们各自的版权和许可证继续适用。本仓库公开下载不表示电子纸助手的私有应用源码已开源。

## Qt / PySide6 / Shiboken6 6.12.0

本应用采用 LGPLv3 选项，动态链接原版共享库，未修改这些库。允许为调试这些库的修改而进行必要的逆向工程。许可证全文及构建环境的其他组件许可随发布页的 ThirdPartyNotices ZIP 提供；商业许可文本是上游包附带的另一许可选项，不表示使用者必须购买商业许可。

对应版本的完整上游源码及其许可：

- [PySide6 / Shiboken6 6.12.0 源码下载目录](https://download.qt.io/official_releases/QtForPython/pyside6/PySide6-6.12.0-src/)
- [Qt 6.12.0 完整源码下载目录](https://download.qt.io/official_releases/qt/6.12/6.12.0/single/)
- [Qt 6.12.0 分模块源码下载目录](https://download.qt.io/official_releases/qt/6.12/6.12.0/submodules/)
- [Qt for Python 许可说明](https://doc.qt.io/qtforpython-6/licenses.html)

如需使用修改过且接口兼容的 Qt/PySide6 共享库，请使用便携版：退出程序，备份解压目录，用兼容构建替换 `_internal/PySide6`、`_internal/shiboken6` 中对应 DLL/PYD，并保留插件/依赖的一致性，再启动程序。不要在程序运行时替换库。本应用不限制上述用途。单文件版会将运行库临时解包，便携版更适合库替换和调试。

## 其他组件

- dpt-rp1-py 0.1.21，MIT：[上游源码](https://github.com/janten/dpt-rp1-py/tree/9619cd0c5151ca791ec98f8049c7afe9ef70bfa3)。
- pySerial 3.5，BSD：[上游源码及许可](https://github.com/pyserial/pyserial/tree/v3.5)。
- Python 3.12.10，PSF：[对应源码](https://www.python.org/downloads/release/python-31210/)。
- PyInstaller 引导程序依其上游许可和引导程序例外分发；Requests、urllib3、certifi、idna、字符编码、加密及其他依赖的许可文本见 ThirdPartyNotices ZIP 和组件清单。

组件清单包含运行和构建依赖，不含设备文件、用户资料或凭据。若上游源码链接失效，请在本仓库 Issues 报告，便于维护相应源码入口。
