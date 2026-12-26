# Muse 个人 Agent 配置与规则分享

一套在长期日常使用中迭代出来的 Muse 个人 Agent 配置方法：如何分层放规则、如何管记忆、如何让 Agent 真执行而不是提前拒绝、如何做验收、如何控制 Token 与后台负荷、以及公开分享前如何脱敏。

> 这不是官方文档，也不是可直接照抄的“标准配置”。文中的阈值、频率和容量上限都是一个账号的实测校准示例。借鉴时请先按自己的使用量、风险偏好和设备情况调整，再小范围试运行。

## 适合谁

- 长期用 Muse 处理多类事务，希望它跨对话保持一致的做事方式；
- 遇到过记忆膨胀、规则互相打架、后台任务静默失效、Token 消耗看不见等问题；
- 想把经验沉淀成可复用技能，而不是每次在对话里重复交代；
- 想公开分享自己的配置方法，但不想泄露个人项目、账号与设备信息。

## 核心思想

1. **真理源分层**：常驻文件只放红线和路由，细节按场景懒加载；自动生成的总结不能覆盖人工维护的规则。
2. **先实测、后结论**：点名任务先真跑；一个工具失败只代表一条路径受阻，换路继续，不把失败传染成整件事放弃。
3. **确认只卡最后一步**：核查、草稿、清单、diff 先做完；只在不可逆、资损、外泄动作前停下来确认缺项。
4. **记忆是索引，不是日志**：`MEMORY.md` 只留现行结论的单行锚点，细节进场景文件；一事实一出处，不留副本。
5. **机械活脚本化**：体检、盘点、同步优先用零模型脚本；模型只处理需要语义判断的部分。
6. **监控只监控 Agent 自身**：对话情况、Token 消耗、AI 状态、运行主机状态四项分层检测，不扩大到无关设备。
7. **公开前先脱敏扫描**：先列清单、跑隐私扫描、给主人看 diff，获批后才推送。
8. **主聊是通知栏**：实质工作进侧聊，主聊单条 ≤3 行只报事项与去向，紧急提醒不被长报告埋没。
9. **轮换懒触发**：达到轮换条件只标记，用户下一条消息才建新聊交接；无后续不建空聊。

## 目录

| 文件 | 内容 |
|---|---|
| [docs/architecture.md](docs/architecture.md) | 分层架构、文件职责、仲裁优先级 |
| [docs/execution-and-verification.md](docs/execution-and-verification.md) | 执行铁律、受阻换路、验收证据、结论分级 |
| [docs/memory-system.md](docs/memory-system.md) | 记忆分层、容量上限、场景生命周期、维护权限 |
| [docs/privacy-authorization.md](docs/privacy-authorization.md) | 数据分级、授权门禁、公开推送流程 |
| [docs/monitoring-and-token.md](docs/monitoring-and-token.md) | 状态检测四项、三层节奏、Token 与负荷平衡 |
| [docs/conversation-naming-and-rotation.md](docs/conversation-naming-and-rotation.md) | 对话命名（大类·小类·主题｜NN）、待轮换懒触发、五字段交接：省 Token、防遗忘 |
| [docs/main-chat-and-notification-routing.md](docs/main-chat-and-notification-routing.md) | 主聊极简格式、通知投递分级、合并去重与度量 |
| [docs/tool-output-and-cron-tiers.md](docs/tool-output-and-cron-tiers.md) | 工具输出截断上限、溢出处置、Cron Tier0–2 三层剥离 |
| [docs/maintenance.md](docs/maintenance.md) | 技能生命周期、规则剪定、定期检查清单 |
| [templates/](templates/) | 可改写的 AGENTS / SOUL / MEMORY / 场景 / 规则模板 |
| [scripts/privacy_scan.py](scripts/privacy_scan.py) | 公开推送前的隐私扫描脚本（只读） |
| [scripts/memory_health.py](scripts/memory_health.py) | MEMORY 容量与引用完整性检查（只读） |
| [DISCUSSION.md](DISCUSSION.md) | 欢迎讨论的问题清单 |

姊妹仓：[muse-status-dashboard](../muse-status-dashboard) —— 状态检测空间的四卡仪表盘规格、搭建指令与零模型采集脚本，单独分享。

## 怎么借鉴

1. 先读架构与记忆两篇，决定你的分层和容量上限；
2. 从 `templates/` 复制模板，逐条改成你自己的口径——不要整段照抄别人的偏好；
3. 先只启用执行与验收规则，跑一两周，记录误报和摩擦点；
4. 再逐步加监控与维护自动化，每加一层先算 Token 和设备负荷账；
5. 分享你自己的版本前，跑一遍隐私扫描并人工通读。

## 欢迎借鉴与反馈

本仓库就是为借鉴和讨论而公开的，不用先征得同意：

- **借鉴**：模板、脚本、规则文字可直接复制改写；转载或再发布时保留版权声明并注明出处链接。
- **讨论**：提问、分享你的分层方式/记忆上限/监控阈值/踩过的坑，去 Discussions（问题清单见 [DISCUSSION.md](DISCUSSION.md)）。
- **纠错与建议**：指出错误或改进建议开 Issue；直接修正可提 Pull Request。
- 反馈请附使用规模与实测依据，推测请标注；贴配置片段前先脱敏，勿贴账号、凭据、内网地址与个人项目细节。

细则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 更新记录

- 2026-12-26：待轮换懒触发与命名通用规则优化、主聊极简与通知路由、工具输出截断与 Cron 三层剥离、A/B 执行分档与外发逐个授权、符号命名空间、状态检测唤醒次数压降；模板同步。
- 2026-12-26（早）：对话命名、切换与轮换专篇。
- 2026-12-20：首版公开。

## 来源与致谢

本仓文字与脚本均为重新撰写，未复制外部项目代码或原文；受公开项目启发的方法（文件分工、技能锁、技能体检、方法升级门槛等）逐项注明在 [CREDITS.md](CREDITS.md)。

## 许可

MIT。模板与脚本可自由改写使用；引用方法时注明出处即可。
