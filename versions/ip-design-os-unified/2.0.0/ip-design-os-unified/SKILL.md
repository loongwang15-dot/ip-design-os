---
name: ip-design-os-unified
description: 在 Codex 中制作或延展 IP 角色、三视图、职业形象、表情、海报、条漫与文创。静态生成和改图默认用内置 Image，保留角色一致性与物料检查。支持单项制作与明确请求的整套静态延展，也处理用户明确提出的动态任务。讨论和评审只做分析。
metadata:
  version: 2.0.0
  methodology_version: 2.3.0
  status: candidate-runtime-unverified
---

# IP Design OS · Codex 版 v2.0.0

- 先判断用户要讨论、审图、生成、改图，还是明确要求整套。单项任务做所需物料，整套静态任务才读[物料矩阵](references/material-matrix.json)和整套合同。动态只在用户明确提出时走对应规程。
- 先读[总控规范](references/current-master.md)和[专业规程索引](references/active-capabilities.md)的相关条目。当前任务要求优先于默认设定。角色身份、已确认资产、物料规格与必要事实是生产依据。画风来自用户要求和参考图，构图与表达随任务确定。
- 静态位图生成或改图走[Codex Image 执行规则](references/codex-image.md)，直接调用当前会话内置 Image。只准备当前任务所需的提示词、锁定参考和输出要求。单项不需要注册、发布或建项目台账。
- 检查实际返回的图像，核对角色、文字、结构、尺寸和内容，按问题局部修订。交付实际图像或用户要求的中间件，清楚区分预览与已保存资产。
- [运行合同](workflow/contract.md)区分单项与整套的完成条件。[版本适配](references/version-adapter.md)限定历史材料的用途。旧视觉设计规范、统一风格预设及其提示词与裁决接口已退出。
