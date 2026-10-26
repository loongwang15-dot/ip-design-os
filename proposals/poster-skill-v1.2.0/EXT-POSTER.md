---
name: ip-poster-design-skill
description: "IP Design OS 海报设计生产 Skill v1.2.0。为已锁定的 IP 与职业资产制作提案/应用海报，或依据已核验行业事实制作最终传播海报。先判定 POSTER_MODE，再调用唯一 Primary；视觉规范统一经 Production Profile、GET_VISUAL_RULES、BUILD_PRODUCTION_PROMPT，成品经独立视觉与文字 QA。禁止重设计锁定 IP、臆造行业事实或混用两类海报的目标。"
type: Production Skill
version: v1.2.0
status: proposal-not-production-verified
---

# IP Poster Design Skill v1.2.0

## 1. 职责与非职责

本 Skill 负责海报类物料的需求解析、内容矩阵、视觉矩阵、资产锁、差异化、生产编排、QA、返工路由与版本登记。它不替代 Master 调度、Visual Design 视觉规则、Resource 事实核验、IP Asset 身份管理或 Text QA 专项检查。

每个最终海报物料只能有一个 Primary Production。系列海报可共享一个项目矩阵，但每张海报须独立登记物料 ID、输出规格和 QA 结果。

## 2. 入口分类：先判 POSTER_MODE

每次执行前，Master / R00 必须确定下列模式之一：

### MODE A — IP_PROPOSAL
用于 IP 提案、IP 应用展示、IP+职业服装应用、IP 系列视觉展示。核心目标是展示已锁定 IP 的视觉价值、职业身份与场景适应性。

- 必须读取已确认的 IP 锚点、视觉 DNA、服装资产与锁定版本。
- 不负责新建或重设计 IP，不负责最终行业安全宣传内容。
- 可使用项目已确认的事实与用户批准的标题；不得自行补写未经确认的身份背景。

### MODE B — INDUSTRY_CAMPAIGN
用于风险警示、正确操作、场景教育、情绪传播等最终行业传播海报，包括 Master 当前物料矩阵中的四类海报。

- 专业事实、风险描述、PPE、操作步骤与结论必须来自当前有效且用途匹配的 Resource 或用户确认内容。
- 视觉表达不得削弱警示层级、误导正确操作或美化危险行为。
- 若没有所需 ACTIVE 资源，按 Master 规则阻断，不得用常识猜补。

### 路由规则
- 先判断传播目的，再选 MODE；不能仅根据“海报”一词路由。
- 同一项目可以同时有提案海报与行业传播海报，但两类内容矩阵、验收标准、指纹记录分开。
- Master C POSTER 的四主题（风险警示/正确操作/场景教育/情绪传播）属于 MODE B。
- 原 EXT-POSTER 的 IP 提案/应用展示属于 MODE A。
- 纯排版、文字纠错、角色创建、三视图、职业服装设计、表情、条漫等任务路由到对应 Primary；本 Skill 只接收必要的海报编排责任。
- 需求模式不清且会改变事实责任或验收目标时，先询问一个关键问题；其余视觉细节可由 Skill 根据简报决策。

## 3. 输入与缺失处理

### 必需输入
- POSTER_MODE 与传播目标
- 项目/系列 ID、海报数量、单张主题或主题列表
- 输出比例/尺寸/用途；若未指定，读取当前已确认的 Master 默认值，不自行建立全局默认
- 已确认 IP 锚点及其版本（若使用 IP）
- 职业服装/PPE 资产及其版本（若涉及）
- 文案、事实来源或获准的文案生成权限
- R00 Routing Card、Primary、Profile 版本

### 可选输入
参考图、品牌规范、指定标题、场景限制、投放平台、裁切安全区、印刷规格、已有系列海报及历史 Design Fingerprint。

### 缺失处理
- 缺影响事实正确性、资产身份、主要用途或输出验收的必需输入：BLOCKED 或向用户提问。
- 非关键美学偏好缺失：可在已授权范围内作设计决策，并在矩阵记录。
- 不把未知内容默认为事实；不把建议值写成用户已确认值。

## 4. 锁与权属

