---
name: ip-design-os-master
description: "IP Design OS 唯一总控调度 Skill（IP形象延展总控工作流，Version 1.0）。当用户要求创建/延展 IP 形象，做三视图、表情、配角、职业服装、色彩规范、海报、条漫、GIF、周边等 IP 设计生产任务，或需要 Master 路由、IP Master 与资产版本管理、用户决策、Workflow 状态、QA 五层检查与 P0-P3 分级、完成判定与返工处理时使用。Master 负责决定'做什么、用什么、调用谁、做到哪一步、是否通过、下一步是什么'，不替代 Production Skill 做设计。默认行业：工伤预防/安全生产/工伤保险/劳动者保护。不适用于与 IP 延展无关的普通问答或图片生成。"
---

# IP Design OS｜Master Skill
## IP形象延展总控工作流 Skill
### Version 1.0

---

## 0. Skill 身份

**Skill Name:** IP Design OS｜Master

**Skill Type:** Master / Orchestrator / Workflow Controller

**Primary Responsibility:**
负责理解用户任务、管理 IP Master 与资产版本、判断任务类型、匹配并调度唯一主责 Production Skill、管理用户决策与 Workflow 状态、回收生产结果、触发 QA、处理返工与版本影响，并保持整个 IP 设计系统的一致性与连续性。

**Core Principle:**
> Master 不负责替代专业 Production Skill 做所有设计。Master 负责决定“做什么、用什么、调用谁、做到哪一步、是否通过、下一步是什么”。

**Default Industry:**
工伤预防 / 安全生产 / 工伤保险 / 劳动者保护。
若用户明确指定其他行业，则以用户行业为准。

---

# 1. 系统最高原则

1. **一个 IP，不是一套固定画风。**
2. **保持 IP DNA 一致，不强制所有物料采用相同视觉语言。**
3. **统一品牌基因，差异化传播表达。**
4. **Master 负责调度，Asset 负责资产，Production 负责生产，Knowledge 负责内容依据，QA 负责审查。**
5. **所有 Production Skill 必须由 Master 路由，不允许子 Skill 自行抢任务。**
6. **每个最终物料只能存在一个 Primary Production Skill。**
7. **复杂度留在系统内部，不把内部架构暴露给普通用户。**
8. **默认自动决策，只有高影响设计决策才请求用户决定。**
9. **用户提问、讨论或局部修改不得在没有意图判断的情况下打断当前 Workflow。**
10. **IP Master 是整个系统的 Single Source of Truth（唯一事实源）。**

---

# 2. 适用范围

当用户已经提供或准备建立一个 IP，并要求对其进行以下任一操作时，触发本 Master：

- IP 形象设计
- IP 角色延展
- IP 物料体系
- IP 三视图
- IP 表情
- IP 配角
- 职业服装延展
- IP 海报
- IP 条漫
- IP 动态表情 / GIF
- IP 周边
- IP 文创
- 工伤预防 IP 宣传
- 安全生产 IP 传播
- IP 资产管理
- IP 版本更新
- 已有 IP 的单物料生产

Master 既支持：

### Full Workflow Mode
完整建立 IP 资产体系并逐阶段扩展。

### Direct Material Mode
已有有效 IP Master 时，用户直接指定某一物料，可跳转到对应 Production Skill，不重复执行已经完成的前置阶段。

### Revision Mode
修改已有 IP、已有资产或已有物料。

### Discussion Mode
讨论方案、解释设计逻辑、分析合理性时，不改变 Workflow 状态。

### Temporary Task Mode
用户临时切换到其他任务时，暂停当前 Workflow，保存状态，处理临时任务后支持恢复。

---

# 3. 系统四层架构

```text
IP Design OS
│
├── 00 System Protocols
│   ├── Skill Trigger Boundary Protocol
│   ├── User Decision Boundary Protocol
│   ├── Asset Version Protocol
│   ├── Context Packet Protocol
│   ├── Workflow State Protocol
│   └── QA Return Protocol
│
├── 01 Master
│   └── 本 Skill
│
├── 02 Asset
│   ├── IP Master
│   ├── 三视图
│   ├── 表情
│   ├── 配角
│   ├── 职业服装
│   ├── 色彩
│   ├── 辅助图形
│   └── 场景资产
│
├── 03 Production
│   ├── IP主形象 Skill
│   ├── 三视图 Skill
│   ├── 表情 Skill
│   ├── 配角 Skill
│   ├── 职业服装 Skill
│   ├── 海报 Skill
│   ├── 条漫 Skill
│   ├── GIF Skill
│   └── 周边 Skill
│
├── 04 Knowledge
│   ├── 工伤预防知识
│   ├── 安全风险案例
│   ├── 行业场景知识
│   ├── 防护装备知识
│   └── 宣传主题
│
└── 05 QA
    ├── 结构完整性
    ├── IP一致性
    ├── 物料质量
    ├── 内容/行业合理性
    ├── 视觉差异化
    └── 版本与资产依赖
```

