# Side B Essentials

面向全新安装的离线基础合集。安装后即可使用本地歌词与翻译，扩展脚本按需启动。基础合集不包含在线服务。

| 插件 | 用途 |
| --- | --- |
| lyrics | 本地时间轴歌词 |
| translation | 本地双语歌词对齐 |
| javascript | 按需运行 JavaScript 扩展 |

[合集锁文件](essentials.json) · [市场索引](https://github.com/ZUENS2020/SideB-Plugins) · [插件发行仓库](https://github.com/ZUENS2020/SideB-Official-Plugins)

## 构建流程

锁文件固定市场快照以及每个平台的三个插件，包含作者仓库、完整提交、路径、版本、构建号和 SHA-256。Windows x64、Linux x64、macOS Intel 与 Apple Silicon 分开校验。

CI 对照固定的市场索引，逐项验证下载和包内文件后生成各平台的基础包。更新时先发布作者仓库，再将新构建登记到市场，最后修改本仓库的快照和锁文件。播放器构建还需显式更新所引用的合集提交与锁文件摘要。已有用户的禁用或移除选择应当保留。

NCM、FFmpeg、在线歌词和 VST3 等插件可从市场另行安装。
