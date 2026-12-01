---
name: ip-poster-design-skill
description: "IP 提案海报设计 Skill（IP Poster Design Skill v1.0）：基于已锁定的 IP 资产与职业服装资产，生成提案级 IP 应用海报，展示 IP 视觉价值、职业身份、场景适应性与系列设计能力。属于 IP Design OS 延展工作流。不是最终行业宣传海报生成器。触发：IP 提案海报、应用海报、系列海报、场景海报、IP+职业服装海报、已有 IP 的视觉展示海报。禁止作为主 Skill 处理：IP 创建、IP 重设计、角色三视图、职业服装设计、表情设计、条漫设计、行业最终宣传海报、纯排版设计、文字修正任务。"
type: Production Skill
version: v1.0
---

# IP Poster Design Skill v1.0

## Skill Identity

**Skill Name:** IP Poster Design Skill\
**File:** SKILL.md\
**Purpose:** Generate IP proposal posters based on locked IP assets and
professional clothing extension assets.

This Skill belongs to the IP Design OS extension workflow.

Core positioning:

> Create proposal-level IP application posters that demonstrate IP
> visual value, occupational identity, scenario adaptability, and series
> design capability.

This Skill is NOT a final industry communication poster generator.

------------------------------------------------------------------------

# Trigger Rules

Activate when users request:

-   IP proposal posters
-   IP application posters
-   IP series posters
-   IP scenario posters
-   IP + professional clothing posters
-   visual presentation posters for an existing IP

------------------------------------------------------------------------

# Non Trigger Rules

Do not execute as primary Skill for:

-   IP character creation
-   IP redesign
-   character turnaround sheets
-   professional clothing design
-   emoji design
-   comic design
-   industry-specific final publicity posters
-   typography-only design
-   text correction tasks

These must route to their corresponding Skills.

------------------------------------------------------------------------

# Input Interface

Required:

-   IP identity
-   IP reference assets
-   IP visual DNA
-   locked style information
-   professional clothing asset
-   poster quantity
-   poster theme

Optional:

-   project name
-   existing titles
-   references
-   dimensions
-   special requirements

------------------------------------------------------------------------

# Workflow Lock

Before generation:

## IP Asset Lock

Lock:

-   character appearance
-   proportions
-   colors
-   core features
-   visual style

## Clothing Asset Lock

Lock:

-   professional identity
-   clothing structure
-   protective equipment
-   materials
-   industry adaptation

Poster generation cannot modify locked assets.

------------------------------------------------------------------------

# Core Workflow

    Requirement Analysis
    ↓
    Asset Lock
    ↓
    Content Matrix Planning
    ↓
    Visual Matrix Planning
    ↓
    Cross Project Similarity Check
    ↓
    Poster Generation
    ↓
    Visual QA
    ↓
    Text Layout
    ↓
    Text QA
    ↓
    Series QA
    ↓
    Final Project QA
    ↓
    Asset Commit
    ↓
    Final Output

------------------------------------------------------------------------

# Content Matrix

Before visual generation, define:

-   poster role
-   communication purpose
-   title direction
-   visual expression

Example structure:

1.  IP Value Presentation
2.  Professional Identity Presentation
3.  Scenario Application
4.  Communication Application

This is a flexible strategy, not a fixed template.

------------------------------------------------------------------------

# Text Rules

Default text structure:

-   Main Title
-   Subtitle

Rules:

-   No long paragraphs
-   No unnecessary copy
-   No random generated text

Recommended:

Main title: 4-10 characters

Subtitle: 6-18 characters

Text visual area:

8%-15% of poster composition.

Priority:

IP and visual scene \> title \> subtitle

------------------------------------------------------------------------

# Visual Design Rules

Poster composition should include:

-   IP subject
-   professional clothing
-   environment
-   foreground
-   middle ground
-   background
-   industry elements
-   visual movement

Do not add meaningless decorative elements.

Forbidden:

-   random equipment
-   random signs
-   random buildings
-   random text
-   unrelated effects

------------------------------------------------------------------------

# Series Differentiation

Each poster in one project must vary:

-   composition
-   camera angle
-   character position
-   character action
-   scene
-   visual focus
-   title placement
-   spatial relationship

Avoid repeated combinations.

