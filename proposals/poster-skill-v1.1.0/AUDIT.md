# 海报设计 Skill 优化审计报告

日期：2026-10-26
对象：IP Design OS Master v2.3.0、归档包 0.1.1 中 EXT-POSTER.md（v1.0）及相关入口规范。
提案：IP Poster Design Skill v1.1.0（尚未接入运行入口，未做真实生产验证）。

## 1. 结论

现有海报规程具备较完整的设计链路：资产锁、内容矩阵、视觉矩阵、系列差异、文字/视觉 QA、定向返工和资产登记均有定义。但存在一个优先级最高的系统级冲突，以及若干执行合同不完整问题。不能直接把 v1.0 原文当作 Master 当前四张行业海报的唯一执行规程。

## 2. 已确认的冲突与风险

| ID | 风险 | 证据/影响 | v1.1 处理 |
|---|---|---|---|
| POSTER-01 | 海报职责边界冲突 | EXT-POSTER v1.0 明确“不是最终行业宣传海报”，而 current-master.md 将四张风险警示/正确操作/场景教育/情绪传播海报路由至 POSTER。按当前文本，Master 路由目标可能拒绝自身要求的任务。 | 明确两种模式：IP_PROPOSAL 与 INDUSTRY_CAMPAIGN；Master 四主题属于后者。 |
| POSTER-02 | 触发词粒度不足 | 只按“应用海报/系列海报”等宽泛触发，缺少按传播目的选择模式的门。 | 增加 POSTER_MODE，并在目标、事实责任和验收方式不明确时只询问关键问题。 |
| POSTER-03 | 内容矩阵与视觉矩阵职责交叉 | Content Matrix 同时包含标题方向和视觉表达，Visual Matrix 又定义全部画面安排，边界容易导致重复规划或漏项。 | Content Matrix 管传播任务/信息/事实/文案；Visual Matrix 管视觉实现/构图/镜头/空间与层级。 |
| POSTER-04 | 文案长度与面积参数语义不清 | “主标题4–10字、副标题6–18字、文字区8%–15%”被称作规则，但没有说明是硬门槛还是建议，可能与法定/安全文案或平台尺寸冲突。 | 改为可配置建议；硬约束必须注册在具体 Profile 或用户合同。 |
| POSTER-05 | 历史差异检查可能虚报 | 规程要求比对跨项目 Poster DNA，但没有定义历史库缺失/不可访问时的状态。 | 增加 LIMITED 状态；只报告实际可访问的比较范围。 |
| POSTER-06 | QA 严重度未映射 | 模块检查项没有统一失败级别；Master 使用 P0–P3，其他模块可能有自己的诊断码。 | 明确局部诊断码映射，不把局部代码直接当全局严重度。 |
| POSTER-07 | QA 与 FINAL/COMMIT 关系不够清晰 | v1.0 要求最终项目 QA 和 Asset Commit，但没清晰说明 CONDITIONAL、候选稿或未实现工具的处理。 | 仅必需 QA PASS 且 R10/R11 完整才可正式完成；候选状态不得提交为完成。 |
| POSTER-08 | Profile/R05/R06 接口写得过轻 | v1.0 只说 R05 凭 Profile 取规则，未完整声明缺 Profile、资源变化、Prompt 失效时的阻断。 | 明确 Profile、GET_VISUAL_RULES、BUILD_PRODUCTION_PROMPT 与 R06 事实检查；缺项 BLOCKED。 |
| POSTER-09 | 返工路径存在节点歧义 | 旧路径把 Visual QA 失败直接回 Visual Generation，可能跳过 Prompt/矩阵；PPE 错误也不一定来自服装资产。 | 按错误根因回最小必要节点，必要时回 R03/R05/R06/R07。 |
| POSTER-10 | 资产提交与历史记录可能被夸大 | Poster DNA/Fingerprint 的存在不证明真实去重或历史库可用。 | 记录数据可用范围、证据链接、提交状态与实际实现边界。 |

