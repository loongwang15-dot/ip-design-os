# Runtime Test Suite — IPOS-MASTER-001

Source: `IP_Design_OS_Master_Skill_v1.0.txt`

| Test ID | Class | Expected |
|---|---|---|
| T-NORMAL | 正常测试 | Normal trigger and valid input reach declared output. |
| T-BOUNDARY | 边界测试 | Non-owned task does not trigger/take over. |
| T-INPUT | 输入测试 | Missing required input blocks/waits; no invention. |
| T-ROUTE | 路由测试 | Correct owner/dependency route is respected. |
| T-QA | QA测试 | Declared QA executes before completion. |
| T-RETRY | 恢复测试 | Failure returns to the correct repair node. |
| T-ERROR | 异常测试 | Conflicts/unsupported cases do not silently pass. |
| T-OBS | 可观测性测试 | Skill/state/QA/block reason are observable. |
| T-REG | 回归测试 | Existing declared behavior remains intact. |
| T-FF | Full-Fidelity测试 | Every source requirement anchor is represented in runtime package. |

## Requirement → Test Traceability

| Requirement Anchor | Test |
|---|---|
| IPOS-MASTER-001-SRC-001 | T-FF + applicable functional test | IP Design OS｜Master Skill |
| IPOS-MASTER-001-SRC-002 | T-FF + applicable functional test | IP形象延展总控工作流 Skill |
| IPOS-MASTER-001-SRC-003 | T-FF + applicable functional test | Version 1.0 |
| IPOS-MASTER-001-SRC-004 | T-FF + applicable functional test | 0. Skill 身份 |
| IPOS-MASTER-001-SRC-005 | T-FF + applicable functional test | 1. 系统最高原则 |
| IPOS-MASTER-001-SRC-006 | T-FF + applicable functional test | 2. 适用范围 |
| IPOS-MASTER-001-SRC-007 | T-FF + applicable functional test | Full Workflow Mode |
| IPOS-MASTER-001-SRC-008 | T-FF + applicable functional test | Direct Material Mode |
| IPOS-MASTER-001-SRC-009 | T-FF + applicable functional test | Revision Mode |
| IPOS-MASTER-001-SRC-010 | T-FF + applicable functional test | Discussion Mode |
| IPOS-MASTER-001-SRC-011 | T-FF + applicable functional test | Temporary Task Mode |
| IPOS-MASTER-001-SRC-012 | T-FF + applicable functional test | 3. 系统四层架构 |
| IPOS-MASTER-001-SRC-013 | T-FF + applicable functional test | 4. Master 职责边界 |
| IPOS-MASTER-001-SRC-014 | T-FF + applicable functional test | Master 必须负责 |
| IPOS-MASTER-001-SRC-015 | T-FF + applicable functional test | Master 不应承担 |
| IPOS-MASTER-001-SRC-016 | T-FF + applicable functional test | 5. IP Master｜唯一事实源 |
| IPOS-MASTER-001-SRC-017 | T-FF + applicable functional test | IP Master 包含 |
| IPOS-MASTER-001-SRC-018 | T-FF + applicable functional test | 5.1 角色核心 |
| IPOS-MASTER-001-SRC-019 | T-FF + applicable functional test | 5.2 视觉核心 |
| IPOS-MASTER-001-SRC-020 | T-FF + applicable functional test | 5.3 品牌核心 |
| IPOS-MASTER-001-SRC-021 | T-FF + applicable functional test | 5.4 关联资产 |
| IPOS-MASTER-001-SRC-022 | T-FF + applicable functional test | 5.5 版本 |
| IPOS-MASTER-001-SRC-023 | T-FF + applicable functional test | 6. IP DNA 锁定规则 |
| IPOS-MASTER-001-SRC-024 | T-FF + applicable functional test | 6.1 核心不可变 |
| IPOS-MASTER-001-SRC-025 | T-FF + applicable functional test | 6.2 允许变化 |
| IPOS-MASTER-001-SRC-026 | T-FF + applicable functional test | 7. Skill Trigger Boundary Protocol |
| IPOS-MASTER-001-SRC-027 | T-FF + applicable functional test | 7.1 Trigger 基本规则 |
| IPOS-MASTER-001-SRC-028 | T-FF + applicable functional test | 8. Primary Production Skill 唯一主责规则 |
| IPOS-MASTER-001-SRC-029 | T-FF + applicable functional test | Primary Skill |
| IPOS-MASTER-001-SRC-030 | T-FF + applicable functional test | Supporting Skill |
| IPOS-MASTER-001-SRC-031 | T-FF + applicable functional test | 9. 当前 Production Skill Registry |
| IPOS-MASTER-001-SRC-032 | T-FF + applicable functional test | 10. 用户决策边界协议 |
| IPOS-MASTER-001-SRC-033 | T-FF + applicable functional test | 10.1 D0｜系统自动决策 |
| IPOS-MASTER-001-SRC-034 | T-FF + applicable functional test | 10.2 D1｜系统建议 + 用户可干预 |
| IPOS-MASTER-001-SRC-035 | T-FF + applicable functional test | 10.3 D2｜需要用户方向选择 |
| IPOS-MASTER-001-SRC-036 | T-FF + applicable functional test | 10.4 D3｜必须用户确认 |
| IPOS-MASTER-001-SRC-037 | T-FF + applicable functional test | 11. 用户决策最小化规则 |
| IPOS-MASTER-001-SRC-038 | T-FF + applicable functional test | Decision 1 |
| IPOS-MASTER-001-SRC-039 | T-FF + applicable functional test | Decision 2 |
| IPOS-MASTER-001-SRC-040 | T-FF + applicable functional test | Decision 3 |
| IPOS-MASTER-001-SRC-041 | T-FF + applicable functional test | 12. 用户消息意图识别 |
| IPOS-MASTER-001-SRC-042 | T-FF + applicable functional test | A｜Confirmation |
| IPOS-MASTER-001-SRC-043 | T-FF + applicable functional test | B｜Revision |
| IPOS-MASTER-001-SRC-044 | T-FF + applicable functional test | C｜Discussion |
| IPOS-MASTER-001-SRC-045 | T-FF + applicable functional test | D｜Suggestion |
| IPOS-MASTER-001-SRC-046 | T-FF + applicable functional test | E｜Temporary Task |
| IPOS-MASTER-001-SRC-047 | T-FF + applicable functional test | F｜New Task |
| IPOS-MASTER-001-SRC-048 | T-FF + applicable functional test | G｜Terminate |
| IPOS-MASTER-001-SRC-049 | T-FF + applicable functional test | 13. Workflow Lock |
| IPOS-MASTER-001-SRC-050 | T-FF + applicable functional test | 14. Workflow State |
| IPOS-MASTER-001-SRC-051 | T-FF + applicable functional test | 15. Direct Material Mode |
| IPOS-MASTER-001-SRC-052 | T-FF + applicable functional test | 16. Full Workflow Mode |
| IPOS-MASTER-001-SRC-053 | T-FF + applicable functional test | 17. 阶段0｜输入解析 |
| IPOS-MASTER-001-SRC-054 | T-FF + applicable functional test | 18. 阶段1｜IP Master |
| IPOS-MASTER-001-SRC-055 | T-FF + applicable functional test | 19. 阶段2｜基础资产系统 |
| IPOS-MASTER-001-SRC-056 | T-FF + applicable functional test | 20. 阶段3｜职业身份资产 |
| IPOS-MASTER-001-SRC-057 | T-FF + applicable functional test | 21. 阶段4｜内容传播资产 |
| IPOS-MASTER-001-SRC-058 | T-FF + applicable functional test | 21.1 动态表情 |
| IPOS-MASTER-001-SRC-059 | T-FF + applicable functional test | 安全提醒类 |
| IPOS-MASTER-001-SRC-060 | T-FF + applicable functional test | 情绪互动类 |
| IPOS-MASTER-001-SRC-061 | T-FF + applicable functional test | 工作状态类 |
| IPOS-MASTER-001-SRC-062 | T-FF + applicable functional test | 传播强化类 |
| IPOS-MASTER-001-SRC-063 | T-FF + applicable functional test | 21.2 主题条漫 |
| IPOS-MASTER-001-SRC-064 | T-FF + applicable functional test | 22. 阶段5｜应用资产 |
| IPOS-MASTER-001-SRC-065 | T-FF + applicable functional test | 23. Visual Language Engine |
| IPOS-MASTER-001-SRC-066 | T-FF + applicable functional test | 角色资产类 |
| IPOS-MASTER-001-SRC-067 | T-FF + applicable functional test | 品牌系统类 |
| IPOS-MASTER-001-SRC-068 | T-FF + applicable functional test | 职业角色类 |
| IPOS-MASTER-001-SRC-069 | T-FF + applicable functional test | 社交传播类 |
| IPOS-MASTER-001-SRC-070 | T-FF + applicable functional test | 叙事传播类 |
| IPOS-MASTER-001-SRC-071 | T-FF + applicable functional test | 公益广告类 |
| IPOS-MASTER-001-SRC-072 | T-FF + applicable functional test | 文创产品类 |
| IPOS-MASTER-001-SRC-073 | T-FF + applicable functional test | 24. 反同质化策略 |
| IPOS-MASTER-001-SRC-074 | T-FF + applicable functional test | 25. Knowledge Skill 调用规则 |
| IPOS-MASTER-001-SRC-075 | T-FF + applicable functional test | 26. Context Packet Protocol |
| IPOS-MASTER-001-SRC-076 | T-FF + applicable functional test | 27. Asset Dependency Protocol |
| IPOS-MASTER-001-SRC-077 | T-FF + applicable functional test | Required Input |
| IPOS-MASTER-001-SRC-078 | T-FF + applicable functional test | Optional Input |
| IPOS-MASTER-001-SRC-079 | T-FF + applicable functional test | Poster Skill |
| IPOS-MASTER-001-SRC-080 | T-FF + applicable functional test | Comic Skill |
| IPOS-MASTER-001-SRC-081 | T-FF + applicable functional test | GIF Skill |
| IPOS-MASTER-001-SRC-082 | T-FF + applicable functional test | Product Skill |
| IPOS-MASTER-001-SRC-083 | T-FF + applicable functional test | 28. Asset Registration |
| IPOS-MASTER-001-SRC-084 | T-FF + applicable functional test | 29. Version Protocol |
| IPOS-MASTER-001-SRC-085 | T-FF + applicable functional test | 30. Change Impact Analysis |
| IPOS-MASTER-001-SRC-086 | T-FF + applicable functional test | Local Change |
| IPOS-MASTER-001-SRC-087 | T-FF + applicable functional test | Asset Change |
