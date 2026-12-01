# Runtime Test Suite — IPOS-COMIC-001

Source: `Comic_Strip_Design_Workflow_Skill_v2.0.txt`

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
| IPOS-COMIC-001-SRC-001 | T-FF + applicable functional test | 条漫设计工作流 Skill v2.0 |
| IPOS-COMIC-001-SRC-002 | T-FF + applicable functional test | Comic Strip Design Workflow |
| IPOS-COMIC-001-SRC-003 | T-FF + applicable functional test | 1. IDENTITY |
| IPOS-COMIC-001-SRC-004 | T-FF + applicable functional test | 2. SCOPE |
| IPOS-COMIC-001-SRC-005 | T-FF + applicable functional test | 2.1 负责 |
| IPOS-COMIC-001-SRC-006 | T-FF + applicable functional test | 2.2 不负责 |
| IPOS-COMIC-001-SRC-007 | T-FF + applicable functional test | 3. TRIGGER |
| IPOS-COMIC-001-SRC-008 | T-FF + applicable functional test | 4. INPUT CONTRACT |
| IPOS-COMIC-001-SRC-009 | T-FF + applicable functional test | 5. OUTPUT CONTRACT |
| IPOS-COMIC-001-SRC-010 | T-FF + applicable functional test | 6. GLOBAL RULES |
| IPOS-COMIC-001-SRC-011 | T-FF + applicable functional test | 6.1 IP Style Inheritance |
| IPOS-COMIC-001-SRC-012 | T-FF + applicable functional test | 6.2 Action First |
| IPOS-COMIC-001-SRC-013 | T-FF + applicable functional test | 6.3 Story Before Image |
| IPOS-COMIC-001-SRC-014 | T-FF + applicable functional test | 6.4 Scene Reuse First |
| IPOS-COMIC-001-SRC-015 | T-FF + applicable functional test | 6.5 Professional Knowledge Lock |
| IPOS-COMIC-001-SRC-016 | T-FF + applicable functional test | 7. STATE MACHINE |
| IPOS-COMIC-001-SRC-017 | T-FF + applicable functional test | 8. WORKFLOW LOCK |
| IPOS-COMIC-001-SRC-018 | T-FF + applicable functional test | 9. RUNTIME OBSERVABILITY |
| IPOS-COMIC-001-SRC-019 | T-FF + applicable functional test | 10. PHASE 01 — INPUT CHECK |
| IPOS-COMIC-001-SRC-020 | T-FF + applicable functional test | 11. PHASE 02 — CONTEXT LOADING |
| IPOS-COMIC-001-SRC-021 | T-FF + applicable functional test | IP Context |
| IPOS-COMIC-001-SRC-022 | T-FF + applicable functional test | Asset Context |
| IPOS-COMIC-001-SRC-023 | T-FF + applicable functional test | Knowledge Context |
| IPOS-COMIC-001-SRC-024 | T-FF + applicable functional test | 12. PHASE 03 — SCRIPT ANALYSIS |
| IPOS-COMIC-001-SRC-025 | T-FF + applicable functional test | 13. PHASE 04 — STORY NODE |
| IPOS-COMIC-001-SRC-026 | T-FF + applicable functional test | 14. PHASE 05 — SHOT INTENT |
| IPOS-COMIC-001-SRC-027 | T-FF + applicable functional test | 15. PHASE 06 — SCENE ROUTING |
| IPOS-COMIC-001-SRC-028 | T-FF + applicable functional test | Priority 01 |
| IPOS-COMIC-001-SRC-029 | T-FF + applicable functional test | Priority 02 |
| IPOS-COMIC-001-SRC-030 | T-FF + applicable functional test | Priority 03 |
| IPOS-COMIC-001-SRC-031 | T-FF + applicable functional test | Priority 04 |
| IPOS-COMIC-001-SRC-032 | T-FF + applicable functional test | 16. SCENE LOCK |
| IPOS-COMIC-001-SRC-033 | T-FF + applicable functional test | 17. PHASE 07 — VISUAL FOCUS |
| IPOS-COMIC-001-SRC-034 | T-FF + applicable functional test | A — Narrative Focus |
| IPOS-COMIC-001-SRC-035 | T-FF + applicable functional test | B — Supporting Area |
| IPOS-COMIC-001-SRC-036 | T-FF + applicable functional test | C — Environmental Area |
| IPOS-COMIC-001-SRC-037 | T-FF + applicable functional test | 18. SCENE COMPLEXITY CONTROL |
| IPOS-COMIC-001-SRC-038 | T-FF + applicable functional test | 19. PHASE 08 — STORYBOARD |
| IPOS-COMIC-001-SRC-039 | T-FF + applicable functional test | 20. CAMERA PLANNING |
| IPOS-COMIC-001-SRC-040 | T-FF + applicable functional test | 21. PHASE 09 — CHARACTER / SCENE LOCK |
| IPOS-COMIC-001-SRC-041 | T-FF + applicable functional test | 22. PHASE 10 — ACTION |
| IPOS-COMIC-001-SRC-042 | T-FF + applicable functional test | 23. PHASE 10 — DIALOGUE |
| IPOS-COMIC-001-SRC-043 | T-FF + applicable functional test | 24. PHASE 11 — PANEL GENERATION |
| IPOS-COMIC-001-SRC-044 | T-FF + applicable functional test | 25. PANEL STATE |
| IPOS-COMIC-001-SRC-045 | T-FF + applicable functional test | 26. PHASE 12 — CONTENT QA |
| IPOS-COMIC-001-SRC-046 | T-FF + applicable functional test | 27. PHASE 12 — VISUAL QA |
| IPOS-COMIC-001-SRC-047 | T-FF + applicable functional test | 28. PHASE 12 — CONTINUITY QA |
| IPOS-COMIC-001-SRC-048 | T-FF + applicable functional test | 29. PHASE 13 — COMIC ASSEMBLY |
| IPOS-COMIC-001-SRC-049 | T-FF + applicable functional test | 30. PHASE 14 — FINAL QA |
| IPOS-COMIC-001-SRC-050 | T-FF + applicable functional test | 31. RETRY RULE |
| IPOS-COMIC-001-SRC-051 | T-FF + applicable functional test | 32. HUMAN REVIEW |
| IPOS-COMIC-001-SRC-052 | T-FF + applicable functional test | 33. STOP CONDITIONS |
| IPOS-COMIC-001-SRC-053 | T-FF + applicable functional test | 34. ASSETIZATION |
| IPOS-COMIC-001-SRC-054 | T-FF + applicable functional test | Scene |
| IPOS-COMIC-001-SRC-055 | T-FF + applicable functional test | Character |
| IPOS-COMIC-001-SRC-056 | T-FF + applicable functional test | Object |
| IPOS-COMIC-001-SRC-057 | T-FF + applicable functional test | Shot |
| IPOS-COMIC-001-SRC-058 | T-FF + applicable functional test | 35. RESOURCE LIBRARY RELATION |
| IPOS-COMIC-001-SRC-059 | T-FF + applicable functional test | 36. VISUAL DESIGN SYSTEM INTERFACE |
| IPOS-COMIC-001-SRC-060 | T-FF + applicable functional test | 37. EXECUTION LOGIC |
