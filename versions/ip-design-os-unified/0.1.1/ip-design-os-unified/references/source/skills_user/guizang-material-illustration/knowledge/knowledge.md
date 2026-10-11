# Knowledge — 风格库与视觉要点

## 已锁定风格
- `guizang-3d-diorama`：3D 微缩模型 / 瑞士编辑风 / IKB 蓝（#002FA7）单点缀 / 米白底 / 黑墨线 / 哑光塑料质感。适用于 AI / 工作流 / 技术解释、手册主视觉、社交卡片中心图。
- 更多风格见 `references/style-library.md`（新增风格卡片须按 `references/visual-style-standardization.md` 六层 Style Profile 结构）。

## 核心约束
- 图内标签 2–5 字为佳，不超过 6 字；长解释放外层卡片 / 正文。
- 默认 16:9；无文字为默认（用户偏好），需要解释性标签时用短中文标签。
- 图表重画不换皮：只继承图表语义，不复刻原图排版。
- 禁止：装饰光斑、渐变光晕、logo / 水印、图内长文、假数据（数值 / 坐标 / 排名 / 单位不可编造）、参考拼贴。
- 人文类只做「意象 + 结构 + 标签」解释图，不伪造历史现场与真实人物照片。

## 模式判定
根据输入自动判定（文章 / 图表截图 / 数据 / 工作流 / 冷门概念需参考搜索），不向用户追问内部模式；仅关键信息缺失且明显影响结果时才问 1 个问题。

## SEH 部署信息
- skill_id: `skill.guizang-illustration.v1`
- version: 0.1.0
- 注册表：`seh-engineering/registry/registry.json`
