# 工伤预防资源库

本目录为 IP Design OS 的正式资源数据层，按 wip-resource-library Skill V1.1.0 Schema 组织。

## 目录结构

```
resources/
├── 01_DATA/           # 正式资源
│   └── PPE/           # 个体防护装备
├── 02_PROJECT_PACK/   # 项目临时资源包（运行时生成）
├── 03_RUNTIME/        # 运行日志
├── 04_QA/             # 审核记录
└── catalog.json       # 资源索引
```

## 资源状态

- **DRAFT**：草稿，未审核
- **REVIEW**：待人工核对（当前批次状态）
- **APPROVED**：已审核通过
- **ACTIVE**：可用于生产
- **DEPRECATED / ARCHIVE**：废弃

## 来源说明

所有 OFFICIAL 来源标准均可在「国家标准全文公开系统」(openstd.samr.gov.cn) 检索原文。
每条资源文件头部标注了标准号、发布日期、实施日期和官方链接。

> 注意：当前批次内容基于公开标准摘要整理，使用前需对照标准原文核对关键参数。
