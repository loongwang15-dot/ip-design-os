# Asset Interface Skill

## Metadata

-   Skill Name: Asset Interface
-   Skill ID: asset-interface
-   Version: 1.0.0
-   Status: Production
-   Layer: Infrastructure Layer

------------------------------------------------------------------------

# 1. Skill Positioning

Asset Interface is the infrastructure layer responsible for making IP
design assets identifiable, callable, traceable, lockable, and
version-controlled.

Core principle:

> This Skill manages assets, not design creation.

Responsibilities: - Unified asset registration - Asset identity
management - Version control - State management - Cross-Skill asset
transmission - Asset dependency management - Asset consistency
validation - Runtime tracking

------------------------------------------------------------------------

# 2. Trigger Rules

Activate when:

-   Creating reusable design assets
-   Querying existing assets
-   Calling existing assets
-   Updating assets
-   Creating asset versions
-   Locking assets
-   Unlocking assets
-   Deprecating assets
-   Archiving assets
-   Checking asset dependencies
-   Transferring assets between Skills
-   Validating asset availability

------------------------------------------------------------------------

# 3. Non Trigger Rules

Do not execute design creation tasks.

Forbidden responsibilities:

-   Creating IP characters
-   Designing three-view sheets
-   Designing supporting characters
-   Designing expression packs
-   Designing posters
-   Designing comics
-   Designing costumes
-   Designing color systems
-   Designing typography
-   Generating final visual outputs

These operations belong to dedicated business Skills.

------------------------------------------------------------------------

# 4. Input Interface

``` yaml
asset_input:
  asset_id:
    required: false

  asset_name:
    required: true

  asset_type:
    required: true

  source:
    type:
      - image
      - file
      - skill_output
      - user_input
      - existing_asset

  reference:
    required: false

  parent_asset:
    required: false

  requested_operation:
    values:
      - create
      - read
      - update
      - lock
      - unlock
      - version
      - query
      - export
```

------------------------------------------------------------------------

# 5. Asset Register

Every registered asset must contain:

``` yaml
asset:
  identity:
    asset_id:
    name:
    type:
    version:
    status:

  visual_identity:
    silhouette:
    proportion:
    facial_features:
    costume:
    color:
    style:

  dependency:
    parent:
    children:
    related:

  usage:
    allowed:
    restricted:
    forbidden:

  qa:
    consistency:
    completeness:
    version_validity:
```

------------------------------------------------------------------------

# 6. Asset Types

    CHARACTER
     ├── MAIN_CHARACTER
     └── SUPPORT_CHARACTER

    CHARACTER_EXTENSION
     ├── THREE_VIEW
     ├── COSTUME
     ├── EXPRESSION
     └── ACTION

    VISUAL
     ├── COLOR
     ├── TYPOGRAPHY
     ├── GRAPHIC
     └── STYLE

    SCENE
     ├── BACKGROUND
     ├── ENVIRONMENT
     └── PROP

    OUTPUT
     ├── POSTER
     ├── COMIC
     ├── GIF
     └── OTHER

------------------------------------------------------------------------

# 7. Version Control

Asset identity remains unchanged across versions.

Example:

    ANANHU-CHAR-001

    V1.0
    V1.1
    V2.0 CURRENT

Version rules:

-   Every modification creates a new version.
-   Deprecated versions cannot be used for new production.
-   Current version must always be identifiable.

------------------------------------------------------------------------

# 8. State Machine

    CREATE
      ↓
    DRAFT
      ↓
    PROCESSING
      ↓
    QA
     ↓      ↓
    FAIL   PASS
     ↓      ↓
    PROCESSING APPROVED
                ↓
              LOCKED
             ↓     ↓
          UPDATE   USE
             ↓
        NEW VERSION
             ↓
             QA
             ↓
          LOCKED

    LOCKED
     ↓
    DEPRECATED
     ↓
    ARCHIVED

------------------------------------------------------------------------

# 9. Workflow

Standard workflow:

    REQUEST
     ↓
    IDENTIFY ASSET
     ↓
    VALIDATE INPUT
     ↓
    RESOLVE VERSION
     ↓
    CHECK DEPENDENCY
     ↓
    RETURN ASSET CONTRACT
     ↓
    BUSINESS SKILL EXECUTION
     ↓
    REGISTER OUTPUT
     ↓
    QA VALIDATION
     ↓
    VERSION UPDATE

------------------------------------------------------------------------

# 10. Workflow Lock

Locked assets protect:

-   Silhouette
-   Proportion
-   Primary colors
-   Costume structure
-   Facial features
-   Signature elements

When a locked asset requires modification:

    Create New Version
     ↓
    QA
     ↓
    Approval
     ↓
    Replace Current Version

------------------------------------------------------------------------

# 11. Asset Contract

``` yaml
asset_contract:

identity:
  asset_id:
  version:
  status:

visual:
  silhouette:
  proportion:
  color:
  costume:
  style:

constraints:
  must_keep:
  allowed_change:
  forbidden_change:

dependency:
  parent:
  children:

usage:
  allowed:
  restricted:
  forbidden:
```

------------------------------------------------------------------------

# 12. QA System

## Identity QA

-   Asset ID valid
-   Asset type valid
-   Version valid
-   Source recorded

## Version QA

-   Current version confirmed
-   Deprecated assets blocked
-   Dependency versions checked

## Consistency QA

-   Character consistency
-   Color consistency
-   Costume consistency
-   Feature preservation

## Interface QA

-   Input complete
-   Output readable
-   Downstream compatibility verified

------------------------------------------------------------------------

# 13. Error Recovery

Error Codes:

    AI-001 Asset Not Found

    AI-002 Version Not Found

    AI-003 Deprecated Asset

    AI-004 QA Failed

    AI-005 Asset Locked

    AI-006 Dependency Invalid

    AI-007 Version Conflict

    AI-008 Missing Input

    AI-009 Permission Error

    AI-010 Invalid Contract

Recovery:

    ERROR
     ↓
    Identify Error
     ↓
    Auto Repair Available?
     ↓
    YES → Repair → QA
    NO → Return Resolution Request

------------------------------------------------------------------------

# 14. Downstream Interface

Supported downstream Skills:

-   IP Character Design
-   Three View Design
-   Supporting Character Design
-   Expression Design
-   Costume Extension
-   Color System
-   Poster Design
-   Comic Design
-   Material Extension

Calling format:

    REQUEST ASSET
     ↓
    Asset Interface
     ↓
    Return Asset Contract
     ↓
    Business Skill Execute

------------------------------------------------------------------------

# 15. Runtime Observability

Every execution records:

``` yaml
runtime:

execution_id:
timestamp:

caller_skill:

operation:

asset_id:

requested_version:

resolved_version:

status:

dependency_check:

version_check:

lock_check:

qa_check:

output:

errors:

warnings:
```

------------------------------------------------------------------------

# 16. Forbidden Actions

Asset Interface must never:

-   Generate creative designs
-   Modify business Skill logic
-   Override locked assets
-   Skip QA validation
-   Delete historical versions
-   Hide asset conflicts
-   Use deprecated assets silently

------------------------------------------------------------------------

# 17. Completion Criteria

Skill execution is complete when:

-   Asset identity is confirmed
-   Correct version is resolved
-   Dependency validation passes
-   Contract is returned
-   Runtime record is created
-   Output asset is registered
-   QA status is updated

------------------------------------------------------------------------

# End
