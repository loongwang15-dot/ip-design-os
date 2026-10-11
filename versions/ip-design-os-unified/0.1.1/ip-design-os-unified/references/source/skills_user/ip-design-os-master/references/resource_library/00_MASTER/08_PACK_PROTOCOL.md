# Project Resource Pack Protocol

Version: 1.1.0
Status: LOCKED

## Purpose
将资源库中的长期资源转换为某一个具体项目的、有限且可锁定的资源集合。

## Build Logic
Project Requirement
→ Keyword / Constraint Extraction
→ Resource Retrieval
→ Relevance Scoring
→ Conflict Detection
→ Human Review
→ Pack Build
→ PACK_LOCKED
→ Production Handoff

## Default Retrieval
默认只使用 ACTIVE。
APPROVED 可作为人工确认后的 REVIEW_RESOURCE。
DRAFT / DEPRECATED / ARCHIVE 不得默认进入 Pack。

## Pack Fields
pack_id
project_id
requirements
selected_resources
excluded_resources
retrieval_reason
source_conflicts
human_review
lock_status
version
created_at

## Lock Rule
PACK_LOCKED 后：
- 不得静默替换
- 不得增加关键文化 / 安全资源
- 不得改变核心资源解释

如需变更：
UNLOCK
→ CHANGE
→ REVIEW
→ RELOCK

## Handoff
Pack锁定后，将“资源事实”和“视觉执行要求”分开传给 Production Skill。
