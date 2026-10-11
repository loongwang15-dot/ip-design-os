# Runtime Test Suite — IPOS-IPCHAR-001

Source: `ip-character-definition.SKILL.txt`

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
| IPOS-IPCHAR-001-SRC-001 | T-FF + applicable functional test | IP人物设定 Skill |
| IPOS-IPCHAR-001-SRC-002 | T-FF + applicable functional test | Character Definition & IP Highlight Design |
| IPOS-IPCHAR-001-SRC-003 | T-FF + applicable functional test | 0. Skill身份 |
| IPOS-IPCHAR-001-SRC-004 | T-FF + applicable functional test | 1. 核心原则 |
| IPOS-IPCHAR-001-SRC-005 | T-FF + applicable functional test | 2. 触发边界 |
| IPOS-IPCHAR-001-SRC-006 | T-FF + applicable functional test | 2.1 触发 |
| IPOS-IPCHAR-001-SRC-007 | T-FF + applicable functional test | 2.2 不触发 |
| IPOS-IPCHAR-001-SRC-008 | T-FF + applicable functional test | 3. 用户交互原则 |
| IPOS-IPCHAR-001-SRC-009 | T-FF + applicable functional test | 3.1 默认不询问 |
| IPOS-IPCHAR-001-SRC-010 | T-FF + applicable functional test | 3.2 允许询问的情况 |
| IPOS-IPCHAR-001-SRC-011 | T-FF + applicable functional test | A. 事实冲突 |
| IPOS-IPCHAR-001-SRC-012 | T-FF + applicable functional test | B. 关键事实缺失且无法合理推演 |
| IPOS-IPCHAR-001-SRC-013 | T-FF + applicable functional test | C. 用户明确要求人工决定 |
| IPOS-IPCHAR-001-SRC-014 | T-FF + applicable functional test | 4. 输入接口 |
| IPOS-IPCHAR-001-SRC-015 | T-FF + applicable functional test | 4.1 Master输入 |
| IPOS-IPCHAR-001-SRC-016 | T-FF + applicable functional test | 4.2 用户输入 |
| IPOS-IPCHAR-001-SRC-017 | T-FF + applicable functional test | 4.3 资产 |
| IPOS-IPCHAR-001-SRC-018 | T-FF + applicable functional test | 5. 事实与推演分离 |
| IPOS-IPCHAR-001-SRC-019 | T-FF + applicable functional test | 6. 固定执行流程 |
| IPOS-IPCHAR-001-SRC-020 | T-FF + applicable functional test | STEP 01｜读取上下文 |
| IPOS-IPCHAR-001-SRC-021 | T-FF + applicable functional test | STEP 02｜事实分析 |
| IPOS-IPCHAR-001-SRC-022 | T-FF + applicable functional test | STEP 03｜原始IP分析 |
| IPOS-IPCHAR-001-SRC-023 | T-FF + applicable functional test | 7. 人物身份推演 |
| IPOS-IPCHAR-001-SRC-024 | T-FF + applicable functional test | 8. 人物基础属性推演 |
| IPOS-IPCHAR-001-SRC-025 | T-FF + applicable functional test | 年龄规则 |
| IPOS-IPCHAR-001-SRC-026 | T-FF + applicable functional test | 9. 性格推演 |
| IPOS-IPCHAR-001-SRC-027 | T-FF + applicable functional test | 10. 视觉性格推演 |
| IPOS-IPCHAR-001-SRC-028 | T-FF + applicable functional test | 11. IP亮点设计 |
| IPOS-IPCHAR-001-SRC-029 | T-FF + applicable functional test | 11.1 定义 |
| IPOS-IPCHAR-001-SRC-030 | T-FF + applicable functional test | 11.2 亮点来源池 |
| IPOS-IPCHAR-001-SRC-031 | T-FF + applicable functional test | 11.3 候选亮点 |
| IPOS-IPCHAR-001-SRC-032 | T-FF + applicable functional test | 11.4 亮点评估 |
| IPOS-IPCHAR-001-SRC-033 | T-FF + applicable functional test | 12. 亮点视觉转译 |
| IPOS-IPCHAR-001-SRC-034 | T-FF + applicable functional test | 13. 亮点转译方式 |
| IPOS-IPCHAR-001-SRC-035 | T-FF + applicable functional test | 14. 亮点分级 |
| IPOS-IPCHAR-001-SRC-036 | T-FF + applicable functional test | CORE |
| IPOS-IPCHAR-001-SRC-037 | T-FF + applicable functional test | SUPPORT |
| IPOS-IPCHAR-001-SRC-038 | T-FF + applicable functional test | EXTENSION |
| IPOS-IPCHAR-001-SRC-039 | T-FF + applicable functional test | 15. 亮点数量 |
| IPOS-IPCHAR-001-SRC-040 | T-FF + applicable functional test | 16. 人物结构推演 |
| IPOS-IPCHAR-001-SRC-041 | T-FF + applicable functional test | 17. 核心记忆点 |
| IPOS-IPCHAR-001-SRC-042 | T-FF + applicable functional test | 18. 人物故事 |
| IPOS-IPCHAR-001-SRC-043 | T-FF + applicable functional test | 19. Character Spec |
| IPOS-IPCHAR-001-SRC-044 | T-FF + applicable functional test | 20. IP Highlight Spec |
| IPOS-IPCHAR-001-SRC-045 | T-FF + applicable functional test | 21. Character DNA |
| IPOS-IPCHAR-001-SRC-046 | T-FF + applicable functional test | 22. Character Lock |
| IPOS-IPCHAR-001-SRC-047 | T-FF + applicable functional test | HARD LOCK |
| IPOS-IPCHAR-001-SRC-048 | T-FF + applicable functional test | SOFT LOCK |
| IPOS-IPCHAR-001-SRC-049 | T-FF + applicable functional test | VARIABLE |
| IPOS-IPCHAR-001-SRC-050 | T-FF + applicable functional test | 23. 页面设计规范 |
| IPOS-IPCHAR-001-SRC-051 | T-FF + applicable functional test | 23.1 固定尺寸 |
| IPOS-IPCHAR-001-SRC-052 | T-FF + applicable functional test | 23.2 页面定位 |
| IPOS-IPCHAR-001-SRC-053 | T-FF + applicable functional test | 23.3 页面核心内容 |
| IPOS-IPCHAR-001-SRC-054 | T-FF + applicable functional test | 24. 页面信息密度 |
| IPOS-IPCHAR-001-SRC-055 | T-FF + applicable functional test | 25. 页面视觉层级 |
| IPOS-IPCHAR-001-SRC-056 | T-FF + applicable functional test | 26. 自动质量检查 |
| IPOS-IPCHAR-001-SRC-057 | T-FF + applicable functional test | Identity Check |
| IPOS-IPCHAR-001-SRC-058 | T-FF + applicable functional test | Character Check |
| IPOS-IPCHAR-001-SRC-059 | T-FF + applicable functional test | Highlight Check |
| IPOS-IPCHAR-001-SRC-060 | T-FF + applicable functional test | Visual Check |
| IPOS-IPCHAR-001-SRC-061 | T-FF + applicable functional test | Consistency Check |
| IPOS-IPCHAR-001-SRC-062 | T-FF + applicable functional test | Page Check |
| IPOS-IPCHAR-001-SRC-063 | T-FF + applicable functional test | 27. 冲突处理 |
| IPOS-IPCHAR-001-SRC-064 | T-FF + applicable functional test | 资料冲突 |
| IPOS-IPCHAR-001-SRC-065 | T-FF + applicable functional test | 设计判断不确定 |
| IPOS-IPCHAR-001-SRC-066 | T-FF + applicable functional test | 28. Runtime Observability |
