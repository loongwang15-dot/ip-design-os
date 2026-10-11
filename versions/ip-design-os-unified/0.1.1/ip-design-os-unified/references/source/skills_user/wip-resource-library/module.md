---
name: wip-resource-library
description: "工伤预防资源库 Skill（Knowledge / Resource Governance Skill，V1.1.0，LOCKED）。当需要检索工伤预防行业知识、地区/民族文化/地标/建筑参考、职业/行业/风险/事故场景、PPE 安全装备，或生产型 Skill（IP、条漫、海报、插画、长图、汇报、文创）需要建立 Project Resource Pack、新增资料入库、审核/更新/废弃资源时调用。负责资源检索、来源/可信度/可溯源性管理、Pack 构建与锁定、QA 路由；不直接完成视觉生产，不替代官方安全规范与专业安全判断。高风险安全/文化事实须提高人工审核级别，AI 不得猜测事实。"
---

# 工伤预防资源库 Skill｜规范版 V1.1.0


---

## 文件：README.md

# 工伤预防资源库 Skill｜规范版 V1.1.0

本版本不是单纯的“素材文件夹”，而是一个可被生产 Skill 调用的 Knowledge / Resource Governance Skill。

核心链路：

需求
→ Skill Trigger
→ Requirement Analysis
→ Resource Retrieval
→ QA / Conflict Check
→ Project Resource Pack
→ PACK LOCK
→ Production Skill
→ Runtime Observability
→ QA / Provenance

## 当前结构

00_MASTER：Skill规则与协议
01_DATA：正式资源数据
02_PROJECT_PACK：项目级临时资源包
03_RUNTIME：运行状态与日志
04_QA：审核记录

## 架构原则

1. Master Rule 与 Data 分离
2. Resource 与 Project Pack 分离
3. Archive 是状态，不是资源类型
4. Production Skill 不直接读取整个资源库
5. 生产前必须形成并锁定 Project Resource Pack
6. 高风险安全 / 文化事实必须提高人工审核级别
7. AI不得猜测事实、越权升级状态或修改Master规则

---

## 文件：00_MASTER/00_SKILL_IDENTITY.md

# 工伤预防资源库 Skill｜Identity

Version: 1.1.0
Status: LOCKED
Skill Type: Knowledge / Resource Governance Skill
System: Personal AI Design OS
Role: 工伤预防行业资源中枢

## 1. Purpose
为 IP、条漫、海报、插画、长图、汇报、文创等生产型 Skill 提供统一、可追溯、可审核、可锁定的工伤预防行业资源。

## 2. Core Responsibility
- 管理行业知识与视觉资源
- 管理地域、行业、职业、风险、场景、PPE、文化资源
- 为生产 Skill 构建 Project Resource Pack
- 在生产前完成资源审核与锁定
- 提供来源、可信度、可溯源信息
- 为后续数据库 / 软件化迁移提供结构化数据

## 3. Non-Responsibility
本 Skill 不直接完成海报、条漫、IP、GIF等视觉生产。
本 Skill 不替代官方安全规范、法律法规或专业安全判断。

## 4. Authority
Master Rule > Resource Schema > Source / Tag / QA Rule > Project Resource Pack > Production Skill > Generation Model

---

## 文件：00_MASTER/01_SKILL_TRIGGER.md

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

---

## 文件：00_MASTER/02_INPUT_SCHEMA.md

# Input Schema

Version: 1.1.0
Status: LOCKED

## Required Project Input
至少获得：
- task
- usage

## Optional / Extractable Input
- region
- industry
- occupation
- risk
- scene
- ppe
- culture
- theme
- style
- output_format
- existing_reference
- user_uploaded_material

## Resource Input
新资源至少需要：
- resource_content
- intended_usage

其余字段由 Skill 提取、补全或标记 UNKNOWN，不得猜测事实。

---

## 文件：00_MASTER/03_WORKFLOW.md

# Workflow

Version: 1.1.0
Status: LOCKED

## Workflow Chain
IDLE
→ INITIALIZING
→ INPUT_CHECK
→ REQUIREMENT_ANALYSIS
→ RESOURCE_RETRIEVAL
→ RELEVANCE_FILTER
→ RESOURCE_REVIEW
→ PACK_BUILDING
→ PACK_LOCKED
→ HANDOFF
→ COMPLETED

