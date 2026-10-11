# IP Design OS

IP设计能力、专业资源及Skill版本管理仓库。

## 当前归档版本

| Skill | 打包版本 | Master方法论 | 状态 | 固定标签 |
|---|---|---|---|---|
| IP Design OS一体化Skill（去案例版） | 0.1.1 | 2.3.0 | 候选版，生产运行UNVERIFIED | ip-design-os-unified-v0.1.1 |

- [Skill入口](versions/ip-design-os-unified/0.1.1/ip-design-os-unified/SKILL.md)
- [完整能力、架构与工作流程说明](versions/ip-design-os-unified/0.1.1/Skill完整说明.md)
- [SEH验证报告](versions/ip-design-os-unified/0.1.1/SEH验证报告.md)
- [综合分析](versions/ip-design-os-unified/0.1.1/全部文件综合分析.md)
- [需求追踪](versions/ip-design-os-unified/0.1.1/需求追踪.md)
- [GitHub导入与回滚说明](versions/ip-design-os-unified/0.1.1/GITHUB-IMPORT.md)
- [文件SHA-256清单](versions/ip-design-os-unified/0.1.1/repository-manifest.json)

本版采用24项静态＋7项按需GIF，共31项物料；GIF不默认产出。
§M仅保留通用条漫风格约束，角色锚点来自当前项目已确认资产。
文件结构及有限局部回归已通过，真实Profile调用、完整R00–R11/Watchdog、真实生成及目标应用运行尚未验证。

## 既有资料

- `doubao/`：仓库已有的豆包专业模块，作为原版本资料保留。
- [resources/](resources/README.md)：行业与PPE资源；当前批次待审核，不自动取得ACTIVE生产资格。

## 版本管理

每次交付使用`versions/<skill-id>/<version>/`独立保存，并记录CHANGELOG、来源、验证证据及校验清单。
固定标签指向该次归档提交；新变更采用新版本和新标签。
归档上传与目标应用安装分别记录，版本号不代表生产认证通过。
