# IP Design OS

IP设计能力、专业资源及Skill版本管理仓库。

## 版本索引

| 版本 | 归档 | 说明 |
|---|---|---|
| 2.0.0 | [Codex Image 当前版](versions/ip-design-os-unified/2.0.0/) | 静态生图和改图走 Codex 内置 Image。候选版，实际运行待验证。 |
| 1.0.0 | [视觉规范解绑过渡版](versions/ip-design-os-unified/1.0.0/) | 入口标记为 1.0.0，包内旧版本文件仍标记为 0.1.1。 |
| 0.1.1 | [原始一体化候选版](versions/ip-design-os-unified/0.1.1/) | 含原有 SEH 验证与回滚说明，固定标签为 [ip-design-os-unified-v0.1.1](https://github.com/loongwang15-dot/ip-design-os/tree/ip-design-os-unified-v0.1.1)。 |

统一索引见 [VERSION-INDEX.json](VERSION-INDEX.json)。恢复任一版本时，打开对应目录，使用其中的包与校验清单。

## 既有资料

- `doubao/`：仓库已有的豆包专业模块，作为原版本资料保留。
- [resources/](resources/README.md)：行业与PPE资源；当前批次待审核，不自动取得ACTIVE生产资格。

## 版本管理

每次交付使用`versions/<skill-id>/<version>/`独立保存，并记录CHANGELOG、来源、验证证据及校验清单。
使用版本目录和 Git 提交定位归档，已发布标签可用于恢复对应历史快照。
归档上传与目标应用安装分别记录，版本号不代表生产认证通过。
