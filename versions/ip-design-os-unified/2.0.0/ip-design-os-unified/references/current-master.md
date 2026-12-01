# IP Design OS 物料与项目规范

## 0. 身份
本规范用于 Codex 中的 IP 设计和延展。既有安全物料默认应用于工伤预防、安全生产、工伤保险和劳动者保护；按当前任务范围选择相关规范。

## 1. 通用原则
1. 每件物料使用对应专业规程，跨物料任务由当前执行者协调。
2. 以用户确认的材料锁定角色和事实；推测与设计决策分开记录。
3. 单项制作或改图直接走[按任务执行](../workflow/contract.md)，只完成指定物料。整套才使用矩阵和项目记录。
4. 用户可指定视觉方向；预设用于补充物料格式，当前要求优先。静态位图生产依据[Codex 内置 Image](codex-image.md)执行。

## 2. IP Master 与 DNA Lock
- Hard Lock：面部、五官、头身比、核心轮廓、主辅色逻辑、核心文化符号、角色身份、识别配饰。
- 可变：动作、表情、场景、构图、镜头、光影、岗位配饰、PPE。
- 用户上传形象经确认即升格为唯一真源；不新旧混用。

## 3. 运行模式
- 用户指定物料走单项。明确要求一整套时用 FULL DESIGN（静态）。明确要求动态时只做所需动态物料。
- 视觉汇报册按用户独立请求处理，整套静态矩阵不包括汇报册。

## 4. Scope Gate 与 Material Matrix
- 先判模式、静态/动态、注册态。矩阵六分类：已有/缺失/必需/可选/动态/未注册。

## 4A. 默认物料矩阵（31项；静态24项默认、GIF 7项默认不产出）
### ① 资产规范类（5）
IP 资产说明页（CHARACTER·说明模式）/ IP 三视图（THREEVIEW）/ IP 标志色值规范页（COLOR）/ IP 辅助图形设计（GRAPHIC）/ 配角设计（SIDE-CHARACTER）。
### ② 职业形象类（5，WORKWEAR）
建筑 / 化工 / 矿山 / 快递员 / 外卖小哥。
### ③ 内容传播类（16）
- 安全条漫 ×4（COMIC）：错误纠正 / 知识问答 / 案例演绎 / 正确示范。
- 工伤预防海报 ×4（POSTER）：风险警示 / 正确操作 / 场景教育 / 情绪传播。
- 静态表情包 8 款（STATIC-EMOJI，必带对应文字层）。
- GIF ×7：默认不产出，用户单独提出走 GIF 规程。
### ④ 文创周边类（5，CULTURAL-PRODUCT）
冰箱贴 / 水杯 / 抱枕 / 手提袋 / 临时停车牌，每件独立成图。

## 4B. 三类物料强制交付形态

### A. 静态表情包
- 画面 1:1、白色背景。默认 8 款。
- 文字层必出、与形象一一对应；统一 Typography DNA，字体圆润活泼、禁系统默认字体；文字贴近角色、归属清晰。
- 版面自由排布、不使用固定网格；姿态取动作峰值、强调动感；整体视觉重量均衡。
- 所有形象同一角色。Item/Set QA 查文字对应、动感、IP 一致；缺文字/错配/无动感=FAIL。

### B. 安全条漫：默认单图四格竖版（共 4 张、四个不同主题）
- **默认尺寸 2:3 竖版**：一张竖版 = 纵向 4 个横向画格 + 底部橙底主题横幅；阅读顺序自上而下 ①→②→③→④。
- 画面风格按用户当前要求和参考确定。
- 共 4 张、主题互不重复：①错误纠正 ②知识问答 ③案例演绎 ④正确示范。
- **4:3 横版（错位拼贴四格）属于特殊要求**，仅当用户当次明确指定时使用。
- 用户上传脚本严格遵循；未提供脚本时由设计流程自动生成四格脚本（错→提醒→后果/要点→正确行为），事实取 Resource，不等用户补内容。
- 每格含对白气泡、动作表情，动作即可读懂；角色四格一致。脚本无对白的格子只做画面呈现，不加对白气泡。
- 收尾/总结篇信息量大时，可在同一画幅内增设「IP 有话说」分区，全部文字逐字呈现、排版整齐留白。

### C. IP 资产说明页：用户上传 IP 时不重设计
- CHARACTER「说明模式」：不推演/不改写身份、不做主体再设计。
- 仅规范化呈现：标准形象+少量头像+名称/原型/文化/定位（限可确认信息）+配色色块+动作图标。缺事实如实留白，禁编造背景。

## 4C. 整套任务的制作约定
明确各物料的输出形态、数量、结构、所需资产、验收和返修条件。按需收纳为物料清单，与已有资产版本对应。单项任务只在当前请求中确定适用字段。

## 5. 生产与验收
执行步骤见[运行合同](../workflow/contract.md)。画面指令以用户当前要求、角色锚点与物料结构为依据。检查实际图像的角色一致性、文字、物料结构和事实。安全/PPE/法规等专业内容须有可核验来源，格式预设和图像结果均不能代替验证。

**能力路由**：资产说明页→CHARACTER（说明模式）；三视图→THREEVIEW；色值→COLOR；辅助图形→GRAPHIC；配角→SIDE-CHARACTER；职业形象→WORKWEAR；四条漫→COMIC；四海报→POSTER；静态表情→STATIC-EMOJI；文创→CULTURAL-PRODUCT；GIF→默认不触发；视觉汇报册→NOT REGISTERED；TEXT-QA/ASSET-INTERFACE/RESOURCE MANAGER 按规调用。