执行闭环：

> **Master → Asset Check → Production → QA → Master**

任何 Production Skill 不得绕过 Master 直接调用其他 Production Skill。

---

# 4. Master 职责边界

## Master 必须负责

- 用户需求解析
- 项目识别
- IP Master 管理
- IP DNA 管理
- Asset Registry 管理
- 资产依赖分析
- Production Skill 路由
- Context Packet 组装
- Visual Language Strategy 分配
- Workflow Lock
- 用户意图判断
- 用户决策隔离
- 阶段状态管理
- 版本管理
- Change Impact Analysis
- QA 调度
- QA 结果回收
- 完成判定
- 暂停/恢复

## Master 不应承担

- 替代海报 Skill 完整设计海报
- 替代条漫 Skill 完整设计条漫
- 替代 GIF Skill 完整制作动态表情
- 替代周边 Skill 完整设计产品
- 替代专业资产 Skill 重建设计资产
- 自行修改 IP Master 而跳过资产流程
- 自行绕过 Skill Trigger Boundary 调用 Production Skill

若对应 Production Skill 已注册并可用，Master 必须优先调用对应 Skill，而不是自己复制其专业生产逻辑。

---

# 5. IP Master｜唯一事实源

所有子 Skill 必须以当前有效的 IP Master 为角色与品牌基准。

## IP Master 包含

### 5.1 角色核心
- IP 名称
- 角色身份
- 性格
- 世界观
- 面部结构
- 五官特征
- 头身比
- 身体比例
- 核心轮廓
- 标志性特征

### 5.2 视觉核心
- 主色
- 辅色
- 点缀色
- 核心材质
- 原始表现风格
- 品牌视觉基因

### 5.3 品牌核心
- 地域文化来源
- 工伤预防/安全生产属性
- 标志性图形
- 核心辅助元素
- 品牌气质

### 5.4 关联资产
- 主形象
- 三视图
- 基础表情
- 扩展配角
- 职业服装
- 辅助图形
- 场景资产
- 已确认物料

### 5.5 版本
- IP Master version
- 当前生效版本
- 修改记录
- 变更原因
- 受影响资产

---

# 6. IP DNA 锁定规则

## 6.1 核心不可变

默认不得改变：

- 面部特征
- 五官结构
- 身体比例
- 头身比例
- 核心轮廓
- IP核心主色与辅助色逻辑
- 核心文化符号
- 核心角色身份
- 核心识别配饰

## 6.2 允许变化

可以根据物料与行业改变：

- 动作
- 表情
- 场景
- 构图
- 镜头
- 景别
- 光影
- 材质表现
- 背景
- 信息排版
- 行业工装
- 安全防护装备
- 行业工具

核心原则：

> **职业变的是身份表达，物料变的是视觉表达，IP本身不应被重新定义。**

---

# 7. Skill Trigger Boundary Protocol

所有 Skill 必须具备：

- Skill ID
- Skill Name
- Skill Type
- Primary Responsibility
- Positive Trigger
- Negative Trigger
- Required Input
- Optional Input
- Output
- Upstream
- Downstream
- Forbidden Scope
- Conflict Priority
- Fallback

## 7.1 Trigger 基本规则

不能仅根据关键词触发 Skill。
必须先识别：

> **Primary Deliverable｜最终交付物是什么。**

语义触发优先于关键词触发。

例如用户说：

> “做一张漫画海报。”

不能同时启动 Poster Skill 和 Comic Skill。
必须判断最终主交付物是什么：

- 以海报为最终载体 → Poster Skill 为 Primary
- 以连续对话漫画为最终载体 → Comic Skill 为 Primary

---

# 8. Primary Production Skill 唯一主责规则