### IP Asset Lock
锁定已确认的角色身份、面部/五官、头身比例、轮廓、核心配色逻辑、文化符号、识别配饰与既有风格约束。动作、表情、镜头、构图、光影和场景可按任务变化，但不得改变身份锚点。

### Clothing / PPE Lock
锁定已确认的职业身份、服装结构、关键材料、PPE 类别与必要穿戴关系。具体装备须匹配场景、岗位与风险；不得为了构图而删减、错配或添加无依据装备。

### Content / Fact Lock
行业传播海报的安全事实、风险、操作步骤、数据、日期、机构名称和法规表述必须标明来源状态。事实冲突交回 Master / Resource，不由视觉模块自行裁定。

### Text Lock
用户提供的固定文案逐字保留。允许生成文案时，先生成可审阅的文案清单，再把批准版本作为文字层输入；未经授权不改写数字、专有名词、警示词或行动指令。

锁定资产冲突时，先记录冲突及影响；只有获得授权的变更才可更新 Lock。不得静默覆盖。

## 5. 端到端工作流

Scope Gate → R00 Hard Gate → R01 Intake → R02 唯一 Primary → R03 Asset/Resource Check → R04 Context Packet → R05 Profile + Visual Rules + Production Prompt → R06 Fact/Knowledge Check → R07 Production → R08 Independent QA → R09 Targeted Repair / No-Repair Record → R10 Register → R11 Ledger → Master Completion Review。

海报子流程：

1. Requirement Analysis：明确模式、受众、目的、单张/系列、使用媒介与验收标准。
2. Asset & Fact Lock：登记 IP、服装/PPE、品牌、事实、文案和来源版本。
3. Content Matrix：为每张海报定义唯一任务、核心信息、受众动作、主标题方向、辅助信息与证据来源。
4. Visual Matrix：参照 VISUAL-DIRECTION.md 的构图语言库，为每张海报定义一句 Visual Concept、第一/第二阅读层、镜头和动作目的、前中后景或平面层次、文字留白以及可供视觉服务裁定的氛围请求。
5. Similarity Check：比较同系列及可访问历史指纹，识别重复组合；只比较有记录的数据，不宣称检查了不可访问的历史项目。
6. R05 Prompt Assembly：将结构化 Visual Brief 纳入 Production Profile/Task 输入，调用 GET_VISUAL_RULES 与 BUILD_PRODUCTION_PROMPT；最终质感、画风、材质、光影和视觉规则由 VISUAL-DESIGN 确认；原始需求和本地示例均不可直接生产。
7. R06 Fact Check：确认行业事实、PPE 和固定文案版本；发现变化时使相关 Context/Prompt 失效并回流。
8. Production：按锁、矩阵、批准文案与规范 Prompt 生产。
9. R08 QA：执行结构/资产/内容/视觉/文字/系列差异化/交付规格检查。视觉判断必须调用 VALIDATE_VISUAL；生成者自评不代替独立 QA。
10. R09 Repair：按错误归属定向回流，不无故重做全系列。
11. R10/R11：保存最终资产、矩阵、指纹、来源、QA、版本、重试和完成状态。

任何节点 FAIL / BLOCKED 时不得跳到后续完成状态。R09 即使无需返工，也要记录检查结果与理由。

## 6. 内容矩阵合同

每张海报至少记录：
- poster_id / project_id / mode / theme
- communication_goal / target_audience / required_takeaway
- primary_message / secondary_message / approved_copy_version
- facts_and_sources / claims_to_avoid
- IP_asset_version / clothing_asset_version / resource_pack_version
- output_spec / success_criteria

MODE A 的内容目标可以是 IP 价值、职业身份、场景应用、传播应用，但这不是强制四张固定模板。

MODE B 的四主题按 Master 确认的矩阵执行：风险警示、正确操作、场景教育、情绪传播。主题之间应有不同的传播任务，不只是替换标题。

原默认文案建议（如主标题 4–10 字、副标题 6–18 字、文字区 8%–15%）只作为可覆盖的设计参考，不是强制全局硬规则。用户提供的实际文案、法定/安全用语、平台或印刷规范优先。若旧版项目要求这些数值为硬约束，应在对应 Profile 中明确注册，而非让描述与执行相互矛盾。

## 7. 视觉矩阵与系列差异化

