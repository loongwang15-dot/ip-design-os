---
name: ip-poster-design-skill
description: "IP Design OS 海报设计生产 Skill v1.1.0。为已锁定的 IP 与职业资产制作提案/应用海报，或依据已核验行业事实制作最终传播海报。先判定 POSTER_MODE，再调用唯一 Primary；视觉规范统一经 Production Profile、GET_VISUAL_RULES、BUILD_PRODUCTION_PROMPT，成品经独立视觉与文字 QA。禁止重设计锁定 IP、臆造行业事实或混用两类海报的目标。"
type: Production Skill
version: v1.1.0
status: proposal-not-production-verified
---

# IP Poster Design Skill v1.1.0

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
4. Visual Matrix：为每张海报定义构图、镜头、角色位置/动作、场景、视觉焦点、空间关系、色彩角色、标题位置和阅读顺序。
5. Similarity Check：比较同系列及可访问历史指纹，识别重复组合；只比较有记录的数据，不宣称检查了不可访问的历史项目。
6. R05 Prompt Assembly：读取该模式的 Production Profile，调用 GET_VISUAL_RULES 与 BUILD_PRODUCTION_PROMPT；原始需求不可直接进入生成。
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

每张海报在生成前记录：
- composition / camera_angle / subject_position / subject_action
- scene / foreground-middle-ground-background / visual_focus
- color_roles / lighting / depth
- title_position / text-image_relationship / reading_order
- distinctive_element / reuse_constraints

系列差异化应优先改变与传播目的有关的构图、镜头、动作、场景、焦点和信息组织；不可为追求差异而破坏 IP、PPE、事实或可读性。

不要求每个维度都不同；避免的是多项核心维度组合重复。记录 Similarity Check 的输入范围、命中项和决策。历史数据不可用时，标记 CROSS_PROJECT_CHECK=LIMITED，不得假称 PASS。

### 7.1 画面质感细化（不新增风格、不改变视觉规范）

本段仅增强**原有画风下的画面完成度**，沿用当前已确认的 IP Visual DNA、Core Visual Lock、构图与场景逻辑、配色及文字规范。不得将“质感提升”解释为切换写实、3D、电影风或新增任何视觉风格；不得强制使用光晕、粒子、纹理、炫光等装饰效果。

**主体质感与完整性**
- IP 脸部、五官、轮廓、头身比例、识别配色与服装细节保持准确；局部细节清楚、边缘干净、形体完整，不产生断手、粘连、异常透视或局部过度简化。
- 在既有画风允许的精细度内，强化衣服褶皱、缝线、装备连接关系、道具结构等与主题有关的细节；无依据的材料纹理、装备零件和装饰不得新增。
- 人物与环境接触可信：落脚点、握持位置、前后遮挡、物体尺度及投影关系一致，避免角色像贴纸一样悬浮于背景。

**光影与颜色的细腻度**
- 光线方向、明暗关系、角色和场景受光保持一致；只在当前视觉规范允许的表达方式下补充必要的接触阴影、体积区分或局部高光。
- 利用已有主辅色逻辑与明度层次，区分主体、关键操作、环境和文字信息；增强局部辨识度，而不是简单提高整体饱和度、对比度或锐度。
- 保留关键肤色/材质/品牌色与警示信息的准确性；不得为视觉效果篡改 PPE 配色或造成事实误读。

**空间层次与场景精修**
- 沿用旧版“IP 主体 + 职业服装 + 环境 + 前景/中景/背景 + 行业元素 + 视觉动势”的组织方式，优先修正深度关系与画面衔接。
- 前景只保留帮助引导视线的真实元素，中景突出角色与动作，背景交代职业场景；细节密度有主次，场景不空洞也不堆砌。
- 统一人物与背景的透视、线条精细度、边缘处理、遮挡和空间位置；原画风若是平面表达，则用相应的平面层次提升完成度，不引入强制摄影景深。

**排版精修与画面平衡**
- 保持旧版 IP 与主视觉优先、标题其次、副标题再次的层级；调整画面重心、自然留白、标题与人物的相对位置，让文字和图像形成整体。
- 优化文字边缘、行距、字距、断句与对齐；避免文字压住面部、手部、关键 PPE 或重要场景信息。固定文案与警示内容不得因美观而删改。
- 海报系列保留已有内容矩阵与视觉矩阵；质感细化不要求改构图、不要求更换场景，也不强制套用新模板。