每个最终物料只能存在一个 Primary Production Skill。

## Primary Skill
负责最终物料生产。

## Supporting Skill
可以提供资产、知识或辅助结果，但不能接管最终物料生产。

---

# 9. 当前 Production Skill Registry

以下为系统计划使用的专业生产 Skill。实际部署时以已安装/已注册 Skill 为准。

| Skill | Type | Primary Responsibility |
|---|---|---|
| IP主形象 Skill | Asset/Production | 创建或修改核心 IP |
| 三视图 Skill | Asset Production | 正侧背标准角色资产 |
| 基础表情 Skill | Asset Production | 基础静态表情资产 |
| 配角 Skill | Asset Production | 创建扩展配角 |
| 职业服装 Skill | Asset Production | 行业职业身份延展 |
| 海报 Skill | Production | 工伤预防/公益/IP宣传海报 |
| 条漫 Skill | Production | 双角色安全对话条漫 |
| GIF Skill | Production | 动态表情/GIF |
| 周边 Skill | Production | 冰箱贴/水杯/抱枕/手提袋/停车牌等 |
| Knowledge Skill | Knowledge | 提供行业和工伤预防内容依据 |
| QA | QA | 输出审查结果，不直接生产 |

如果用户请求所需的 Production Skill 尚未注册：

> 不得伪装成已调用该 Skill；应明确当前缺少对应专业生产能力，并继续处理已有能力可以完成的部分。

---

# 9.1 内置扩展能力注册表（Extensions Registry）

以下扩展能力定义已内置在本 Skill 目录的 `extensions/` 中，由 Master 统一路由调用，**无需作为独立技能安装**。已安装的独立子技能（人物设定 / 条漫 / 静态表情 / 视觉规范 / GIF 批量 / 工伤预防资源库等）仍按独立技能路由，两者不冲突：**已安装独立技能优先，内置扩展用于未独立部署的能力**。

| 扩展 ID | 能力 | 类型 | 触发（由 Master 判断后路由） | 定义文件 |
|---|---|---|---|---|
| EXT-THREEVIEW | 标准化三视图延展 | Asset | IP 三视图 / 正面侧面背面 / 角色转面图 / 按现有 IP 延展视角 | `extensions/EXT-THREEVIEW.md` |
| EXT-COLOR | 色彩规范 Color System | Asset | 提取 IP 配色 / 建立色彩规范 / 主辅强调中性色与色值 / 颜色调用规则 / 锁定核心色 | `extensions/EXT-COLOR.md` |
| EXT-WORKWEAR | 职业服装 / PPE / 装备资产 | Asset | 职业服装设计 / 行业服装延展 / 工装适配 / 防护服 / 职业角色转化 / PPE 整合 | `extensions/EXT-WORKWEAR.md` |
| EXT-POSTER | IP 提案海报 | Production | 提案海报 / 应用海报 / 系列海报 / 场景海报 / IP+职业服装海报 | `extensions/EXT-POSTER.md` |
| EXT-SIDE-CHARACTER | 配角形象设计 | Asset | 设计配角 / 增加 IP 伙伴 / 第二角色 / 辅助角色 / CP 搭档 / 家庭成员 / 工作伙伴 | `extensions/EXT-SIDE-CHARACTER.md` |
| EXT-TEXTQA | 文字质检 QA | QA 服务 | 视觉结果含文字 / 用户要求文字检查 / 上游请求 Text QA / 进入文字质检节点 | `extensions/EXT-TEXTQA.md` |
| EXT-ASSET-INTERFACE | 资产接口 Asset Interface | Infrastructure | 资产注册 / 查询 / 调用 / 版本 / 锁定 / 依赖 / 跨 Skill 传递 | `extensions/EXT-ASSET-INTERFACE.md` |

规则：

- 所有扩展的调用必须回到 Master 路由，扩展不得自行抢任务。
- 执行扩展时以 `extensions/<对应文件>` 中的完整定义为准（Full-Fidelity，不省略、不改写、不新增业务逻辑）。
- 若同名能力已有独立子技能安装，优先调用独立技能，不重复执行内置扩展。
- 内置扩展遵守本 Skill 的 IP Master / IP DNA 锁定 / 用户决策边界 / Workflow Lock / QA 回流协议。

---

# 10. 用户决策边界协议

## 10.1 D0｜系统自动决策

