# ipos-static-emoji · 基础表情包设计 Skill

版本：v1.1 · 类型：IP 延展生产型子 Skill

## 功能
基于已确认的 IP 形象生成基础静态 IP 表情包：
- 默认 8 个高频基础表情（开心、难过、生气、惊讶、点赞、OK、疑问、比心等，按上游指令）
- 1:1 画布、透明底
- 自动执行，无需用户逐张确认

## 核心原则
1. 以动作表达情绪——表情靠身体语言和姿态传达
2. 以文字强化语义——必要时配短文字强化含义
3. 以关键帧形成静态表情——取最有辨识度的一帧定格

## 上下游
- 上游：IP Design OS Master（`ip-design-os-master`）——提供已确认的 IP 核心资产与设定
- 产出：供 `ipos-comic`（条漫）、`ip-sticker-gif-batch`（动态表情）等下游复用

## SEH 部署
- skill_id：`skill.ipos-static-emoji.v1.1`
- 已注册：seh-engineering/registry/registry.json
- 纳入方式：seh-skill-manager pipeline（--fix 补齐包结构）