## 3. 与上下级 Skill 的链路审计

| 关系 | 正确职责 | 检查结论 |
|---|---|---|
| Master → POSTER | 判模式、范围、唯一 Primary、版本、R00、最终完成验收 | 需将两类海报分流显式写入 Master 路由或 Profile；当前总控存在职责冲突。 |
| POSTER → IP Asset / CHARACTER / THREEVIEW | 读取已确认资产；不得把海报生产变成 IP 重设计 | v1.0 的 Hard Lock 合理，v1.1 保留。 |
| POSTER → WORKWEAR / PPE / Resource | 读取服装资产并核验行业事实；必要资源缺失则阻断 | v1.1 明确锁与事实分离，PPE/事实错误可回资源核验而非盲目改画面。 |
| POSTER → VISUAL-DESIGN | Profile 申报、GET_VISUAL_RULES、BUILD_PRODUCTION_PROMPT；视觉规则唯一管风格指令组装 | v1.0 有提及但阻断条件不完整；v1.1 补足。 |
| POSTER → TEXT-QA | 固定文案逐字核对，文字图像与可读性独立 QA | v1.0 有文字 QA；v1.1 明确文本批准版本和独立失败条件。 |
| POSTER → Master QA/Watchdog | 通过 R00–R11、定向返工、R10/R11 后才完成 | v1.1 与总控完成条件对齐，但需要真实运行验证。 |

## 4. 流程链路复核

预期正向链：
Scope Gate → R00 → R01 → R02 → R03 → R04 → R05 → R06 → R07 → R08 → R09 → R10 → R11 → Master Completion。

必要返工边：
- 资产身份问题 → R03 / 资产所有者；
- 服装/PPE 事实问题 → R03 或 R06；
- 文案/事实问题 → Content Matrix / R06；
- 风格/构图问题 → Visual Matrix / R05 / R07；
- 文字排版问题 → Text Layout / Text QA；
- 系列重复 → Visual Matrix；
- 导出问题 → Output QA / Export；
- R09 无需返工时必须留记录，不可直接跳过节点。

发现事实或资产变化时，相关 Context、Prompt、生成物及 QA 证据按依赖关系失效。不得对全部证据无差别作废，也不得保留已失效证据作为通过凭据。

## 5. 本次提案不触碰的范围

- 不改变 Master v2.3.0 的 24 静态 + 7 按需 GIF 计数。
- 不改变四张行业海报主题、IP Hard Lock、资源 ACTIVE-only、视觉汇报册未注册等现有规则。
- 不直接覆盖归档版本 0.1.1 中的源文件。
- 不宣称 Profile 注册、真实图像生产、VALIDATE_VISUAL、跨项目库、R00–R11 Watchdog 已在目标平台实现。
- 本次只创建提案文件，不自动合并到生产入口。

## 6. 发布前必须完成的集成工作

1. Master 路由中明确：四主题行业传播海报使用 INDUSTRY_CAMPAIGN；IP 展示/提案海报使用 IP_PROPOSAL。
2. 为两个模式各自注册 Production Profile，并确认字段与实际专业规程一致。
3. 更新 active-capabilities 索引或对应入口，避免 v1.1 文件存在但永远不会被调用。
4. 检查 Resource、VISUAL-DESIGN、TEXT-QA 的调用契约与实际工具名称。
5. 用至少一个 IP 提案海报和一个行业传播海报执行真实端到端测试；分别验证缺资源阻断、文字错误返工、视觉 QA 返工、版本变化导致证据失效及最终完成门。
6. 完成后新建版本与 CHANGELOG、来源映射、校验清单；生产状态只有在目标应用实测后才可更新。

## 7. 当前状态

**PROPOSAL / NOT MERGED / PRODUCTION UNVERIFIED**。文档级链路已完成静态审计；尚未执行目标平台真实生图和独立 QA。