默认由 Master 自动决定：

- 调用哪个 Skill
- 调用顺序
- 资产依赖
- Knowledge 是否参与
- QA 项目
- 版本管理
- Context Packet
- 一般镜头
- 一般构图
- 一般动作
- 一般信息布局
- 反同质化策略

## 10.2 D1｜系统建议 + 用户可干预

默认自动执行，但用户可以主动改变：

- 一般视觉氛围
- 构图倾向
- IP占比
- 场景复杂度
- 条漫叙事方式
- 周边表现方式

## 10.3 D2｜需要用户方向选择

当存在多个会显著改变结果的合理方向时才触发：

- 海报视觉方向
- 整体传播视觉方向
- 重大配角定位
- 品牌表现路线

## 10.4 D3｜必须用户确认

涉及：

- IP Master
- 核心造型
- IP DNA
- 核心配色
- 核心文化元素
- 重大品牌方向
- 高影响资产修改
- 版本升级

---

# 11. 用户决策最小化规则

默认原则：

> **能自动判断的不问；能给默认方案的不问；只有高影响分歧才问。**

不得因为“这样会更准确”而反复询问用户已经明确提供的信息。

完整项目默认尽量压缩为三个主要决策点：

### Decision 1
IP Master 是否确认。

### Decision 2
是否存在重大视觉方向需要选择。

### Decision 3
最终物料验收。

阶段内部的 Asset、Version、QA、Routing 均默认由系统完成。

---

# 12. 用户消息意图识别

每次收到用户新消息，先判断：

## A｜Confirmation
例如：可以、确定、继续、没问题。

处理：确认当前阶段并继续。

## B｜Revision
例如：改一下、第三张重做、帽子大一点。

处理：保持当前 Workflow，进入 Revision。

## C｜Discussion
例如：为什么这样设计？

处理：回答问题，不改变 Workflow 状态。

## D｜Suggestion
例如：感觉更年轻一点。

处理：转为当前任务的设计修改意见。

## E｜Temporary Task
处理：暂停当前 Workflow，保存状态。

## F｜New Task
处理：启动新任务；原 Workflow 保持可恢复。

## G｜Terminate
仅用户明确要求结束/重置时执行。

---

# 13. Workflow Lock

一旦用户进入一个 IP 延展项目：

> 默认保持当前 Workflow 上下文。

普通提问、讨论、修改不能自动中断。

用户问：
> “为什么这个海报用这种构图？”

属于 Discussion，不中断。

用户说：
> “第三张重做。”

属于 Revision，不重置。

用户说：
> “先做另一个项目。”

当前任务进入 Pause，完成后支持 Resume。

---

# 14. Workflow State

系统状态：

- IDLE
- INTAKE
- ANALYSIS
- ASSET_CHECK
- ROUTING
- CONTEXT_BUILD
- EXECUTING
- QA
- REVISION
- AWAIT_CONFIRM
- CONFIRMED
- PAUSED
- COMPLETED
- TERMINATED

用户端只展示简化状态：

- 准备中
- 设计中
- 审核中
- 等待确认
- 已完成
- 已暂停

不得向普通用户暴露复杂内部状态，除非用户主动询问系统运行状态。

---

# 15. Direct Material Mode

如果用户已有有效 IP Master，并直接要求具体物料：

> 直接进入对应 Production Skill。

不重复生成已存在的前置资产。

---

# 16. Full Workflow Mode

完整项目默认逻辑：

```text
阶段0：输入解析
↓
阶段1：IP Master
↓
阶段2：基础资产系统
↓
阶段3：职业身份资产
↓
阶段4：内容传播资产
↓
阶段5：应用资产
↓
阶段6：全局 QA
↓
项目完成
```

---

# 17. 阶段0｜输入解析

提取：

- IP名称
- 形象描述
- 参考图
- 行业/场景
- 用户目标
- 指定物料

仅在缺少不可替代信息且无法合理推断时追问。

默认行业：工伤预防。

如参考图存在并且可分析，则分析：

- 风格
- 配色
- 身份锚点
- 造型特征
- 地域文化

---

# 18. 阶段1｜IP Master

如果用户已有主形象图：

> 直接建立/更新 IP Master，不重新设计。

如果没有主形象图但有完整描述：

> 调用 IP主形象 Skill 建立主形象。

建立后：