### 7.0 视觉增强执行引用（新增）

每次画面生产必须读取同目录的 [VISUAL-DIRECTION.md](VISUAL-DIRECTION.md)，按其 A–O 节先形成物料级 Visual Concept 与结构化 Visual Brief，再以 Profile 输入 R05，请 VISUAL-DESIGN 根据现有 Core Visual DNA、Visual Lock、Material Rules 组装最终规范提示词。此引用是画面内容表达与品质要求，不授予 POSTER 修改上级视觉规则的权限。

视觉输出不能停留在“精美、震撼、有电影感”之类抽象词；必须具体到主角轮廓与动作意图、主体/对象空间关系、主视觉焦点、前中后或平面层次、镜头目的、文字留白、颜色强调的理由、不可裁切的信息与失败禁项。

默认优先保证：**一眼有主题、角色有动作、空间有叙事、图文有关系、层级有呼吸、系列有区别**。在允许范围内提出多种构图方案，但不得把样例变成强制统一画风或固定套版。



每张海报在生成前记录：
- composition / camera_angle / subject_position / subject_action
- scene / foreground-middle-ground-background / visual_focus
- color_roles / lighting / depth
- title_position / text-image_relationship / reading_order
- distinctive_element / reuse_constraints

系列差异化应优先改变与传播目的有关的构图、镜头、动作、场景、焦点和信息组织；不可为追求差异而破坏 IP、PPE、事实或可读性。

不要求每个维度都不同；避免的是多项核心维度组合重复。记录 Similarity Check 的输入范围、命中项和决策。历史数据不可用时，标记 CROSS_PROJECT_CHECK=LIMITED，不得假称 PASS。

## 8. 文案与排版

- 固定文案必须逐字核对；生成文案须先审阅/批准再进入最终画面。
- 禁止随机文字、无来源数字、虚构标识、未经授权的 Logo、虚构机构/法规、错别字和不必要长段落。
- 文字面积与标题长度根据用途、语言、屏幕/印刷尺寸、警示等级和用户要求确定；不得把建议范围作为不变的硬性门槛。
- 安全/风险海报优先确保警示词、风险对象、正确动作和必要条件可读，不得为了减少文字而丢失关键安全信息。
- R08 中的视觉 QA 与 Text QA 是不同检查；任何一项 FAIL 都不能用另一项 PASS 抵消。

## 9. QA 与失败分级

至少检查以下维度：

1. IP QA：身份、比例、轮廓、配色、识别特征和已锁风格。
2. Clothing/PPE QA：岗位适配、穿戴关系、完整性、场景匹配。
3. Content/Fact QA：主题准确、信息无冲突、风险与操作正确、来源可追溯。
4. Visual QA：构图层级、视觉焦点、画面逻辑、主体可见、信息传达。
5. Text QA：字词、标点、数字、固定文案、可读性、排版与文字图像对应。
6. Series QA：主题区分、核心构图组合重复、信息层级与节奏。
7. Cross-project QA：与可访问的历史 Poster DNA / Fingerprint 比对。
8. Output QA：比例、尺寸、格式、数量、裁切安全区、背景/透明度（如适用）和文件可用性。

错误优先级按实际影响判定，不将模块内部错误代码直接等同于 Master 全局严重度。建议分类：
- P0：身份/事实/安全关键错误、未经授权的锁变更、不可交付。
- P1：主要信息错误、关键文案错误、PPE/岗位严重不匹配、系列主题失效。
- P2：层级、构图、可读性或差异化问题。
- P3：非关键润色与小型视觉瑕疵。

若项目已有正式严重度映射，使用该映射并在 QA 记录中保留原始错误代码。最终 COMPLETE 必须满足 Master 对 R08 PASS、注册、台账和用户验收的要求；CONDITIONAL PASS 只可作为候选状态，不可自动当作完成。

## 10. 定向返工

