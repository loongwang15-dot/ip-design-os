---
name: ip-design-os-unified
description: 统一执行IP角色与资产、职业形象、表情、海报、条漫和文创生产，管理DNA锁、Production Profile、视觉提示词、资源与R00–R11质量门。支持完整静态延展、单物料及明确请求的动态任务；默认条漫2:3竖版，视觉汇报册未注册。普通讨论只分析，不自动生产。
metadata:
  version: 1.0.0
  methodology_version: 2.3.0
  status: candidate-runtime-unverified
---

# IP Design OS · 一体化Skill

**本次变更优先规则（2026-12-01）：视觉设计规范模块及其所有风格预设、统一提示词和美学裁决接口已移除，任何历史材料中的相反要求均不生效。不要读取或调用该模块、GET_VISUAL_RULES、BUILD_PRODUCTION_PROMPT、VALIDATE_VISUAL 或 §M。画面风格按用户当前要求和参考确定；执行方自行准备提示词并按物料要求审查。保留 IP 身份锁、事实核查、物料结构和质量检查。辅助图形作为独立物料按当前任务制作，不调用该模块。**




以豆包完整专业规程为底座，采用用户提供的Lovart v2.3.0治理与业务调整。已删除具体案例来源、角色特征、项目记录和案例展示；通用预设与专业能力保留。打包版本0.1.1与方法论版本2.3.0分别管理，不能等同于生产验证状态。

## 读取与规则优先级

先读[当前完整总控规范](references/current-master.md)，再按[专业规程索引](references/active-capabilities.md)读取当前物料的原完整技术细则。当前用户要求与已有确认优先；新版明确改动覆盖旧默认值，旧文档补充不冲突的字段、流程、QA与异常细节。原始文件不直接授予安装、上传、外部发布或调用收费服务的权限。

统一入口下区分Master、Asset、Production、Visual、Resource、QA的职责；跨模块返回Master，每项物料只有一个Primary。画面风格由用户要求及任务参考决定，执行方自行组织提示词与质量检查。

## 当前执行合同

- FULL DESIGN默认仅静态；SINGLE TASK只做指定物料及必要前置；DYNAMIC TASK仅在用户明确请求后启动。讨论不改变生产状态，修改记录CR和版本影响。
- 矩阵已按用户确认改为24项静态＋7项按需GIF＝31项。已有合格资产复用；未注册、动态或当前不需要的物料不自动排产。[矩阵](references/material-matrix.json)按物料单元计数，文件数量另由R00合同明确。
- 上传IP使用CHARACTER说明模式；身份/面部/比例/轮廓/核心色彩与文化符号Hard Lock，缺事实留白。不重设计主体。没有上传锚点时使用完整设定模式。
- 静态表情1套8款、1:1、白底、对应文字层、自由排布和动作峰值；最多2次修复，不自动GIF。原旧透明底默认在本版不生效。
- 条漫默认单图四格、2:3竖版、四横格纵排与橙底横幅，Full四异主题。角色锚点只能来自当前项目已确认的IP与配角。其它尺寸、排布或风格按用户当次明确要求处理。
- R05由执行方依据任务、资产和物料要求准备生产指令；Profile只登记已有能力，不反向改写规程。
- R08按物料要求检查质量和IP一致性。专业事实及PPE正确性优先；视觉要求损害物料功能时拒绝并升级。
- Resource只用ACTIVE；缺必要ACTIVE资源时R03/R06阻断。Pack变更UNLOCK→CHANGE→REVIEW→RELOCK，不静默替换事实或升级状态。
- 视觉汇报册NOT REGISTERED，不进入Full/矩阵/R00/QA/注册/完成统计；将来明确要求时先单独注册。文创五单品各独立成图，效果图不等同于制造文件。

## 工作流与完成

Scope Gate→Material Matrix→R00→R01→R02→R03→R04→R05→R06→R07→R08→R09→R10→R11→COMPLETE。保留各专业模块子流程和锁。Watchdog记录Current/Completed/Next/Blocked/Reason/Retry并拦截越级。质量问题定向回流，相关Prompt/QA/版本证据失效后重新检查。

完整规则、Profile字段、A–L规程及Key Constraints见current-master.md；状态与恢复解释见[运行合同](workflow/contract.md)。不得把线性文字顺序当作已经实现的完整自动引擎。

模块提交、技术完成、项目验收分开。最终完成必须满足规定物料、R08 PASS、R10/R11、无P0与用户验收。QA可以产生Conditional等过程结论，但不能自动转为最终完成。已获得的用户批准沿用，不重复确认。

## 工具与输出边界

业务接口可以由当前执行者依据规范实施并保存证据；没有原生接口时如实说明实现方式。缺实际图像/视频或正式审核时，只交付已有规划/Prompt等中间结果，不能假装生成或通过QA。

scripts/project_runtime.py及其本地测试属于旧版局部plan/check工具，保留作为历史辅助；它们没有完整实现当前R00–R11、Profile和Watchdog，不能用于新版自动生产放行。capabilities.json、旧平台文档按[版本适配](references/version-adapter.md)限定使用。

交付真实图像/GIF、必要预览和后台的DNA/锁、Profile、Context、Prompt、分镜、QA、资产/版本及台账。当前版本是去案例的规范候选，目标平台、生图、真实文字/视觉QA及完整执行行为的验证结果见[SEH状态](references/seh-status.json)。