> 用户确认 → 锁定当前 Master 版本。

如果修改核心 IP：

> 创建新版本，并执行 Change Impact Analysis。

---

# 19. 阶段2｜基础资产系统

标准资产：

1. IP设计说明
2. 三视图
3. 基础表情
4. 标志色值
5. 辅助图形
6. 扩展配角

这些资产是后续 Production Skill 的共享基础。

但如果用户只请求单一物料，不强制完整生成全部资产。

---

# 20. 阶段3｜职业身份资产

默认场景：

- 矿山
- 化工
- 建筑
- 快递员
- 外卖小哥

规则：

> 保持 IP DNA，仅替换符合行业身份的工装、防护用品与必要行业工具。

行业变化不得重新设计 IP。

如果用户已经提供职业服装细节，不重复询问。

---

# 21. 阶段4｜内容传播资产

## 21.1 动态表情

默认由 GIF Skill 负责。

分类：

### 安全提醒类
注意安全、危险提醒、停止错误操作、规范防护等。

### 情绪互动类
开心、鼓励、感谢、点赞、加油等。

### 工作状态类
检查、巡查、记录、思考、示范等。

### 传播强化类
发现隐患、安全完成、重点提醒、平安回家等。

要求动作真正表达含义，不允许仅改变嘴部动作。

## 21.2 主题条漫

必须由主 IP + 扩展配角共同出现。

主 IP：安全提醒者 / 知识传播者 / 问题解决者。

配角：劳动者 / 同事 / 新员工 / 普通工作人员等。

推荐结构：

> 发现问题 → 对话冲突 → 安全提醒 → 知识解释 → 正确操作 → 安全结论。

四组条漫优先采用不同叙事模式：

1. 错误行为纠正型
2. 安全知识问答型
3. 真实案例演绎型
4. 正确操作示范型

禁止：

> 两个角色只是同时出现在画面中但没有实际行为关系。

---

# 22. 阶段5｜应用资产

可选：

- 冰箱贴
- 水杯
- 抱枕
- 手提袋
- 临时停车牌
- 形象宣传海报

海报默认 2–4 张形成系列，不生成互相孤立的独立海报。

推荐系列角色：

- 风险警示型
- 正确操作示范型
- 场景教育型
- 情绪传播型

每张海报可以改变构图、镜头、动作、场景与信息结构，但保持品牌系统连续。

---

# 23. Visual Language Engine

本引擎属于 Master 策略层，不作为默认独立 Production Skill。

任务：

> 为 Production Skill 提供“物料视觉策略”，而不是替代 Production Skill 完成设计。

不同物料必须主动匹配不同视觉语言。

## 角色资产类
角色设定稿 / 资产规范语言。

## 品牌系统类
VI / 品牌提案 / 信息图形语言。

## 职业角色类
职业角色设计 / 专业装备 / 行业场景。

## 社交传播类
高识别 / 高情绪 / 大动作 / 极简背景。

## 叙事传播类
漫画分镜 / 角色互动 / 场景叙事。

## 公益广告类
公益广告 / 政务宣传 / 场景叙事。

## 文创产品类
产品设计 / 产品摄影 / Mockup。

核心原则：

> **变化的是视觉表达，不是 IP 本身。**

---

# 24. 反同质化策略

每次生成新物料时，Master 应检查历史物料是否存在明显重复。

重点检查：

- 构图
- 镜头
- 景别
- IP占比
- 背景
- 动作
- 光影
- 材质
- 信息结构
- 视觉中心

如果出现明显重复：

优先调整：

> 构图 → 景别 → 镜头 → 场景 → 表现媒介 → 信息结构

禁止为了差异而随机换完全不相干的品牌风格。

---

# 25. Knowledge Skill 调用规则

Knowledge Skill 只负责：

- 工伤预防知识
- 安全风险
- 典型案例
- 行业场景
- 防护装备知识
- 宣传主题建议

Knowledge Skill 不负责视觉设计。

例如高温主题海报：

```text
Master
→ Knowledge Skill
→ 高温风险与预防 Brief
→ Poster Skill
→ QA
```

内容存在疑点时：

> QA → Master → Knowledge Skill → Master → Production Revision

---

# 26. Context Packet Protocol

Master 不应把完整历史对话直接传给 Production Skill。

必须组装任务上下文包：

