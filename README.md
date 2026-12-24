# Side B Essentials

Side B 0.7.2 起，Windows 安装包和便携播放器均不内嵌插件。首次运行在后台读取此清单，按固定提交号和 SHA-256 从 [Official](https://github.com/ZUENS2020/SideB-Official-Plugins) 获取基础插件。

| 插件 | 用途 |
| --- | --- |
| lyrics | 本地时间轴歌词 |
| translation | 双语歌词对齐 |
| javascript | 按需运行脚本，支持独立安装的在线歌词源 |

仅这三项随首次启动下载。网易云歌词与 LRCLIB 同步歌词在[插件市场](https://github.com/ZUENS2020/SideB-Plugins)分别安装、分别授权。使用 2.2.2 版在线歌词源时，请先将播放器和 JavaScript 引擎更新到 2.2.2 或更高版本。给已有原文补译还需启用网易云歌词和双语译文。

Side B 2.1 起从 [essentials-2.1.json](essentials-2.1.json) 获取支持会话复用的 JavaScript 引擎。2.0 系列仍读取 [essentials.json](essentials.json)，继续使用兼容的引擎。升级播放器会保留已安装的插件，可从插件市场更新。

清单变更需先在市场登记，使用 `python pin.py <市场完整提交号>` 选择三个已签名的 API 2 原生插件，再用 `python verify.py windows-x86_64` 核对来源与文件。NCM、FFmpeg、网易云歌词导入和 VST3 在市场按需安装。

## 许可

本仓库的原创代码采用 [GNU AGPL v3.0 only](https://github.com/ZUENS2020/SideB-Essentials/blob/main/LICENSE)。第三方组件、素材及索引指向的外部项目保留各自许可。
