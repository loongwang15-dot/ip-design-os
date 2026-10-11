# 统一输入、状态、QA 与输出合同

## 输入与依赖

输入对象包括：project、mode、原始用户请求、task_id/capability、inputs、output_spec、确认记录。`inputs` 记录参考图、IP Master（ID/version/path/confirmation）、视觉/颜色锁、脚本/对白、知识 Brief、已有资产。Required 缺失进入 WAITING_INPUT；Optional 缺失不阻断；可创作推演仅用于角色故事、一般镜头等允许推演内容。角色定义不得假造项目事实。

每个模块的完整输入要求优先，能力注册表字段是机器可检查的最低条件，不能替代模块语义检查。有字段不等于有效输入；生图前需查看参考图、核对事实和锁定条件。图像、视频、字体、转换器及 SEH 等依赖检查真实可用性。平台适配失败时保留 Brief/分镜等有效中间产物并说明尚无成片。

## 工作流与恢复

统一阶段：INTAKE → PLANNED → EXECUTING → QA → DELIVERABLES_READY → AWAIT_ACCEPTANCE → COMPLETED。异常：WAITING_INPUT / BLOCKED / ERROR / NEEDS_REVISION / PAUSED / CANCELLED。每个模块的详细状态保留于 `module_state`，例如汇报 COVER_REVIEW_LOCK、漫画 PANEL_STATE、GIF Job 状态；不能用统一状态绕过模块门槛。

plan 命令创建 PLANNED 台账。EXECUTING、QA、DELIVERABLES_READY、AWAIT_ACCEPTANCE 由执行者按实际证据更新；不能按时间或视觉进度条模拟。check --complete 只允许从 AWAIT_ACCEPTANCE 进入 COMPLETED；它只核验完成证据，不能证明每个中间状态均经过工具强制执行。

Workflow Lock 锁定当前需求与任务阶段，不阻止用户改需求。CR 记录原话、影响（Local/Asset/Core）、受影响版本、重做范围和授权依据。Core Change 更新 IP Master 版本，重检依赖；页面局部修改不重置整套汇报。只有用户明确要求暂停才进入 PAUSED。重试保留失败分类、修正、证据；达到上限交人工判断。

## 五层 QA

| 检查 | 证据 |
|---|---|
| QA-01 结构 | 文件存在，格式、尺寸、比例、数量、裁切/主体完整性 |
| QA-02 IP | 对比有效 Master 的面部、比例、轮廓、配色、配饰；非 IP 任务写 N/A 原因 |
| QA-03 物料 | 对应分镜、动作、传播目标、版式、产品结构等模块清单 |
| QA-04 内容行业 | 安全/PPE/文化/岗位事实的出处与审核；不涉及写 N/A 原因 |
| QA-05 版本差异 | 依赖版本正确，输出间有意义的变化，未混入旧资产 |
| TEXT（含文字时） | 逐字对照、漏字/错字/乱码/断笔、排版与可读性 |
| GIF（动画时） | 实际帧、可解码、循环、动作语义、文件规格 |

QA 结论 PASS / CONDITIONAL PASS / REVISION REQUIRED / BLOCKED。不得默认通过；先登记候选，检查后更新质量状态，用户确认后才变成批准/锁定资产。P0/P1 未解决不得最终交付。QA 报告绑定文件 SHA-256：修改文件使旧 QA 与验收失效，必须再次检查。脚本验证报告字段和文件哈希，不替代人或视觉工具的判断。

## 核心结果与交付

| 能力 | 前台结果 | 后台资产 |
|---|---|---|
| 人物设定 | 16:9 视觉人物设定页 | Character Spec / Highlight Spec / DNA / Lock |
| 三视图 | 正、侧、背角色标准图 | 视角资产与锁定版本 |
| 色彩 | 主/辅/强调/中性色值及调用规则 | Color Tokens 与 Color Lock |
| 配角/工装 | 配角或行业服装视觉资产 | 角色/职业/PPE 关系与依赖 |
| 静态表情 | 默认 8 张、1:1、透明 PNG | 动作单元、字体规范、动态交接 |
| 条漫 | 分格图片、拼装条漫、所需文字版本 | 分镜、Scene Lock、可复用场景与镜头 |
| IP GIF | 每张静态表情对应的实际循环 GIF | Motion Plan、每 Job QA 与版本 |
| meme 套包 | 16/24 GIF、缩略图/封面等、preview.html | manifest 与 qc_report；数量/平台规格按模块及当前平台核实 |
| 照片贴纸 | 默认 4 个 GIF | 静态图、视频、转换记录 |
| 海报 | 按确认规格的单张/系列海报 | 文案、视觉锁、系列关系 |
| 汇报 | 默认 1920×1080、16:9 静态页，GIF 展示页保留动画 | 母版视觉规则、页序、原资产引用；不冒充可编辑 PPT |
| 配图/摄影抽象 | 图像、所需配图序列 | Brief、Prompt、来源引用 |
| 资源/工程服务 | Resource Pack / 知识记录 / 技能治理报告 | 可溯源记录、版本与测试状态 |

尺寸和数量遵循用户需求与完整模块合同；静态表情 8 张、meme 16/24、照片贴纸 4 张不是全系统共同默认。没有具体制造规范时周边只能交付设计提案/Mockup，不能把效果图称作生产文件。

最终项目目录建议：baseline.json、routing/、context/、assets/、deliverables/、qa/、runtime.json。设计成果与工程台账分别交付，前台页面不塞入内部状态卡。用户只需要单张图时，不额外制作全套汇报或其他物料。
