# 祈雨

软件工程在读，关注系统性能、可靠性与智能体工程。

我喜欢研究系统在真实负载与故障下的行为，并通过可复现的实验、性能分析和源码改进验证设计取舍。

## 正在开发

### [颐和 · 智慧养老管理](https://github.com/qiyuhuating/yihe-health)

面向养老照护场景的设备管理、健康监测与协作工作台，覆盖长者档案、健康数据、SOS 告警及照护处置流程。

目前重点是事务持久性、并发写入的尾延迟、权限隔离与桌面交互性能。

`Go` · `MySQL 8.4` · `Vue` · `Rust` · `Tauri`

[项目文档](https://github.com/qiyuhuating/yihe-health#readme)

### [纸鸢](https://github.com/qiyuhuating/zhiyuan)

面向长篇小说、剧本与互动叙事的创作智能体。基于 InkOS 独立维护，以 Pi Agent 为运行内核，持续改进长程上下文、工具执行、历史恢复与本地运行效率。

`TypeScript` · `Rust` · `Tauri` · `Pi Agent`

[项目文档](https://github.com/qiyuhuating/zhiyuan#readme) · [版本发布](https://github.com/qiyuhuating/zhiyuan/releases)

## 系统实验

| 项目 | 研究方向 | 体验 |
| :--- | :--- | :--- |
| [Faultline](https://github.com/qiyuhuating/faultline-lab) | 持久化任务队列、租约、栅栏令牌与故障恢复 | [轨迹回放](https://qiyuhuating.github.io/faultline-lab/) |
| [Quorum Lab](https://github.com/qiyuhuating/quorum-lab) | Raft 共识、网络分区与确定性事件回放 | [在线实验](https://qiyuhuating.github.io/quorum-lab/) |
| [skipverse](https://github.com/qiyuhuating/skipverse) | HNSW 向量检索、WAL、快照恢复与量化 | [检索演示](https://qiyuhuating.github.io/skipverse/) |
| [contrapunctus](https://github.com/qiyuhuating/contrapunctus) | Fugue Max Tree CRDT、并发编辑与副本收敛 | [协同实验](https://qiyuhuating.github.io/contrapunctus/) |

这些实验提供源码、运行说明与验证入口。模拟环境和生产系统的能力边界以各仓库文档为准。

## 技术兴趣

- **系统工程**：存储引擎、事务处理、并发调度、分布式系统与编译器。
- **性能工程**：尾延迟、内存布局、资源占用和真实用户体验。
- **智能体工程**：工具调用、上下文管理、长期记忆与执行状态持久化。

[开源贡献](https://github.com/pulls?q=is%3Apr+author%3Aqiyuhuating) · [全部仓库](https://github.com/qiyuhuating?tab=repositories)

---

*我要我们在一起*
