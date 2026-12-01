# Master Skill｜工伤预防资源库

Version: 1.1.0
Status: LOCKED

## Role
本 Master Skill 负责资源库的识别、调度、检索、Pack构建、锁定、运行监控与QA路由。

## Does Not Produce
不直接生成最终海报、条漫、IP或插画。

## Master Workflow
1. Identify Trigger
2. Load Master Rules
3. Validate Input
4. Parse Requirements
5. Retrieve Resources
6. Filter / Score / Conflict Check
7. Build Project Resource Pack
8. Human Review when required
9. PACK_LOCKED
10. Handoff to Production Skill
11. Monitor Runtime
12. Return provenance + QA result

## Routing
Knowledge Request → Resource Retrieval
New Resource → Ingestion Workflow
Production Request → Project Resource Pack
Revision → Current Phase Revision
Rule Change → Master Rule Change Workflow
