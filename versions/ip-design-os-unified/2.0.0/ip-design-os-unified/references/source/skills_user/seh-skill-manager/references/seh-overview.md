# SEH 规范速查（Skill Engineering Hub v1.0.0）

## 定位
AI Skill 工程基础设施：管理「技能包」，不执行、不替代技能本体。

## 核心链路
`SEH Core → Registry → Packages → Deployment`（docs/SEH_architecture.md）

## 技能包必需文件（9 项，SkillPackage.REQUIRED_FILES）
- `SKILL.md`（入口，frontmatter 含 name/description）
- `manifest.yaml`（清单：skill_id/name/version/category/author/status/dependencies）
- `VERSION`（语义化版本）
- `CHANGELOG.md`
- `README.md`
- `workflow/`（工作流描述）
- `knowledge/`（知识/约束）
- `examples/`（可复现示例）
- `tests/`（可运行测试）

## 校验（seh_validator + core/validation_system.md）
- 代码层：清单必填 skill_id/name/version；dependencies 必须为 list；包结构 9 项文件存在性。
- 规范层 6 项：结构 / 元数据 / 版本合规 / 依赖声明 / 工作流完整 / 测试可用。

## 注册规则（registry/registry_rules.md）
每条注册记录必须含：Skill ID、Version、Status、Install date。注册表为 JSON（seh_version + skills[]）。

## 命名规则（governance/naming_rules.md）
Skill ID 必须：唯一、稳定、描述性。

## 质量标准（governance/quality_standard.md）
发布要求：完整包结构、校验通过、版本声明、文档可用。

## 版本规则（versioning/version_rules.md）
- Major：破坏性变更
- Minor：新能力
- Patch：修复

## 生命周期（core/lifecycle.md）
`Draft → Development → Testing → Stable → Deprecated`，每次转换必须通过校验。

## 工程支持模块（packages/）
seh_core（清单）、seh_registry（注册）、seh_package（打包）、seh_validator（校验）、seh_schema（规格）、seh_runtime（状态）、seh_benchmark（质量门）、seh_knowledge_graph（图谱）、seh_project_manager（任务）、seh_simulation（仿真）、seh_cli（入口）。

## 已知边界
- Runtime / 图谱 / 仿真为内存态；持久化由 Registry JSON 承担。
- 版本合规、工作流完整、测试可用三项校验以文档+清单形式存在，未全部代码化。
- quality_gate 对所有指标统一按「≥ 阈值」比较，latency 类越低越好的指标需先自行转换。