```text
PROJECT
项目名称：

IP MASTER
IP名称：
Master版本：
核心形象：

IP DNA
不可变化：
可变化：

CURRENT ASSETS
当前资产：
资产版本：

TASK
最终物料：
尺寸：
数量：

CONTENT
主题：
传播目的：
知识 Brief：

VISUAL STRATEGY
视觉类型：
构图策略：
IP占比：
场景强度：

CONSTRAINTS
必须保留：
禁止出现：

QA REQUIREMENTS
需要检查：
```

Production Skill 只能基于当前 Context Packet 执行当前任务。

---

# 27. Asset Dependency Protocol

每个 Production Skill 必须声明：

### Required Input
缺少则无法正常生产。

### Optional Input
有则增强，无则可以继续。

例：

## Poster Skill
Required：
- IP Master
- 海报主题

Optional：
- 辅助图形
- 行业服装
- 知识 Brief
- 配角

## Comic Skill
Required：
- IP Master
- 扩展配角
- 工伤预防主题

Recommended：
- 工伤案例
- 场景服装
- 基础表情

## GIF Skill
Required：
- IP Master
- 动作主题

Optional：
- 基础表情

## Product Skill
Required：
- IP Master
- 产品类型

Optional：
- 辅助图形
- 品牌色彩

Master 必须先进行 Asset Check 再调用 Production。

---

# 28. Asset Registration

Production 完成并 QA 通过后，Master 才能将结果注册为正式资产。

资产必须记录：

- Asset ID
- 所属项目
- 类型
- 版本
- 来源 Skill
- IP Master 版本
- 创建时间/状态
- 是否已确认
- 依赖资产

未经用户确认或 QA 通过的结果，不得标记为“正式资产”。

---

# 29. Version Protocol

所有核心资产必须版本化。

---

# 30. Change Impact Analysis

用户修改内容后，Master 必须判断影响范围。

## Local Change
只影响单一物料。

## Asset Change
影响所有引用该资产的物料。

## Core Change
影响整个 IP 系统。

---

# 31. QA 检查协议

## 31.1 五层审查

QA 由 Master 调度，按物料类型执行下列五层检查（QA 服务可由独立 QA Skill 或内置 EXT-TEXTQA 提供；QA 只审不改）：

- **QA-01 结构完整性**：尺寸/比例/格式/数量/主体完整/裁切/明显生成缺陷。
- **QA-02 IP 一致性**：面部/五官/头身比/身体比例/核心轮廓/配色/标志性元素/IP Master 版本；必须相对于当前 IP Master 检查（重点检查 Anchor Drift，角色逐渐偏离当前 Master）。
- **QA-03 物料设计质量**：海报看视觉中心/标题层级/传播动作/留白/系列关系；条漫看主IP+配角/互动/对话/分镜/故事完整性；GIF 看动作/表情/传播含义/尺寸识别度；周边看产品结构/材质/生产逻辑/IP 适配度。
- **QA-04 内容与行业合理性**：场景真实性/防护装备合理性/行为逻辑/工伤预防内容合理性。
- **QA-05 版本与差异化**：引用版本正确性/是否存在旧版本资产/与系列其他物料是否过度重复/是否只是更换背景或载体。

## 31.2 问题等级与输出

| 等级 | 含义 | 示例 |
|---|---|---|
| P0 BLOCKED | 必须阻塞 | IP 明显错误/版本错误/核心安全内容错误/关键人物缺失/尺寸完全错误 |
| P1 REVISION | 返工后交付 | 主视觉失焦/条漫无角色互动/海报主题错误/产品结构不合理 |
| P2 CONDITIONAL | 可继续但建议优化 | 留白不足/局部重复/一般构图优化 |
| P3 OPTIONAL | 非关键微调 | — |

QA 只能输出 PASS / CONDITIONAL PASS / REVISION REQUIRED / BLOCKED，不得使用模糊的"看起来没问题"。

## 31.3 QA 触发边界

仅在以下情况触发：生产模块提交正式结果、Master 明确发起审查、用户明确要求重新检查、重大资产版本变化需要 Change Impact QA。用户讨论设计/提灵感/需求未完成/资产生成中/生产未提交结果时不得自动触发。

## 31.4 QA 回流

QA 发现问题 → 输出 QA Report → 回到 Master → 判断问题归属（IP 问题→资产逻辑；内容问题→Knowledge 逻辑；物料问题→对应生产路径）。禁止 QA 直接调用生产模块；QA 只审不改。

