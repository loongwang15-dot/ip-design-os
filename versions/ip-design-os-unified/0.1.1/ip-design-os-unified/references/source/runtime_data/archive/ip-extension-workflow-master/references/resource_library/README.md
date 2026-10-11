# 工伤预防资源库 Skill｜规范版 V1.1.0

本版本不是单纯的“素材文件夹”，而是一个可被生产 Skill 调用的 Knowledge / Resource Governance Skill。

核心链路：

需求
→ Skill Trigger
→ Requirement Analysis
→ Resource Retrieval
→ QA / Conflict Check
→ Project Resource Pack
→ PACK LOCK
→ Production Skill
→ Runtime Observability
→ QA / Provenance

## 当前结构

00_MASTER：Skill规则与协议
01_DATA：正式资源数据
02_PROJECT_PACK：项目级临时资源包
03_RUNTIME：运行状态与日志
04_QA：审核记录

## 架构原则

1. Master Rule 与 Data 分离
2. Resource 与 Project Pack 分离
3. Archive 是状态，不是资源类型
4. Production Skill 不直接读取整个资源库
5. 生产前必须形成并锁定 Project Resource Pack
6. 高风险安全 / 文化事实必须提高人工审核级别
7. AI不得猜测事实、越权升级状态或修改Master规则
