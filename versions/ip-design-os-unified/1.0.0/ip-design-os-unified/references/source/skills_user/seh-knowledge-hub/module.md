---
name: seh-knowledge-hub
description: "个人 AI 设计知识中枢（Personal AI Design Knowledge & Workflow Hub）。当用户需要沉淀个人设计经验、AI工具、Prompt、Workflow、Skill工程规范、项目资产与知识沉淀，或涉及 Skill 撰写与工程、Runtime Observability、Workflow Lock、Master/Production/QA Skill 规范、Skill 版本管理等系统级知识时使用。构成个人 AI Design OS 的知识与工程总纲。"
---

# AI设计工作知识中枢

> Personal AI Design Knowledge & Workflow Hub  
> 状态：v1.0｜基础架构已建立  
> 核心目标：把个人设计经验、AI工具、Prompt、Workflow、Skill、项目资产和知识沉淀连接起来，逐步形成个人 AI Design OS。

---

## 01｜总架构

```text
AI设计工作知识中枢
│
├── A｜Skill 撰写与 Skill 工程
│   ├── Skill Engineering Standard
│   ├── Runtime Observability
│   ├── Workflow Lock
│   ├── Master Skill
│   ├── Production Skill
│   ├── QA Skill
│   └── Skill版本管理
│
├── B｜普通对话与短期生图
│   ├── 普通设计问题
│   ├── 临时方案讨论
│   ├── Prompt生成
│   ├── 图片生成/修改
│   └── 灵感探索
│
├── C｜阶段解析
│   ├── 项目复盘
│   ├── 问题分析
│   ├── 方法提炼
│   ├── Prompt提炼
│   ├── Workflow提炼
│   └── 经验 → 知识
│
└── D｜整体 AI 设计工作系统
    ├── Personal Design OS
    ├── Project System
    ├── Knowledge System
    ├── Skill System
    ├── Asset System
    ├── AI Tool System
    ├── QA System
    └── Long-term Evolution
```

---

## 02｜四大模块定位

| 模块 | 名称 | 核心作用 |
|---|---|---|
| A | Skill撰写与Skill工程 | 把设计工作工程化为可执行Workflow |
| B | 普通对话与短期生图 | 处理日常、临时、探索型设计任务 |
| C | 阶段解析 | 把项目经验转化为方法和知识 |
| D | 整体AI设计工作系统 | 把A/B/C整合成个人Design OS |

---

# A｜Skill撰写与Skill工程

## A.1 Skill Engineering Standard

所有正式Skill原则上包含：

```text
Identity
Trigger
Input
Analysis
Workflow
State
Workflow Lock
Runtime
Output
QA
Error Handling
Iteration
Version
```

### 标准执行链

```text
需求解析
↓
输入定义
↓
任务分析
↓
Workflow规划
↓
状态初始化
↓
阶段执行
↓
QA
↓
输出
↓
记录
↓
迭代
```

---

## A.2 Runtime Observability

让用户始终知道Skill运行到哪里。

### 状态

```text
IDLE
↓
INITIALIZING
↓
INPUT_CHECK
↓
ANALYZING
↓
PROCESSING
↓
GENERATING
↓
QA
↓
OUTPUT
↓
COMPLETED
```

### 异常状态

```text
WAITING_INPUT
BLOCKED
ERROR
NEEDS_REVISION
```

### Runtime应显示

- Current Skill
- Current Stage
- Progress
- Input Status
- Output Status
- QA Status
- Error / Block Reason

---

## A.3 Workflow Lock

```text
任务启动
↓
确定Workflow
↓
锁定当前阶段
↓
执行
↓
QA
↓
进入下一阶段
↓
Workflow完成
↓
解除Lock
```

用户中途提出新要求时：

```text
新需求
├── 不影响当前阶段 → 记录
├── 影响当前阶段 → 暂停并重新分析
└── 完全改变任务 → 新建任务
```

---

## A.4 Master Skill

```text
用户需求
↓
需求识别
↓
任务分类
↓
判断是否调用Skill
↓
Skill选择
↓
Workflow启动
↓
Runtime监控
↓
输出管理
↓
QA
↓
结果归档
```

## A.5 Production Skill

```text
Production Skills
├── IP设计
├── 海报设计
├── 条漫设计
├── 长图设计
├── 主视觉
├── 信息图
├── 插画
├── GIF / 动态表情
├── 三视图
├── 文创
└── 其他物料
```

原则：

> 每一种稳定、重复、可标准化的设计生产任务，都可以逐步独立为一个Production Skill。

---

# A.6 已建立的重点Skill

## IP形象延展工作流

