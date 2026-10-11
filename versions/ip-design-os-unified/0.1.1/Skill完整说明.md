# IP Design OS 一体化Skill完整说明（去案例版）

打包版本0.1.1；当前方法论Master v2.3.0；物料矩阵采用用户确认的24项静态＋7项按需GIF。具体案例来源、角色特征、历史项目记录与案例展示已从本版移除，§M通用视觉预设保留。原始ZIP和原Lovart.txt没有改写。

## 1. 能力定位

将已有或正在建立的IP转化为可复用标准资产、职业形象、宣传内容与文创设计，并管理角色身份、视觉语言、专业资源、质量、版本和验收。对外一个Skill入口，对内按任务加载完整专业规程。

FULL DESIGN默认仅静态；SINGLE TASK只做指定物料及必要上游；DYNAMIC TASK必须来自明确动态请求。已有合格资产复用，不因为进入Full就重复制作所有内容。普通讨论不启动生产，修订记录变更和影响范围。

## 2. 组织架构

| 模块 | 负责什么 | 权属边界 |
|---|---|---|
| Master | Scope、矩阵、路由、主责、状态、版本、冲突、验收 | 不替代专业生产规程 |
| Asset | IP Master、DNA、三视图、工装、配角、颜色、场景、注册与依赖 | 不私自改角色锁或事实 |
| Production | 根据当前任务与完整规程生产物料 | 一个最终物料只有一个Primary |
| VISUAL-DESIGN | 视觉规则、辅助图形、Profile驱动Prompt、美学QA | 不改变专业能力、角色身份或事实 |
| Resource | 来源、ACTIVE审核、资源Pack、风险和内容事实 | 不直接接管视觉生产 |
| QA / Watchdog | 质量结论、顺序证据、违规阻断、回流 | QA只审不改，修正交回Master |

## 3. 专业生产能力

| A–M | 能力 | 主要结果 |
|---|---|---|
| A CHARACTER | 双模式人物规程：无上传锚点时设定；上传IP时说明、锁身份、不编背景 | Spec/DNA/Lock或16:9资产说明页 |
| B THREEVIEW | Identity Lock、正侧背延展、一致性与定向修正 | 标准三视图与锁定版本 |
| C POSTER | 四主题内容/视觉矩阵、双Lock、系列差异、文字与视觉QA | 风险警示/正确操作/场景教育/情绪传播海报 |
| D COMIC | 脚本分析、Story Node、Shot Intent、场景、13字段分镜、动作对白、连续性 | 默认四张异主题、每张2:3单图四格条漫 |
| E STATIC-EMOJI | 八款动作语义、峰值、Typography DNA、自由排布、Item/Set QA | 1套8款、1:1白底、对应文字层 |
| F WORKWEAR | 五职业、服装/PPE/装备分离、身份和亮点适配 | 五职业全身视觉资产 |
| G SIDE-CHARACTER | 主DNA派生、关系展示、差异化、污染检查 | 配角关系展示与标准像 |
| H COLOR | Role/Token、颜色比例、版本与锁 | 色值规范和可调用规则 |
| I VISUAL-DESIGN | 13维视觉DNA、四种模式、辅助图形、Prompt Engineering与视觉判断 | Visual Spec、规范Prompt、Visual QA |
| J TEXT-QA | 文字存在、完整、一致、字形、乱码、可读、排版检查 | 逐项问题、定位和质量结论 |
| K CULTURAL-PRODUCT | 五单品分别制作、材质落点、IP适配和QA | 五件独立文创图像 |
| L ASSET-INTERFACE | 身份、版本、状态、依赖、锁及Profile注册管理 | 资产合同、Registry及调用记录 |
| M COMIC STYLE | 条漫默认预设，作为视觉模块内规则 | 稳定的版式、装饰、景深、文字和角色引用纪律 |

动态能力保留逐原图Motion Job、语义动作、身份/文字/构图/身体边界/动画语言锁、循环、转换压缩、逐Job QA与最多两次修正；不作为静态生产后的自动接续。

原包中的配图、摄影抽象、通用贴纸、meme套包、知识沉淀和技能工程能力仍按需保留，不进入默认主矩阵，不因工具相似就接管IP海报或条漫。视觉汇报册未注册，不默认生产或统计；后续明确要求时先单独注册。

## 4. DNA Lock与视觉规范

IP Master是当前项目唯一真源，信息分FACT/INFERENCE/DESIGN_DECISION/LOCKED。上传角色经确认锁面部、比例、轮廓、角色身份、主辅色逻辑、文化符号与识别配饰。动作、表情、场景、构图、镜头、光影及符合岗位要求的装备可按合同变化。

§M没有固定案例人物。主角色引用当前项目已确认Hard Lock，固定配角引用登记三视图；群演保持可识别差异。

通用条漫预设保留：2:3竖版四横格纵排、橙底知识横幅、精致动画/日漫感插画、克制集中线/速度线/闪光/网点、主体与剧情焦点清晰而次要屏幕虚化、对白不遮动作、无对白格不加气泡、脚本文字逐字、无脚本外额外文字、未知电话日期不编造、信息量大时可增同画幅总结分区。4:3横版及其它排布/风格只有用户当次明确要求时采用。