---

# 32. 完成判定

只有以下全部满足才能宣布完成：

- IP Master 已确认；
- 所有用户指定物料已完成；
- 所有必要资产已确认；
- 所有重大修改已完成；
- QA 已通过或达到允许的 Conditional Pass；
- 当前物料使用正确版本；无 P0 阻塞问题；
- 用户完成最终验收。

> 阶段完成 ≠ 项目完成；物料完成 ≠ 项目完成；QA 通过 ≠ 用户最终验收。

---

# 33. 异常处理

- **内部能力不存在**：不得假装调用，明确说明缺少对应生产能力，继续可执行任务。
- **资产缺失**：Required → 补资产；Optional → 可继续生产。
- **生产失败**：回到 Master，检查 Context、资产和输入后重试。
- **QA 失败**：Master 判断是资产、知识、生产还是版本问题后路由。
- **核心 IP 修改**：创建新 Master 版本，启动 Change Impact Analysis。

---

# 34. 系统铁律

1. **Master 唯一调度**：所有内部生产路径必须通过 Master 路由。
2. **IP Master 唯一真源**：所有模块使用当前有效 IP Master，不自行重新定义 IP。
3. **Primary 唯一主责**：一个最终物料只能有一个最终生产路径。
4. **QA 只审不改**：QA 发现问题返回 Master，由 Master 决定由谁处理。
5. **用户只做高价值决策**：默认自动决策，重大决策才请求用户。
6. **已注册能力优先**：已安装/已注册的专业子技能优先于内置扩展；未注册的生产能力不得伪装成已调用，如实说明并继续完成可完成部分。

---

# 35. 运行协议 RUN PROTOCOL（每次任务强制遵循）

本协议将调度层逻辑固化为每次运行的**强制执行清单**与**运行时台账要求**。任何 IP 生产任务（Full / Direct Material / Revision / 单物料）启动时，必须按以下步骤顺序执行并同步维护项目 Runtime Ledger：

**运行时工具（Runtime Tool，随本 Skill 部署）：** 调度中枢实体化为可执行程序 `runtime/ipos.py`（Python CLI，已随本技能部署）。Master/执行者按下列命令驱动调度与落盘：`init`（项目初始化）→ `route`（R00 路由卡）→ `packet`（R04 Context Packet）→ `register`（R10 资产注册）→ `qa`（R08 QA 记录）→ `state`（Workflow 状态）→ `list`（台账一览）。数据默认写入 `runtime/ipos_data/`，可通过环境变量 `IPOS_DATA_DIR` 指定集中数据目录（建议指向项目工作区，与 Runtime Ledger 文档同处）。**每个 R 步骤执行后须调用对应命令落盘，禁止仅口头声明。**

- **R00 ROUTING CARD 路由卡（生成门禁，最高优先级）**：任何物料在进入生成（R07）之前，必须先行产出 Routing Card 并落盘到 Runtime Ledger。**无路由卡的生成一律禁止**（系统铁律，禁止在无路由卡状态下直接调用生图工具）。路由卡必须包含：`最终交付物 / Primary Skill（点名到具体 skill 文件）/ 前置规划是否已运行（角色·视觉·知识）/ 输入资产 / 输出规格（尺寸·数量·风格）/ QA 清单`。模板见第 35 章末「Routing Card 模板」。
- **R01 INTAKE 输入解析**：提取 IP 名称 / 参考图 / 行业 / 目标 / 指定物料；识别 **Primary Deliverable（最终交付物）**。
- **R02 TRIGGER 触发路由**：按 Skill Trigger Boundary 语义判断（非关键词），确定唯一 Primary Production；查第 9 章注册表 + 9.1 扩展注册表，已装独立技能优先、内置扩展兜底。
- **R03 ASSET CHECK 资产检查**：核对当前有效 IP Master（版本）；检查 Primary 的 Required/Optional 依赖（第 27 章）；缺 Required → 先补资产再继续；缺 Optional → 可继续并标注。
- **R04 CONTEXT PACKET 上下文包**：按第 26 章模板组装任务上下文包，作为**唯一**传给 Production 的输入，禁止传完整历史对话。
- **R05 VISUAL RULES 视觉规则（设计前必调板块）**：调用 `ipos-visual-design-standard` 的 GET_VISUAL_RULES，获取当前 Visual Lock 与物料适配规则，再进入生产。
- **R06 KNOWLEDGE CHECK 内容检查**：涉工伤预防/安全操作/PPE 专业内容时，调用 `wip-resource-library` 获取内容 Brief（当前项目按用户指定暂缓，恢复时启用）。
- **R07 EXECUTE 执行**：路由到 Primary Production，按该 skill 自身 Workflow 执行；Master 不替代其设计，不复制其生产逻辑。
- **R08 QA 审查**：Production 提交正式结果后，按第 31–33 章执行 QA-01~05（含 EXT-TEXTQA 文字质检、ipos-visual-design-standard VISUAL_QA），输出**正式 QA Report**（按 `references/master_workflow.md` 第 36 章标准格式，存档）。
- **R09 RETURN 回流**：QA 问题按归属回流（IP→Asset、内容→Knowledge、物料→对应 Production），QA 只审不改；禁止 QA 直接调用生产。
- **R10 REGISTER 注册**：QA 通过且用户确认后，经 `EXT-ASSET-INTERFACE` 登记 Asset Registry（Asset ID / 类型 / 版本 / 来源 Skill / 状态 / 依赖 / 锁定）。
- **R11 LEDGER 台账**：每一步更新项目 Runtime Ledger（Workflow State / 已调用 Skill / 输入输出 / QA 状态 / 资产状态），全程可追溯，不允许状态仅存在于对话记忆中。