------------------------------------------------------------------------

# Cross Project Differentiation

Each completed project creates:

## Project Poster DNA

Contains:

-   composition DNA
-   color DNA
-   scene DNA
-   character expression DNA
-   title DNA
-   lighting DNA

## Design Fingerprint

Records:

-   composition
-   camera
-   character position
-   character action
-   scene
-   title layout
-   visual focus
-   lighting
-   image/text relationship

New projects must compare against previous records.

------------------------------------------------------------------------

# QA System

## IP QA

Check:

-   appearance consistency
-   proportions
-   features
-   colors
-   style

## Clothing QA

Check:

-   clothing accuracy
-   protective equipment
-   professional suitability
-   completeness

## Content QA

Check:

-   theme accuracy
-   title accuracy
-   visual meaning consistency

## Text QA

Check:

-   missing strokes
-   wrong characters
-   distorted text
-   readability

## Visual QA

Check:

-   composition
-   hierarchy
-   richness
-   IP visibility
-   scene logic

## Series QA

Check:

-   internal repetition
-   composition repetition
-   action repetition
-   viewpoint repetition

## Cross Project QA

Check against historical Poster DNA and Design Fingerprints.

------------------------------------------------------------------------

# Error Recovery

Failures must return only to the failed module.

Examples:

TEXT_QA_FAILED → Text Layout

VISUAL_QA_FAILED → Visual Generation

SERIES_VARIATION_FAILED → Visual Matrix

CLOTHING_QA_FAILED → Clothing Asset

IP_QA_FAILED → IP Asset

CROSS_PROJECT_HIGH → Visual Planning

Do not restart the whole workflow unnecessarily.

------------------------------------------------------------------------

# State Machine

    INIT
    REQUIREMENT_ANALYSIS
    ASSET_LOCK
    CONTENT_MATRIX
    VISUAL_MATRIX
    CROSS_PROJECT_CHECK
    VISUAL_GENERATION
    VISUAL_QA
    TEXT_LAYOUT
    TEXT_QA
    SERIES_QA
    FINAL_PROJECT_QA
    ASSET_COMMIT
    FINAL

------------------------------------------------------------------------

# Asset Register

After final approval:

    FINAL_PROJECT_QA = PASS
            ↓
    ASSET_COMMIT

Register:

-   Project ID
-   Poster DNA
-   Design Fingerprint
-   Content Matrix
-   Visual Matrix
-   QA Record
-   Version
-   Usage Frequency
-   Final Poster Assets

------------------------------------------------------------------------

# Asset Library Interface

Structure:

    Poster Asset Library

    Project DNA
    Design Fingerprints
    Content Matrix
    Visual Matrix
    QA Records
    Usage Frequency

Future projects read this library before generation.

------------------------------------------------------------------------

# Runtime Observability

Record:

-   Skill_ID
-   Project_ID
-   Current_State
-   IP_Asset_Version
-   Clothing_Asset_Version
-   Content_Matrix_Version
-   Poster_DNA
-   Design_Fingerprint
-   QA_Status
-   Retry_Count
-   Failure_Type
-   Asset_Commit_Status

------------------------------------------------------------------------

# Downstream Interface

Outputs:

User Output:

-   poster series
-   title structure
-   subtitle structure

System Output:

-   Content Matrix
-   Visual Matrix
-   Poster DNA
-   Design Fingerprint
-   QA Record
-   Asset Commit Record

------------------------------------------------------------------------

# Forbidden Actions

The Skill must not:

-   redesign locked IP
-   modify locked clothing assets
-   add unauthorized logos
-   add unauthorized text
-   generate long copy
-   ignore QA
-   commit failed assets
-   use fixed templates repeatedly
-   sacrifice IP consistency for visual variation

------------------------------------------------------------------------

# Completion Criteria

A project is complete only when:

-   IP consistency passed
-   clothing consistency passed
-   content passed
-   text passed
-   visual quality passed
-   series differentiation passed
-   cross-project check passed
-   Poster DNA created
-   Design Fingerprint created
-   Asset Commit completed

Final state:

`FINAL / ASSET_COMMITTED`

------------------------------------------------------------------------

# Version Control

Current Version:

`IP_Poster_Design_Skill v1.0`
