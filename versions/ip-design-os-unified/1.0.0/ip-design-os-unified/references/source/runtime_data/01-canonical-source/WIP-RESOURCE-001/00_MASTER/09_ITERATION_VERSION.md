# Iteration / Version Management

Version: 1.1.0
Status: LOCKED

## Skill Lifecycle
IDEA
→ PROTOTYPE
→ TESTING
→ STABLE
→ PRODUCTION
→ OPTIMIZATION
→ DEPRECATED

## Current
Resource Library Skill: STABLE / V1.1.0

## Versioning
MAJOR：架构 / 核心协议变化
MINOR：新增能力、字段、资源类型
PATCH：错误修复、文字与规则澄清

## Change Rule
普通项目需求不能修改 Master 层。
Master 变更必须由用户明确提出。

每次变更记录：
change_id
reason
affected_files
old_version
new_version
impact
migration_note
