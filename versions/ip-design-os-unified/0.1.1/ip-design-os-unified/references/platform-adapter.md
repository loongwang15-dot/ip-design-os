# 平台和依赖适配

## 适配范围

这个 Skill 是文件型候选包，不证明已安装到 Codex、豆包或 Lovart。唯一入口是根 SKILL.md；`references/source/skills_user/<模块>/module.md` 为原模块完整文本，不是额外可发现技能。引用 `.user_skills/<模块>/...` 时映射到这一目录；模块内部 `references/`、`assets/`、`scripts/` 仍相对模块目录。历史 C:\Users\AB 路径只作证据。

优先使用当前平台真实可用的工具。图像生成工具的调用、续执行、引用图和结果展示遵循当前工具文档：备份关于 image_gen 必然终止当前轮的声明是旧环境描述，不能覆盖当前环境工具合同。只在实际结果落盘后做后处理；没有可用结果路径时不能假设文件存在。

原照片贴纸的 `<deliver_assets>` 为旧平台展示语法：在当前平台转换为受支持的本地图片/GIF预览或文件链接，不改变四个真实 GIF 的输出合同。汇报默认是静态图像方案；PPTX 或 PDF 需要额外实际转换，不因为用户说“汇报”就承诺可编辑 PPT。

## 依赖清单（从备份源码识别，不代表现已安装）

| 路径 | 依赖/限制 |
|---|---|
| design-image-studio/scripts | Python、requirements.txt、火山引擎 SDK 与 ARK_API_KEY；旧模型默认不能作为当前可用性证明 |
| gif-sticker-maker/scripts | Python 依赖、MINIMAX_API_KEY、视频接口、ffmpeg |
| generate-meme-gif-pack/scripts | Python/图像处理与转换器；脚本化 provider 需端点、key、model；内置工具与 external_files 有不同流程 |
| seh-skill-manager/scripts | 外部 SEH 的 seh_* 模块；备份没有打包这些模块，不能宣布自包含部署流水线 |
| IP GIF / 海报 / 条漫 | 多为工作流规范；需当前平台生成工具及文件处理工具实现实际结果 |

API key 只读已配置环境或平台连接，不写入项目交付、日志或 Skill。任何付费/远程调用遵循用户已授权范围及当前环境权限，不把“能力包存在”视为充值、上传或外部发布授权。

## 旧脚本

备份中的 ipos.py 完整保留但不作为新版本完成门禁：init 会覆盖项目，packet 写死 v1.0，register 默认 APPROVED/PASS，state 允许无产物直接 COMPLETED，route 的条漫写成 4 格。新脚本只承担计划和完成证据核验。若未来要全面替换调度引擎，应另立 CR，补资产版本树、并发写入、模块状态转移、断点恢复和适用模块的回归测试。

## 资源库

备份含 V1.1.0 资源治理规范，不含 GitHub 的 20 个 PPE/SCENE 数据文件。此整合没有擅自联网导入或把 REVIEW 数据改成 ACTIVE；需要时另行核对来源、版本、审核状态与用户资源。安全事实不从角色推演或旧项目“知识暂缓”推导。
