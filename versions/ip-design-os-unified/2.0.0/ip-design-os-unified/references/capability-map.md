# 能力索引与路由

只读当前任务对应的完整定义及其相关引用。任务字段是机器预检的最低条件；完整业务要求仍以模块为准。

## 备份中的 16 个模块

| 模块 | 层/状态 | 能力 | 完整定义 |
|---|---|---|---|
| ip-design-os-master | master | 总控与依赖编排 | [module.md](source/skills_user/ip-design-os-master/module.md) |
| ip-character-definition | asset | 人物设定与角色亮点 | [module.md](source/skills_user/ip-character-definition/module.md) |
| ipos-comic | production | 条漫与分镜 | [module.md](source/skills_user/ipos-comic/module.md) |
| ipos-static-emoji | asset | 八大基础静态表情 | [module.md](source/skills_user/ipos-static-emoji/module.md) |
| ip-sticker-gif-batch | production | 已有静态 IP 表情转 GIF | [module.md](source/skills_user/ip-sticker-gif-batch/module.md) |
| ipos-visual-design-standard | service | 视觉规则与视觉 QA | [module.md](source/skills_user/ipos-visual-design-standard/module.md) |
| ip-visual-report-curation | on-request | 视觉资产策展与汇报 | [module.md](source/skills_user/ip-visual-report-curation/module.md) |
| wip-resource-library | knowledge | 资源治理与知识 Brief | [module.md](source/skills_user/wip-resource-library/module.md) |
| seh-knowledge-hub | engineering | AI 设计知识沉淀 | [module.md](source/skills_user/seh-knowledge-hub/module.md) |
| seh-skill-manager | engineering | 技能治理；依赖外部 SEH | [module.md](source/skills_user/seh-skill-manager/module.md) |
| design-image-studio | production | 设计图像与 Brief 编译 | [module.md](source/skills_user/design-image-studio/module.md) |
| guizang-material-illustration | production | 材质插画与解释配图 | [module.md](source/skills_user/guizang-material-illustration/module.md) |
| photo-abstract-editorial | production | 摄影与抽象编辑画面 | [module.md](source/skills_user/photo-abstract-editorial/module.md) |
| generate-meme-gif-pack | production | 16/24 中文 meme GIF 套包 | [module.md](source/skills_user/generate-meme-gif-pack/module.md) |
| gif-sticker-maker | production | 4 个照片盲盒风 GIF 贴纸 | [module.md](source/skills_user/gif-sticker-maker/module.md) |
| ip-extension-workflow-master | archived | 旧总控，禁用 | [module.md](source/skills_user/ip-extension-workflow-master/module.md) |

## 实际任务路由（21 个任务键）

| task capability | 唯一 Primary 定义 | 最低输入字段 |
|---|---|---|
| `character` | [module.md](source/skills_user/ip-character-definition/module.md) | project_facts；至少一项：reference_image/existing_setting |
| `three-view` | [EXT-THREEVIEW.md](source/skills_user/ip-design-os-master/extensions/EXT-THREEVIEW.md) | ip_master, reference_image |
| `color` | [EXT-COLOR.md](source/skills_user/ip-design-os-master/extensions/EXT-COLOR.md) | reference_image |
| `side-character` | [EXT-SIDE-CHARACTER.md](source/skills_user/ip-design-os-master/extensions/EXT-SIDE-CHARACTER.md) | ip_master, brief |
| `workwear` | [EXT-WORKWEAR.md](source/skills_user/ip-design-os-master/extensions/EXT-WORKWEAR.md) | ip_master, reference_image, industry, knowledge_brief |
| `poster` | [EXT-POSTER.md](source/skills_user/ip-design-os-master/extensions/EXT-POSTER.md) | ip_master, brief |
| `static-emoji` | [module.md](source/skills_user/ipos-static-emoji/module.md) | ip_master, reference_image |
| `comic` | [module.md](source/skills_user/ipos-comic/module.md) | ip_master；至少一项：script/story/theme |
| `ip-gif` | [module.md](source/skills_user/ip-sticker-gif-batch/module.md) | ip_master, static_stickers |
| `meme-pack` | [module.md](source/skills_user/generate-meme-gif-pack/module.md) | ；至少一项：reference_image/text_concept |
| `photo-stickers` | [module.md](source/skills_user/gif-sticker-maker/module.md) | reference_image |
| `illustration` | [module.md](source/skills_user/guizang-material-illustration/module.md) | brief |
| `design-image` | [module.md](source/skills_user/design-image-studio/module.md) | brief |
| `photo-editorial` | [module.md](source/skills_user/photo-abstract-editorial/module.md) | reference_image |
| `report` | [module.md](source/skills_user/ip-visual-report-curation/module.md) | ip_master, assets |
| `visual-rules` | [module.md](source/skills_user/ipos-visual-design-standard/module.md) | ip_master |
| `resource-pack` | [module.md](source/skills_user/wip-resource-library/module.md) | brief |
| `asset-ops` | [EXT-ASSET-INTERFACE.md](source/skills_user/ip-design-os-master/extensions/EXT-ASSET-INTERFACE.md) | assets |
| `text-qa` | [EXT-TEXTQA.md](source/skills_user/ip-design-os-master/extensions/EXT-TEXTQA.md) | assets, exact_text |
| `knowledge` | [module.md](source/skills_user/seh-knowledge-hub/module.md) | brief |
| `skill-engineering` | [module.md](source/skills_user/seh-skill-manager/module.md) | target_skill |

7 个扩展的完整定义位于 ip-design-os-master/extensions。22 个未停用定义 = 15 个模块（含 Master）+ 7 个扩展，不等于 22 个已验证生产功能。

## 冲突裁决

- 已有 IP 表情动画 / 新中文 meme 套包 / 照片盲盒贴纸输入和目标不同，不能通过 GIF 关键词互换。
- IP 海报由 EXT-POSTER 主责；design-image-studio 可以提供设计辅助，但不能擅自成为第二个主责。
- 视觉规则、色彩、文字 QA、资产接口是独立服务目标时可作为主责；为其他物料服务时不抢生产任务。
- 旧 Master 禁用；周边、辅助图形按 Master 阶段规范形成提案，未新增不存在的专用定义。
- 汇报只有明确请求才开启；原封面确认锁仍保留。未确认不能生成正式内页。
- 工伤安全知识、PPE 必须有可追踪 Brief；资源规则不是实体数据。历史项目的暂缓与排除项不继承。
