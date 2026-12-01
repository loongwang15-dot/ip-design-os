# 新增技能部署草稿（7 个）——已并入 Master，不再单独安装

> 生成时间：2026-09-25　|　来源：SEH_v2.3_Lovart_Migration_SourceRecovered_v1.2 包内 01-canonical-source
> **当前状态（2026-09-25 更新）**：按用户要求，这 7 个新增能力已**挂接到总控技能 `ip-design-os-master` 下面**（`extensions/` 目录 + 注册表），不作为独立技能安装。本目录保留为可追溯源副本。

## 挂接方式

- 定义文件已复制到：`C:\Users\AB\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\ip-design-os-master\extensions\`
  （`EXT-THREEVIEW.md` / `EXT-COLOR.md` / `EXT-WORKWEAR.md` / `EXT-POSTER.md` / `EXT-SIDE-CHARACTER.md` / `EXT-TEXTQA.md` / `EXT-ASSET-INTERFACE.md`）
- 总控 SKILL.md 已新增 **9.1 内置扩展能力注册表**：登记 7 个扩展的类型、触发与定义文件位置，由 Master 统一路由，扩展不得自行抢任务。

## 草稿清单（源副本）

| 草稿目录 | 对应包内 ID | 源状态 | 扩展 ID |
|---|---|---|---|
| `ip-three-view-extension` | IPOS-THREEVIEW-001 | REBUILT | EXT-THREEVIEW |
| `color-system` | IPOS-COLOR-001 | REBUILT | EXT-COLOR |
| `occupational-clothing-asset-skill` | IPOS-WORKWEAR-001 | REBUILT | EXT-WORKWEAR |
| `ip-poster-design` | IPOS-POSTER-001 | REBUILT | EXT-POSTER |
| `side-character-design` | IPOS-SUPPORT-001 | REBUILT | EXT-SIDE-CHARACTER |
| `text-qa-skill` | IPOS-TEXTQA-001 | REBUILT | EXT-TEXTQA |
| `asset-interface` | IPOS-ASSET-001 | REBUILT | EXT-ASSET-INTERFACE |

## 保真说明

- 扩展定义正文为规范源原文，未做总结、省略或改写（Full-Fidelity）；仅补齐标准 frontmatter 的 `name` / `description`。
- 源文件为会话内重建（REBUILT），**字节级核对待用户提供原件**。
- 未挂接：IPOS-QA-001（QA Framework）——包内无可用源（BLOCKED），等补源后再评估。

## 如需改为独立安装

将对应草稿目录复制到 `.user_skills\` 下即可（客户端退出状态下操作更稳妥），并相应从 Master 注册表中移除该扩展条目。

## 待确认事项

1. **字节级核对**：7 个扩展的源均为 REBUILT，需要你提供原件核对（原件在系统内不可达，已搜索 chats/Desktop/Downloads/历史记忆）。
2. **职业服装扩展中的职业安全标准**：按源规则须取自外部职业安全资源（如 wip-resource-library），不得臆造。
3. **QA Framework（IPOS-QA-001）**：包内无源且 Full-Fidelity 约束禁止重建，保持 BLOCKED；本机 QA 能力由总控第 31 章 + EXT-TEXTQA 覆盖。

> 对齐状态：7 个扩展已完成三处一致核对、元数据补全（side-character 补回 skill_type）、引用与注册表对齐，详见 `SEH_pkg\ALIGNMENT_REPORT.md`。
