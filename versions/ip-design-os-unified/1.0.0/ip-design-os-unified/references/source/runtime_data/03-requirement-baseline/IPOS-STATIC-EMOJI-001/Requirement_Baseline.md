# Requirement Baseline — IPOS-STATIC-EMOJI-001

Canonical source: `Basic_IP_Expression_Sticker_Skill_v1.1.txt`

| Requirement ID | Priority | Requirement |
|---|---|---|
| REQ-COM-001 | CRITICAL | Identity / Scope |
| REQ-COM-002 | CRITICAL | Trigger Contract |
| REQ-COM-003 | CRITICAL | Anti-Trigger / Boundary |
| REQ-COM-004 | CRITICAL | Input Contract |
| REQ-COM-005 | CRITICAL | Dependency Contract |
| REQ-COM-006 | CRITICAL | Workflow |
| REQ-COM-007 | CRITICAL | State / Lock |
| REQ-COM-008 | CRITICAL | QA |
| REQ-COM-009 | IMPORTANT | Retry / Recovery |
| REQ-COM-010 | IMPORTANT | Human Review / User Decision |
| REQ-COM-011 | CRITICAL | Output Contract |
| REQ-COM-012 | CRITICAL | Stop Conditions |
| REQ-COM-013 | IMPORTANT | Runtime Observability |
| REQ-COM-014 | IMPORTANT | Version |
| REQ-COM-015 | IMPORTANT | Requirement Traceability |
| REQ-COM-016 | IMPORTANT | Assetization |
| IPOS-STATIC-EMOJI-001-SRC-001 | IMPORTANT | Basic IP Expression Sticker Skill |
| IPOS-STATIC-EMOJI-001-SRC-002 | IMPORTANT | 基础表情包设计 Skill |
| IPOS-STATIC-EMOJI-001-SRC-003 | IMPORTANT | Version: v1.1 |
| IPOS-STATIC-EMOJI-001-SRC-004 | IMPORTANT | Category: A｜Skill撰写与Skill工程 |
| IPOS-STATIC-EMOJI-001-SRC-005 | IMPORTANT | Type: IP Design OS 下游生产型子 Skill |
| IPOS-STATIC-EMOJI-001-SRC-006 | IMPORTANT | 0. Skill Identity |
| IPOS-STATIC-EMOJI-001-SRC-007 | IMPORTANT | 1. Purpose｜Skill目的 |
| IPOS-STATIC-EMOJI-001-SRC-008 | IMPORTANT | 2. Core Design Principles｜核心设计原则 |
| IPOS-STATIC-EMOJI-001-SRC-009 | IMPORTANT | 2.1 动作优先 |
| IPOS-STATIC-EMOJI-001-SRC-010 | IMPORTANT | 2.2 动态思维设计静态表情 |
| IPOS-STATIC-EMOJI-001-SRC-011 | IMPORTANT | 2.3 文字为辅 |
| IPOS-STATIC-EMOJI-001-SRC-012 | IMPORTANT | 2.4 专业字体设计 |
| IPOS-STATIC-EMOJI-001-SRC-013 | IMPORTANT | 2.5 IP DNA 优先 |
| IPOS-STATIC-EMOJI-001-SRC-014 | IMPORTANT | 2.6 系列化 |
| IPOS-STATIC-EMOJI-001-SRC-015 | IMPORTANT | 3. Trigger Boundary｜触发边界 |
| IPOS-STATIC-EMOJI-001-SRC-016 | IMPORTANT | 3.1 Trigger When |
| IPOS-STATIC-EMOJI-001-SRC-017 | IMPORTANT | 3.2 Do Not Trigger |
| IPOS-STATIC-EMOJI-001-SRC-018 | IMPORTANT | 4. Upstream Dependencies｜上游依赖 |
| IPOS-STATIC-EMOJI-001-SRC-019 | IMPORTANT | 5. Input Interface｜输入接口 |
| IPOS-STATIC-EMOJI-001-SRC-020 | IMPORTANT | 6. Default Expression Set｜默认8大基础表情 |
| IPOS-STATIC-EMOJI-001-SRC-021 | IMPORTANT | 7. Expression Unit｜标准表情单元 |
| IPOS-STATIC-EMOJI-001-SRC-022 | IMPORTANT | 8. Action Design Engine｜动作设计引擎 |
| IPOS-STATIC-EMOJI-001-SRC-023 | IMPORTANT | 9. Dynamic Thinking Interface｜动态接口 |
| IPOS-STATIC-EMOJI-001-SRC-024 | IMPORTANT | 10. Typography Design Module｜字体设计模块 |
| IPOS-STATIC-EMOJI-001-SRC-025 | IMPORTANT | 11. Typography DNA｜字体DNA |
| IPOS-STATIC-EMOJI-001-SRC-026 | IMPORTANT | 12. Typography Prompt Schema｜字体设计提示词结构 |
| IPOS-STATIC-EMOJI-001-SRC-027 | IMPORTANT | 13. Typography Placement｜文字构图 |
| IPOS-STATIC-EMOJI-001-SRC-028 | IMPORTANT | 14. Composition Engine｜构图引擎 |
| IPOS-STATIC-EMOJI-001-SRC-029 | IMPORTANT | 15. Visual Style Inheritance｜视觉风格继承 |
| IPOS-STATIC-EMOJI-001-SRC-030 | IMPORTANT | 16. Background Rules｜背景规则 |
| IPOS-STATIC-EMOJI-001-SRC-031 | IMPORTANT | 17. Prop Rules｜道具规则 |
| IPOS-STATIC-EMOJI-001-SRC-032 | IMPORTANT | 18. Generation Specification｜生成规格 |
| IPOS-STATIC-EMOJI-001-SRC-033 | IMPORTANT | 19. Workflow State Machine｜状态机 |
| IPOS-STATIC-EMOJI-001-SRC-034 | IMPORTANT | 20. Human Intervention Policy｜人工介入规则 |
| IPOS-STATIC-EMOJI-001-SRC-035 | IMPORTANT | 21. Item QA｜单张质检 |
| IPOS-STATIC-EMOJI-001-SRC-036 | IMPORTANT | IP Consistency |
| IPOS-STATIC-EMOJI-001-SRC-037 | IMPORTANT | Action Semantics |
| IPOS-STATIC-EMOJI-001-SRC-038 | IMPORTANT | Composition |
| IPOS-STATIC-EMOJI-001-SRC-039 | IMPORTANT | Output |
| IPOS-STATIC-EMOJI-001-SRC-040 | IMPORTANT | 22. Set QA｜整套质检 |
| IPOS-STATIC-EMOJI-001-SRC-041 | IMPORTANT | 23. Typography QA Interface｜字体QA接口 |
| IPOS-STATIC-EMOJI-001-SRC-042 | IMPORTANT | 24. Auto Repair｜自动修复 |
| IPOS-STATIC-EMOJI-001-SRC-043 | IMPORTANT | 25. Retry Limit｜自动修复上限 |
| IPOS-STATIC-EMOJI-001-SRC-044 | IMPORTANT | 26. Auto Release｜自动放行 |
| IPOS-STATIC-EMOJI-001-SRC-045 | IMPORTANT | 27. Output Interface｜输出接口 |
| IPOS-STATIC-EMOJI-001-SRC-046 | IMPORTANT | 28. Dynamic GIF Handoff｜动态表情接口 |
| IPOS-STATIC-EMOJI-001-SRC-047 | IMPORTANT | A. Static Key Pose |
| IPOS-STATIC-EMOJI-001-SRC-048 | IMPORTANT | B. Action Sequence |
| IPOS-STATIC-EMOJI-001-SRC-049 | IMPORTANT | 29. Workflow Lock｜工作流锁定 |
| IPOS-STATIC-EMOJI-001-SRC-050 | IMPORTANT | 30. Runtime Observability｜运行观测 |
| IPOS-STATIC-EMOJI-001-SRC-051 | IMPORTANT | 31. Prompt Assembly｜生成提示词组装原则 |
| IPOS-STATIC-EMOJI-001-SRC-052 | IMPORTANT | 32. Prompt Negative Constraints｜负向约束 |
| IPOS-STATIC-EMOJI-001-SRC-053 | IMPORTANT | 33. Default Prompt Logic｜默认生成逻辑 |
| IPOS-STATIC-EMOJI-001-SRC-054 | IMPORTANT | 34. Asset Versioning｜资产版本 |
| IPOS-STATIC-EMOJI-001-SRC-055 | IMPORTANT | 35. Completion Definition｜完成定义 |
| IPOS-STATIC-EMOJI-001-SRC-056 | IMPORTANT | 36. Skill Boundary Summary｜最终边界 |

> The source body remains the canonical rule set. Heading anchors are traceability anchors, not replacements for source semantics.