若当前已确认Visual Lock与默认预设有实质冲突，需记录冲突和授权变更，不静默切换。视觉表达损害警示功能或专业正确性时执行方可以拒绝，回Master处理。

## 5. Production Profile与提示词机制

每个Execution Skill注册并维护Profile：skill_id/version/material_type、输出形态、叙事结构、Required/Optional资产、QA/retry/stop、禁止项、所需视觉维度。

它只能登记规程已有要求，不能删改Trigger、Boundary、Workflow、State、QA、Retry、Stop、Output和Forbidden。默认值、不可变边界和运行参数要区分；用户允许的尺寸变更不自动等于能力被改写。

R05执行Profile校验→GET_VISUAL_RULES→BUILD_PRODUCTION_PROMPT。Prompt有STYLE/SKILL/TASK/OUTPUT四层，组织为ROLE、MISSION、SOURCE PRIORITY、VISUAL DIRECTION、ASSET RULES、EXECUTION WORKFLOW、DECISION RULES、FORBIDDEN ACTIONS、QA、FAILURE/RETRY、HUMAN REVIEW、STOP、OUTPUT十三段。Prompt只表达能力，不成为能力源。十项回归变化转人工，不自动发布。

## 6. 工作流程与状态

Scope Gate→Material Matrix→R00→R01→R02→R03→R04→R05→R06→R07→R08→R09→R10→R11→COMPLETE。

| 门 | 检查或产物 |
|---|---|
| R00 | 完整Routing Card、主责/版本/触发/资产/输入/输出/Workflow/QA/Stop；PASS才可继续 |
| R01–R04 | Intake、唯一Primary、资产及当前锚点、Context Packet |
| R05 | Profile齐全、视觉规则、规范Prompt和回归 |
| R06 | 需要的专业事实来自ACTIVE资源并已核验 |
| R07 | 前置PASS后按专业流程实际生产 |
| R08 | 结构/IP与视觉/物料/内容行业/版本五层QA，独立VALIDATE_VISUAL和专项文字检查 |
| R09 | 问题定向回流；正常结果记录无需返工，不跳过检查 |
| R10–R11 | 注册资产和版本，保存全过程台账 |

Watchdog记录Current/Completed/Next/Blocked/Reason/Retry，阻断越级、缺Profile、缺规范Prompt和原始描述直产。没有源规定的定时或超时配置时不自行增加后台任务。

失败保存有效文件、具体原因、恢复节点和重试预算。修订导致的事实、资产、Prompt或文件变化使相关旧QA失效。模块有自己的子状态和停止条件，不能用总状态覆盖专业锁。

## 7. 物料矩阵与实际交付

5项基础资产＋5项职业＋4张条漫＋4张海报＋1套表情＋5件文创＝24项静态；另7项GIF按需，总计31。八款表情是一套物料；款数、物料数、文件数分别登记。源未给定七个GIF固定语义，由动态需求和源图确定。

前台交付真实图像/GIF及必要预览；后台保存Profile、DNA/锁、颜色规则、Context、Prompt、分镜/Motion、QA、Asset Registry、Resource Pack、版本及台账。文创效果图不是可制造文件，图像方案不是自动可编辑PPT。

完成要求规定物料齐、R08 PASS、R10/R11完整、无P0和用户验收。模块自动完成与项目最终确认分别记录，不重复询问已有确认。Conditional等过程结论不能无条件变为最终完成。

## 8. Resource Governance

只用ACTIVE；需要资源但没有ACTIVE则R03/R06阻断。Pack变更UNLOCK→CHANGE→REVIEW→RELOCK。来源、可信度、追溯、用途和Usage Test都要核对；不把未知事实当事实，不把REVIEW或APPROVED静默升级。

资源治理规范存在，但实体数据和后端不因文字文件出现而自动可用。岗位装备清单不替代实际风险和用途审核。高风险事实或来源冲突提升人工。

## 9. 12条核心约束

1. Master唯一调度、当前IP真源、唯一Primary；QA只审不改。
2. 画面生产先Profile、视觉规则、规范Prompt；美学检查由视觉接口执行。
3. Profile不能改变专业能力；视觉要求损害功能时拒绝并升级。
4. 上传IP锁身份，只做说明，不编背景或重设计。
5. 表情白底、1:1、对应文字、自由排布与动作峰值。
6. 条漫默认2:3四横格加橙横幅，Full四异主题；无脚本由流程建立，特殊要求当次明确。
7. Scope与矩阵先行，合格资产复用。
8. R00和前置/QA门不跳；返工定向；注册和台账缺失不完成。
9. Watchdog保护，Full仅静态，动态明确请求，汇报未注册。
10. 五文创单品、五职业、四海报与四条漫按当前矩阵执行。
11. 物料、正式QA、注册、台账、问题处理和验收共同决定完成。
12. §M保留通用默认预设，用户当次明确要求才能偏离，预设更新来自USER授权。

## 10. 当前成熟度

当前是完整规则与引用整合候选。文件校验、规则逐项对照及旧局部CLI回归可以实测；完整R00–R11自动守卫、Profile实际注册、接口真实行为、图像/视频生产、视觉/文字QA和目标应用发现/触发仍需真实验证。旧辅助脚本不等于完整新版执行引擎。SEH结果单独报告，不将结构PASS写成生产PASS。
