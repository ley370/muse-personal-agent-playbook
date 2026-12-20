# 来源与致谢

本仓库的规则文字、模板与脚本均为重新撰写，未复制任何外部项目的代码或原文。但其中若干方法受公开项目与社区实践启发，按“只借方法、不装原版”的原则适配到本账号后沉淀下来。借鉴点与来源注明如下，既是致谢，也方便读者追溯原始思路。

| 借鉴点（本仓对应位置） | 来源 | 借法 |
|---|---|---|
| `SOUL / IDENTITY / USER / AGENTS / MEMORY` 一文件一用途的文件分工（[docs/architecture.md](docs/architecture.md)） | OpenClaw 等社区 Agent 配置实践 | 只借分工模式，分层、容量与仲裁为本账号自定 |
| 跨任务红线放常驻文件、不下沉懒加载（[docs/architecture.md](docs/architecture.md)） | `GreenJeans/muse-setup-kit` | 只读参考其按聊加载的弱项后得出的结论，未引入其代码 |
| 技能锁文件：来源记录 + 内容哈希 + 漂移状态（[docs/maintenance.md](docs/maintenance.md)） | `vercel-labs/skills` | 只借锁模型，原版未安装；哈希与状态口径为本地实现 |
| 技能零成本体检：只读查描述、引用、过期与常驻占用（[docs/maintenance.md](docs/maintenance.md)） | `darwin-skill` | 只吸收体检思路，原版未安装、未运行其脚本；检查项按本地元数据重写 |
| 方法计数与升级门槛：使用 ≥5 次且改进 ≥2 次才提议升级为技能（[docs/maintenance.md](docs/maintenance.md)） | `shuo4476-ship-it/muse-active-learning` | 只借量化门槛，原版未安装；沉淀方式为本地分层版 |

说明：

- 上表只覆盖本仓库内容涉及的外部借鉴；本地未公开的技能与配置不在本仓范围内，其来源由本地锁文件另行记录。
- 若将来向本仓加入改编自外部项目的代码或文字，将按其许可证要求保留版权声明与许可文本，并在本表逐项注明。
- 致谢不代表来源项目对本仓库的背书；阈值与口径的对错由本仓自负，欢迎在 Discussions 指正。