**R07 生产细化与 R08 检查**
- 在已经通过 R05 的 Profile、GET_VISUAL_RULES 与 BUILD_PRODUCTION_PROMPT 后，将上述质感要求作为**同一既定风格内的细节执行目标**提供给生成环节，不绕过视觉规则服务，也不直接把本段当成独立生图 Prompt。
- R08 除既有 QA 外检查：角色边缘/局部结构、衣装与装备细节、接触关系、光影一致、前后层次、视觉重心、图文融合与可读性；任何与事实、Hard Lock 或视觉规范冲突的“增强”均不采用。
- 质感不足时优先定向修复局部细节和画面衔接，避免为了单个瑕疵无必要地重做整套海报；正式视觉判定仍由 VALIDATE_VISUAL 完成。

## 8. 文案与排版

- 固定文案必须逐字核对；生成文案须先审阅/批准再进入最终画面。
- 禁止随机文字、无来源数字、虚构标识、未经授权的 Logo、虚构机构/法规、错别字和不必要长段落。
- 文字面积与标题长度根据用途、语言、屏幕/印刷尺寸、警示等级和用户要求确定；不得把建议范围作为不变的硬性门槛。
- 安全/风险海报优先确保警示词、风险对象、正确动作和必要条件可读，不得为了减少文字而丢失关键安全信息。
- R08 中的视觉 QA 与 Text QA 是不同检查；任何一项 FAIL 都不能用另一项 PASS 抵消。

### 8.1 标题质感与减字策略（海报样张反馈补充）

本节仅针对原有画风内部的**标题视觉完成度和文字数量**，不引入新的风格、字体体系或版式模板；字体属性与最终质感由上级 VISUAL-DESIGN 在 R05 裁定。

- **先定文案、再做画面**：R04 形成逐字锁定的 `approved_copy` 与 `mandatory_copy`。对示范/提案类样张优先使用“一条主标题 + 至多一条必要辅助短句”；不自动添加顶部标语、图标旁说明、重复口号、年份、机构名称或设备上的随机文字。
- **安全信息例外**：当强制警示、法律/行业要求或用户明确文案需要更多文字时，优先采用信息分区或单独文字排版，不得为了降低乱码概率而删减必需事实。
- **建立标题层级**：至少明确主标题的视觉重心、词组主次、笔画粗细/字重差、前后遮挡、合理的字距行距、文字与人物的层次关系。标题不只是放大字号；可在已锁定画风与视觉规则允许时使用适量的明暗面、轮廓高光、轻微厚度、偏移投影等提升清晰度，但不得默认切换成三维字、霓虹字或其他风格。
- **减少无意义文字密度**：用人物动作、场景关系与已注册辅助图形传达非必要信息，避免用四五个说明图标重新复述主标题。文字密度以信息充分且可读为准，而非固定文字面积。
- **降低生字风险**：在宿主支持时，先生成不含文字的画面主体，再将已审定文字以可编辑、可控的文字图层排版；无法分层时，只生成少量且字形明确的固定短句，并逐字核对生成结果，不声称零乱码。
- **文字 QA 硬检查**：查漏字、错字、重复字、笔画断裂、伪汉字、标点、语义、字间粘连、边缘变形、错位、裁切与实际媒介缩略图可读性；任何关键标题错误均须修复后重新判定。修改文案会使相关排版、图像及 Text QA 证据失效。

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

v1.1.0 proposal changes:
- 明确区分 IP_PROPOSAL 与 INDUSTRY_CAMPAIGN，消除与 Master C POSTER 的边界冲突。
- 补齐 R00–R11 对接、Profile/R05/R06/R08、返工与完成状态合同。
- 将标题长度与文字占比从不明确的“规则/建议混合”改为可配置默认值。
- 将历史相似度、资产提交、独立 QA 的实际能力与文档定义分开声明。
- 不改变 Master 31 项矩阵、其它物料数量、IP Hard Lock 或行业事实权属。