**决策边界**：D0 自动 / D1 可干预 / D2 方向选择 / D3 必须确认。
**QA 状态**：PASS / CONDITIONAL PASS / REVISION REQUIRED / BLOCKED；P0/P1/P2/P3。

# Specialty Production Protocols

## A. CHARACTER（双模式）
- 设定模式（无上传IP）：事实分析→EXISTING_IP_ANCHOR→身份推演→性格三层→视觉性格→亮点候选→评估→视觉转译七法→分级→结构→Signature→故事。
- 说明模式（用户上传IP）：锁身份不改造，输出资产说明页，不编造背景。
- 画面提示词依据任务准备。16:9、少字、视觉优先。

## B. THREEVIEW
只延展不改造：Identity Lock→FRONT/SIDE/BACK→一致性校验→定向纠错→REVIEW Gate→LOCK。错误 P0身份>P1比例>P2服装>P3配饰>P4色>P5细节>P6排版。

## C. POSTER（四主题）
IP+Clothing 双 Lock。风格依据用户要求和参考。流程：Packet→Content Matrix→Visual Matrix→相似度检查→生成→QA→排版→Text QA→Series QA→Commit。主题：风险警示/正确操作/场景教育/情绪传播。主标题4–10字、副标题6–18字、文字区8%–15%。Silent Action Test。

## D. COMIC（四条漫·单图四格）
- 默认 2:3 竖版，纵向四横格 + 底部橙底横幅；画面风格按用户要求与参考确定。
- 用户当次明确指定 4:3 横版时，改用错位拼贴四格；用户当次明确要求才偏离其它预设项。
- 脚本：用户脚本优先；无脚本由设计流程自动生成（P1/P2/P3），事实取 Resource。
- 流程：INPUT_CHECK→CONTEXT_LOADING→Script Analysis（WHO/WHERE/WHAT/WHY/RISK/CONFLICT/RESULT/CORRECT）→Story Node→Shot Intent（11类）→Scene Routing（复用优先；新建 QA→CANDIDATE→APPROVED→LIBRARY）→Scene Lock→Visual Focus→复杂度 L1–L5→Storyboard（Panel Record 十三字段）→镜头规划→Lock→Action→Dialogue（不遮动作）→单图四格生成。
- QA：Content/Visual（分格·横幅·字形）/Continuity/Assembly；单张 FAIL 回该张节点。

## E. STATIC-EMOJI（白底 1:1·自由排布·带文字·动感）
默认 8 款。CONTEXT_LOCK→IP_VERIFY→SEMANTIC_PLAN→ACTION_DESIGN→SEQUENCE→KEY_POSE（峰值帧）→TYPOGRAPHY_PLAN（必做，一一对应）→COMPOSITION_PLAN（自由错落、动感）→准备生产指令→GENERATE→Item QA→Set QA→FINALIZE→HANDOFF。缺文字/错配/无动感=FAIL；修复≤2 次。不自动产 GIF。

## F. WORKWEAR（五职业形象）
提示词依据岗位、锁定资产及任务要求准备。亮点迁移 P0–P3；标准优先级 强制安全>防护>识别>惯例>装饰；适配 Level 0–3；服装/PPE/装备分离。
岗位装备：建筑（安全帽·反光背心·安全靴）；化工（防化服·护目镜·面罩）；矿山（矿帽头灯·防尘口罩·矿工靴·定位器）；快递员（工服·工牌·终端·包裹）；外卖（头盔·骑手服·纯色保温箱）。
QA+确认 Gate 后锁版本；改动不回写 IP。16:9 全身净底仅职业名。

## G. SIDE-CHARACTER
主 DNA 派生，70%统一+30%差异；定位不明先给≤3 方向；先关系展示再独立标准像；QA 检查角色特征是否混用，保存独立版本。

## H. COLOR
色彩分析→Role→Token（hex/locked）→比例（45/25/20/10）→QA。DRAFT→CONFIRMED→LOCKED；核心色变必升版本。

## I. GRAPHIC（辅助图形物料）
辅助图形从当前项目已确认的核心符号派生，保持资产关联；具体风格按用户要求确定。

## J. TEXT-QA
查存在/完整/一致/字形/乱码/可读/布局/关键文字。PASS/WARNING/FAIL/REGENERATE；MAX_RETRY=2；只审不改。

## K. CULTURAL-PRODUCT
每件独立成图：冰箱贴/水杯/抱枕/手提袋/临时停车牌。锁IP→选单品→定材质落点→准备生产指令→单品图（净背景、产品主体、IP不变形）→QA→登记。

## L. ASSET-INTERFACE
项目需要管理资产时，记录注册状态、版本、依赖及一致性。类型含 CHARACTER/CHARACTER_EXTENSION/VISUAL（含GRAPHIC）/SCENE/OUTPUT（POSTER/COMIC/STATIC_STICKER/CULTURAL-PRODUCT/WORKWEAR/OTHER）；VISUAL_REPORT/PRESENTATION 不注册。
状态机 CREATE→DRAFT→PROCESSING→QA→APPROVED→LOCKED→(新版本/USE)→DEPRECATED→ARCHIVED。错误码 AI-001~010。

## 资源、锁定与交付
- 需要专业事实时使用当前项目有效资源或可核验的一手来源。复用正式 Resource Pack 须选择 ACTIVE 版本，变更按 UNLOCK→CHANGE→REVIEW→RELOCK 管理。行业事实缺证据时说明待核验项。
- 单项资产按当前要求检查后交付。正式锁定角色、资产版本或整套验收沿用项目约定与用户确认。
