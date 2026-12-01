# State / Workflow Lock / Runtime Observability

Version: 1.1.0
Status: LOCKED

## Runtime States
IDLE
INITIALIZING
INPUT_CHECK
ANALYZING
RETRIEVING
REVIEW
PACK_BUILDING
PACK_LOCKED
HANDOFF
QA
OUTPUT
COMPLETED

## Exception States
WAITING_INPUT
NEEDS_HUMAN_REVIEW
BLOCKED
ERROR
NEEDS_REVISION

## Workflow Lock
任务进入某阶段后，该阶段锁定。
- 普通讨论：不改变阶段
- 局部修改：留在当前阶段并回到 REVIEW
- 影响资源选择：暂停生产，重新分析并更新 Pack
- 完全改变任务：创建新任务，保存当前状态
- 明确终止：结束任务并保留状态

## Runtime Must Expose
- current_phase
- current_status
- progress
- pack_id
- resource_count
- selected_resources
- excluded_resources
- lock_status
- source_conflicts
- human_review_required
- exceptions
- last_completed_phase

## Completion Gate
只有 Resource Pack 已锁定、交接完成、QA通过后，资源调用流程才可标记 COMPLETED。