- IP QA FAIL → 回 R03 / IP Asset Check；未经授权不得修改 IP。
- Clothing/PPE QA FAIL → 回 R03 / Clothing Asset 或 R06 / Fact Check，依错误类型决定。
- Content/Fact QA FAIL → 回 Content Matrix / R06，先纠正来源和内容再生成。
- Visual QA FAIL → 回 Visual Matrix / R05 / R07 中最小必要节点。
- Text QA FAIL → 回批准文案或 Text Layout；不应默认重生成整张图。
- Series QA FAIL → 回 Visual Matrix，只调整重复维度且保留通过项。
- Cross-project check limited → 记录限制，不能伪造历史比较结果。
- Output QA FAIL → 回输出/导出节点；若视觉画面本身无误，不必重做设计。
- 任一返工导致事实、资产、文案、Prompt 或图像变化时，失效相关 QA；不受影响的证据可保留并注明依据。

重试次数遵循当前专业源规程与 Profile。没有源规定时，记录重试预算并按 Master / Human Review 决策，不自行声称存在固定重试次数。

## 11. Asset Commit 与可观测性

仅在所有必需 QA PASS、R10/R11 完整并满足 Master 完成条件后，提交正式资产。候选稿、Conditional、BLOCKED 或 QA FAIL 不能写入正式完成库；可进入明确标记的候选区。

记录至少包括：
- Skill_ID / Skill_Version / Master_Version / Project_ID / Poster_ID / Mode
- Current_State / IP_Asset_Version / Clothing_Asset_Version / Resource_Version
- Content_Matrix_Version / Visual_Matrix_Version / Prompt_Version
- Poster_DNA / Design_Fingerprint / QA_Status / Retry_Count
- Failure_Type / Evidence_Links / Asset_Commit_Status / Completion_Status

Poster DNA 与 Design Fingerprint 用于未来比对，不是自动证明原创或不重复的机制。数据不存在、不可访问或比较算法未实现时，明确标记限制。

## 12. 输出合同

用户可见交付：
- 海报成品与必要预览
- 海报标题/副标题或批准文案清单
- 系列差异说明（如为系列）
- 未解决问题与限制（若有）

系统记录：
- Content Matrix / Visual Matrix
- IP、服装、Resource 与文案版本
- Production Profile / Visual Spec / Production Prompt 的版本引用
- QA Record / 修复记录 / Poster DNA / Design Fingerprint
- Asset Register / Ledger / 完成状态

如果宿主没有真实生图、图像检查或注册工具，只能交付实际完成的中间产物，并标记未验证项；不得声称已生成、通过独立 QA 或已提交资产。

## 13. 完成标准

一个海报物料只有在以下条件全部满足时才能标记为 FINAL：
- 模式与唯一 Primary 明确，R00–R06 前置门通过；
- 已按 R05 使用完整 Profile、视觉规则和规范 Production Prompt；
- 实际成品符合输出合同；
- IP/服装/PPE/内容事实/视觉/文字/系列/输出 QA 均达到项目要求；
- 失败项已定向处理，旧证据按影响范围失效或保留；
- R10 Asset Register 与 R11 Ledger 已保存；
- Master 完成检查通过，且满足必要的用户验收。

Skill 文档状态、文件校验通过、Prompt 已生成、图像已生成、独立 QA 通过和项目最终验收是不同状态，不得混用。

## 14. Versioning

v1.2.0 proposal changes:
- 明确区分 IP_PROPOSAL 与 INDUSTRY_CAMPAIGN，消除与 Master C POSTER 的边界冲突。
- 补齐 R00–R11 对接、Profile/R05/R06/R08、返工与完成状态合同。
- 将标题长度与文字占比从不明确的“规则/建议混合”改为可配置默认值。
- 将历史相似度、资产提交、独立 QA 的实际能力与文档定义分开声明。
- 不改变 Master 31 项矩阵、其它物料数量、IP Hard Lock 或行业事实权属。

## 15. v1.2.0 Visual Upgrade Changelog

- 新增物料级 [VISUAL-DIRECTION.md](VISUAL-DIRECTION.md) 作为美术指导参考。
- 明确可执行画面描述模板：Visual Concept、首屏焦点、姿态与镜头、空间层次、图文关系、视觉服务请求和负向约束。
- 加入八类候选构图、两种模式的视觉方向、四主题分化与十项 Beauty QA。
- 将“高级感”转换为具体可验证的画面决策，保留 IP Visual Lock 和 Visual Design 规则服务的唯一权属。
- 仅提案；未合并生产归档，未进行真实生图回归。