```text
IP信息采集
↓
IP定位
↓
角色分析
↓
主形象
↓
三视图
↓
基础表情
↓
色彩系统
↓
辅助图形
↓
扩展配角
↓
职业服装
↓
动态表情
↓
主题条漫
↓
QA
```

### 主要输出

- IP设计说明
- 三视图
- 基础表情
- 标志色值
- 辅助图形
- 扩展配角
- 矿山/化工/建筑/快递/外卖等职业服装
- 16–24个动态表情
- 4组主题条漫

---

## IP汇报方案Skill

### 页面规则

- 16:9
- 无页码
- 不设置传统目录页
- 固定标题层级
- 固定视觉锚点
- Workflow Lock
- Progress Bar
- 动态表情页面允许独立动效
- 其他页面保持稳定版式

### 核心流程

```text
IP信息
↓
设计策略
↓
角色设计
↓
三视图
↓
表情
↓
色彩
↓
辅助图形
↓
服装
↓
配角
↓
应用
↓
动态表情
↓
条漫
```

---

## GIF / 动态表情Skill

### 输入

- 用户上传的静态表情图
- 允许一次上传全部或部分图片
- 不要求一次性上传完整素材

### 输入规范

```text
透明背景
1:1
PNG
```

### 输出规范

```text
透明背景
1:1
GIF
```

不输出MP4。

### 工作流

```text
静态表情
↓
语义识别
↓
文字识别
↓
情绪分析
↓
动作需求分析
↓
动作匹配
↓
动态设计
↓
生成
↓
一致性检查
↓
GIF输出
```

### 核心原则

- 动作优先
- 动作服务于文字和情绪
- 身体动作必须有明显动态感
- 不使用无意义光效
- 保持IP一致性
- 半身输入不强行生成下半身

---

# B｜普通对话与短期生图

适用于：

- 临时设计问题
- Prompt生成
- 单张图片
- 图片修改
- 灵感讨论
- 风格探索
- 临时排版
- 快速方案

原则：

```text
快速
↓
灵活
↓
不强制Workflow
↓
不强制长期沉淀
```

但如果发现某项工作具有重复性：

```text
B类任务
↓
发现重复问题
↓
进入C阶段解析
↓
判断是否值得Skill化
↓
进入A
```

---

# C｜阶段解析

> 经验提炼层

## C.1 核心闭环

```text
真实项目
↓
普通对话 / AI协作
↓
发现问题
↓
解决问题
↓
结果
↓
复盘
↓
方法提炼
↓
知识
↓
Workflow
↓
Skill
```

## C.2 项目复盘

记录：

- 项目目标
- 项目背景
- 使用工具
- 使用AI
- Prompt
- 过程
- 成功点
- 失败点
- 修改次数
- 最终方案

## C.3 问题分析

```text
问题是什么？
↓
为什么发生？
↓
AI为什么没有理解？
↓
Prompt哪里有问题？
↓
Workflow哪里有问题？
↓
输入是否不足？
↓
输出控制是否不足？
```

## C.4 Prompt提炼

```text
原始Prompt
↓
问题分析
↓
优化Prompt
↓
变量提取
↓
模块化
↓
Prompt Component
```

## C.5 Workflow提炼

判断：

```text
是否重复？
是否稳定？
是否可标准化？
是否值得Skill化？
```

---

# D｜整体AI设计工作系统

> D是最高层长期架构，即 Personal AI Design OS。

```text
Personal AI Design OS
├── Dashboard
├── Projects
├── Skills
├── Workflows
├── Knowledge
├── Prompts
├── Assets
├── AI Tools
├── Case Studies
├── Logs
└── Settings
```

---

## D.1 Project System

```text
Project
├── Project Info
├── Brief
├── References
├── Assets
├── Workflow
├── AI Records
├── Outputs
├── Revisions
├── QA
└── Project Review
```

---

## D.2 Knowledge System

```text
Knowledge
├── Design Methodology
├── AI Methodology
├── Prompt
├── Workflow
├── Case Study
├── Failure Case
├── Tool Knowledge
├── Visual Reference
└── Industry Knowledge
```

---

## D.3 Asset System

```text
Assets
├── IP Assets
├── Character Assets
├── Brand Assets
├── Prompt Assets
├── Template Assets
├── Reference Assets
├── Project Assets
└── Output Assets
```

---

## D.4 AI Tool System

每个AI工具记录：

- 能做什么
- 最适合什么
- 不适合什么
- 输入方式
- 输出方式
- Prompt特点
- 工作流位置
- 使用经验

---

## D.5 QA System

```text
Input QA
↓
Process QA
↓
Visual QA
↓
Consistency QA
↓
Output QA
```

检查：

