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