## New Resource Ingestion
IDLE
→ INPUT_CHECK
→ CLASSIFY
→ SOURCE_CHECK
→ DUPLICATE_CHECK
→ DRAFT
→ REVIEW
→ QA
→ APPROVED
→ USAGE_TEST
→ ACTIVE

## Revision
ACTIVE
→ CHANGE_REQUEST
→ NEW_VERSION
→ REVIEW
→ QA
→ ACTIVE

## Deprecation
ACTIVE
→ DEPRECATED
→ ARCHIVE

## Rule
未达到当前阶段完成条件，不得进入下一阶段。

---

## 文件：00_MASTER/04_STATE_LOCK_RUNTIME.md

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

---

## 文件：00_MASTER/05_RESOURCE_SCHEMA.md

# Resource Schema

Version: 1.1.0
Status: LOCKED

## Core Object
resource_id
name
resource_type
subtype
description
source_type
source
source_date
confidence
traceability
status
version
created_at
updated_at
tags
usage
relations
notes
change_log

## Resource Types
REGION
INDUSTRY
OCCUPATION
RISK
SCENE
PPE
CULTURE
VISUAL_ASSET

## Important Distinction
PROJECT_RESOURCE_PACK 是运行时 Project Artifact，不属于永久 Resource Type。
ARCHIVE 是生命周期状态，不属于 Resource Type。

## Status
DRAFT → REVIEW → APPROVED → ACTIVE → DEPRECATED → ARCHIVE

## Confidence
HIGH / MEDIUM / LOW

## Traceability
HIGH / MEDIUM / LOW

---

## 文件：00_MASTER/06_NAMING_TAG_SOURCE.md

# Naming / Tag / Source Rules

Version: 1.1.0
Status: LOCKED

## Resource ID
REG-SC-LS-001
IND-CONSTRUCTION-001
OCC-ELECTRICIAN-001
RISK-FALL-001
SCENE-SCAFFOLD-001
PPE-SAFETY-BELT-001
CULT-SC-LS-CLOTHING-001
ASSET-CONSTRUCTION-001

## File Name
[ResourceID]_[ShortName]_[Version]

禁止：final / new / latest / 最终版 / 新版

## Controlled Tags
REGION / INDUSTRY / OCCUPATION / RISK / SCENE / PPE / CULTURE / STYLE / USAGE / SOURCE

AI可推荐标签，但核心标签必须来自受控词表。
未知标签进入 TAG_REVIEW，不得静默新增。

## Source Types
OFFICIAL
USER_PROVIDED
PROJECT
PUBLIC_RELIABLE
INTERNAL
AI_GENERATED
UNKNOWN

## Source Priority
OFFICIAL
> USER_PROVIDED / PROJECT
> PUBLIC_RELIABLE
> INTERNAL
> AI_GENERATED
> UNKNOWN

来源优先级不是事实正确性的绝对替代；冲突时进入 SOURCE_CONFLICT。

---

## 文件：00_MASTER/07_QA_RULE.md

# QA Rule

Version: 1.1.0
Status: LOCKED

## QA Layers
1. Structure QA
2. Content QA
3. Source QA
4. Traceability QA
5. Visual QA
6. Production Usage QA

## Safety / Cultural High-Risk Gate
涉及以下内容时必须提高审核级别：
- 安全规范
- PPE正确使用
- 法律法规 / 标准
- 民族文化事实
- 地域文化身份
- 事故原因与防护结论

## Resource Grade
A：可直接生产
B：可生产，但需明确限制
C：仅参考
D：禁止使用

## ACTIVE Gate
必须通过：
Structure + Content + Source + Traceability
并完成 Usage Test。

## AI Limits
AI可以：
- 检索
- 分类
- 建议
- 标记冲突
- 执行QA

AI不得：
- 把未知事实猜成事实
- 将LOW升级为HIGH
- 自行修改Master Rule
- 自行将DRAFT升级为ACTIVE
- 静默覆盖已批准资源

---

## 文件：00_MASTER/08_PACK_PROTOCOL.md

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

---

## 文件：00_MASTER/09_ITERATION_VERSION.md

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

---

## 文件：00_MASTER/10_MASTER_SKILL.md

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
