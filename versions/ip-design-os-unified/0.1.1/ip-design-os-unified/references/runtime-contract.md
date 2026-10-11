# 本地计划与完成证据合同

`project_runtime.py` 只用 Python 标准库。此工具不执行生产，不自动调用 API，不读取凭据，不上传任何文件。也不自动通过视觉 QA。路径以台账所在目录为基准，生产输入的文件统一写成 `{ "path": "..." }` 对象（多文件为对象列表），不要把路径当成普通 Brief 字符串。

## 生产后的记录

逐任务维护 `outputs`、`qa_report`、`acceptance`、`module_gates` 和实际 `module_state`。示例记录形状如下；这里的哈希和确认依据必须来自真实产物和用户消息，不可照抄示例。

```json
{
  "outputs": [{"path": "deliverables/comic.png", "sha256": "实际文件SHA256", "ip_master_version": "2.3"}],
  "qa_report": "qa/comic-001.json",
  "acceptance": {"confirmed": true, "basis": "用户对该版本成果的确认消息", "output_sha256": ["实际文件SHA256"]}
}
```

QA 报告：`task_id`、`output_sha256`、`result`、`unresolved`、`checks`。checks 的每个适用项包含 `status` 和 `evidence`；N/A 必须另有 `reason`，不能用 N/A 跳过结构检查、必要文字或 GIF 检查。`unresolved` 项含 severity/description，P0/P1 必须修正。Conditional Check 只能对应 CONDITIONAL PASS。

输出的 Master 版本必须与 Context Packet 相同。哈希变化使旧报告和验收无效。相同文件不能重复计数。模块门槛 `cover_confirmation`、`motion_confirmation` 包含 `{ "confirmed": true, "basis": "实际确认依据" }`；不能因生成了封面/动作计划就自动填写 true。

## 状态与限制

check 不改变状态；check --complete 仅从 AWAIT_ACCEPTANCE、全部完成证据匹配时写入 COMPLETED，并先备份台账。技术完成而未获最终验收时保持 DELIVERABLES_READY / AWAIT_ACCEPTANCE。CLI 错误返回非零退出码。

目前完整执行状态机和模块子阶段仍由执行者按真实证据维护；脚本不强制中间状态转移、不分析图片内容，也不证明确认依据来自真人。文件存在、哈希、字段核验是本地证据门，视觉/内容 QA 与用户确认的真实性仍由当前任务执行记录和目标应用验收支持。
