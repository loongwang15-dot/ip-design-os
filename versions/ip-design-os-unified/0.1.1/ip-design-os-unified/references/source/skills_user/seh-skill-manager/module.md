---
name: seh-skill-manager
description: 用 SEH（Skill Engineering Hub，技能工程中心）对 AI 技能执行工程化管理：构建技能清单、校验、打包标准化（补齐 SKILL.md/manifest.yaml/VERSION 等必需文件）、注册到 SEH registry、标记运行时状态、登记知识图谱并输出部署报告。当用户要求“用 SEH 管理技能 / 技能标准化 / 把技能纳入 SEH / 技能注册 / 技能部署 / 技能包校验 / 批量治理技能”、提及 SEH 或 seh-engineering、或要求按 SEH 规范补齐技能目录（tests/workflow/knowledge/examples/manifest.yaml/VERSION/CHANGELOG.md）时使用。
---

# SEH Skill Manager

对目标技能目录一键执行 SEH v1.0.0 全流程：清单构建 → 校验 → 打包 → 注册 → 运行时 → 知识图谱 → 部署报告。

## 前置条件

- 本机已安装 SEH（`seh-engineering` 仓库，11 个 `seh_*` 模块可 `import`）。
- 安装方式：clone/下载仓库后，把仓库根路径写入 Python `site-packages/seh.pth`（仓库根 `sitecustomize.py` 会自动注册 `packages/` 下全部模块）。

## 执行流程

1. **确认目标**：定位用户要管理的技能目录（含 `SKILL.md` 的目录）。不确定时问一句，不要猜。
2. **运行流水线脚本**：
   ```bash
   python scripts/seh_pipeline.py --target <技能目录绝对路径> [--fix]
   ```
   - `--fix`：自动补齐缺失的 SEH 必需文件（仅新建，不改已有文件；目录：workflow/knowledge/examples/tests；文件：VERSION/manifest.yaml/CHANGELOG.md）。
   - `--registry` / `--graph`：自定义 registry.json / knowledge-graph.json 路径（默认 SEH 仓库 `registry/` 下）。
3. **审查输出**：脚本逐环节打印 `[1]..[7]` 结果。出现 FAIL 时：
   - 环境失败 → 先安装 SEH，再重跑。
   - 校验失败 → 修 manifest 必填项（skill_id/name/version）。
   - 打包缺文件 → 建议 `--fix` 后重跑。
4. **交付报告**：向用户说明 skill_id、版本、注册状态、图谱登记数、部署状态；如实报告未通过项，不把跳过当成功。

## 说明

- 脚本通过 `seh_core` 模块路径自动定位 SEH 仓库，跨平台可用。
- 注册表与图谱为增量更新：不覆盖已存在的其他技能记录。
- SEH 规范速查见 `references/seh-overview.md`（必需文件清单、registry 规则、版本规则、生命周期）。
