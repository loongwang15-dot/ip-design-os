# Trigger / Invocation Rules

Version: 1.1.0
Status: LOCKED

## Mandatory Trigger
出现以下需求时调用本 Skill：
- 需要检索工伤预防行业知识
- 需要地区 / 民族文化 / 地标 / 建筑参考
- 需要职业、行业、风险、事故场景
- 需要 PPE / 安全装备
- 生产型 Skill 需要建立 Project Resource Pack
- 用户要求把新资料加入资源库
- 用户要求审核、更新、废弃资源

## Optional Trigger
普通视觉生产如果不涉及工伤预防、行业知识或地域文化，可不调用。

## Hard Rule
一旦生产 Skill 声明需要资源库，本 Skill 必须先完成 Resource Preflight。