- 输入完整性
- Workflow正确性
- 是否跳步
- 构图
- 比例
- 细节
- 风格
- 色彩
- 材质
- 人物一致性
- 尺寸
- 格式
- 背景
- 分辨率
- 文件命名

---

## D.6 Failure Case System

```text
失败项目
↓
记录结果
↓
分析原因
↓
归类问题
↓
解决方案
↓
更新Prompt
↓
更新Workflow
↓
更新Skill
```

---

## D.7 Design Decision Log

记录重要设计决策：

- 为什么不用某个方案
- 为什么调整角色比例
- 为什么删除元素
- 为什么修改色彩
- 为什么更换Prompt
- 为什么改变Workflow

目标：

> 建立个人设计决策数据库。

---

# 03｜统一数据流

```text
真实设计项目
↓
AI协作生产
↓
问题 / 经验
↓
阶段解析
↓
知识 / 方法
↓
Workflow
↓
Skill
↓
Master Skill
↓
Personal AI Design OS
↓
新设计项目
↓
持续迭代
```

---

# 04｜Skill生命周期

```text
Idea
↓
Prototype
↓
Testing
↓
Stable
↓
Production
↓
Optimization
↓
Deprecated
```

版本示例：

```text
v0.1 → v0.2 → v0.5 → v1.0 → v1.1 → v2.0
```

每次版本记录：

- 修改内容
- 修改原因
- 新增功能
- 删除功能
- Bug
- 用户反馈
- 效率变化

---

# 05｜当前状态

## 已建立

- [x] AI设计工作知识中枢总架构
- [x] A / B / C / D四层体系
- [x] Skill Engineering Standard
- [x] Runtime Observability
- [x] Workflow Lock
- [x] Master Skill概念
- [x] Production Skill拆分逻辑
- [x] IP形象延展Workflow
- [x] IP汇报方案Workflow
- [x] GIF / 动态表情Workflow
- [x] 阶段解析机制
- [x] 经验 → Workflow → Skill逻辑
- [x] Personal AI Design OS长期方向

## 下一阶段

- [ ] 完善Master Skill
- [ ] 建立统一Skill模板
- [ ] 完善Runtime状态系统
- [ ] 建立Skill版本体系
- [ ] 建立海报Skill
- [ ] 建立条漫Skill
- [ ] 建立长图Skill
- [ ] 建立插画Skill
- [ ] 建立文创Skill
- [ ] 建立Knowledge Base
- [ ] 建立Prompt Library
- [ ] 建立Workflow Library
- [ ] 建立Case Library
- [ ] 建立Failure Library
- [ ] 建立Project System
- [ ] 建立Asset System
- [ ] 建立QA System

---

# 06｜测试规范

知识中枢建立后，每次重要更新都进行三类测试。

## Test A｜结构测试

检查：

- A/B/C/D是否完整
- Skill是否属于A
- 临时任务是否属于B
- 复盘是否进入C
- 长期系统是否归入D

## Test B｜流程测试

模拟：

```text
用户提出一个重复性设计任务
↓
B类执行
↓
发现重复
↓
C类复盘
↓
形成Workflow
↓
判断Skill化
↓
进入A
↓
加入Master Skill
```

预期：

> 信息可以从一次性任务逐步进入长期系统。

## Test C｜Skill运行测试

以“IP形象延展”为测试案例：

```text
输入IP名称
+
IP描述
+
参考图
↓
IP分析
↓
三视图
↓
表情
↓
色彩
↓
辅助图形
↓
配角
↓
职业服装
↓
GIF
↓
条漫
↓
QA
↓
完成
```

预期：

- Workflow不跳步
- 当前阶段可识别
- 用户可以知道进度
- 中途需求不会无条件打断Workflow
- 输出符合预设规范
- 完成后可以进入项目复盘

---

# 07｜核心闭环

```text
做项目
↓
发现问题
↓
解决问题
↓
记录经验
↓
提炼方法
↓
形成Workflow
↓
形成Skill
↓
Skill进入生产
↓
产生新项目
↓
获得新数据
↓
继续优化
```

最终：

> Design → Learn → Engineer → Automate → Design

---

# 08｜系统最终目标

```text
设计能力
+
AI工具能力
+
Prompt能力
+
Workflow能力
+
Skill Engineering
+
Knowledge Management
=
个人AI设计能力系统
```

最终形态：

```text
Designer
↓
AI Designer
↓
AI Workflow Designer
↓
AI Design System Builder
↓
Personal AI Design OS
```

---

# 09｜一句话定义

> **AI设计工作知识中枢 = 将个人设计经验、AI工具、Prompt、Workflow、Skill、项目资产和知识沉淀连接起来，并通过持续复盘和迭代，逐步形成个人 AI Design OS。**