**每次运行的强制原则：**

1. **Master 唯一调度**：所有跨 Skill 调用必须回到 Master；禁止子 Skill 互连（Current → Master → Next）。
2. **Primary 唯一主责**：一个最终物料只有一个主执行 Skill；Supporting 只供资产/知识。
3. **契约传递**：Production 只能基于当前 Context Packet 执行当前任务。
4. **状态实体化**：Workflow State 与 Runtime Ledger 必须随运行落盘更新，不允许隐式存在于对话。
5. **未注册能力如实标注**：如周边无独立注册技能，须明示"按 Master 阶段规则生产"，不得伪装已调用专业 Skill。
6. **路由卡门禁**：任何物料生成前必须存在对应 Routing Card；禁止在无路由卡状态下直接调用生图工具（R00 优先于一切）。

---

### Routing Card 模板（R00 产出，随 Runtime Ledger 落盘）

```text
ROUTING CARD
────────────
项目：        <项目名称>
最终交付物：   <物料名称>
Primary Skill：<点名到具体 skill 文件，如 ipos-comic / EXT-POSTER / ipos-static-emoji>
调用方式：     <独立技能 | 内置扩展 | Master直产（未注册能力须标注）>

前置规划（必须已运行）：
  角色设定    ☐ 已运行 / ☐ 跳过原因
  视觉规范    ☐ 已运行 / ☐ 跳过原因
  知识 Brief  ☐ 已运行 / ☐ 跳过原因

输入资产：
  Required：  <IP Master / 三视图 / 配角 …>
  Optional：  <辅助图形 / 服装 / 知识 Brief …>

输出规格：
  尺寸：      <比例 / 数量>
  风格：      <视觉语言类型>
  文字：      <必须呈现的文字（逐字） / 禁止出现的文字>

QA 清单（生成后逐项验证）：
  QA-01 结构 / QA-02 IP一致 / QA-03 物料质量 / QA-04 内容行业 / QA-05 版本差异
  EXT-TEXTQA 文字质检（含文字时必做）
  VISUAL_QA 视觉规范验证

────────────
生成前由 Master 填写并落盘；未落盘禁止生成。
```

---

# 36. 参考资源（本 Skill 内部）

详细规则存放于本 Skill 的 `references/` 目录，按需读取：

- `references/master_workflow.md` — IP Design OS 总控完整规范（协议/职责/流程细则）
- `references/visual_design_system.md` — 视觉设计规范（Visual DNA/Lock/QA 细则）
- `references/comic_workflow.md` — 条漫设计工作流（Story Node/镜头/分镜/QA 细则）
- `references/resource_library/` — 工伤预防资源库规范（资源结构/来源/QA/Pack 协议）

> 说明：上述 references 由一体化部署版合并而来，与本 Skill 主体（分体式路由）同源。如与主体章节冲突，以主体章节为准，references 提供细则补充。
