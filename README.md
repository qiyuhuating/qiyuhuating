<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile-light.svg">
  <img src="./assets/profile-light.svg" alt="Qiyu · Build. Measure. Refine. · Systems, Performance, Agents" width="880">
</picture>

# 祈雨

软件工程在读，关注系统性能、可靠性与智能体工程。

我希望理解复杂系统如何运行、如何失效，以及如何恢复。通过可复现的实验、性能测量与源码改进，让工程决策有据可查。

[作品集 · Portfolio](https://qiyuhuating.github.io/qiyuhuating/)　·　[开源贡献](https://github.com/pulls?q=is%3Apr+author%3Aqiyuhuating)　·　[全部仓库](https://github.com/qiyuhuating?tab=repositories)

## 正在开发 <sub> / Selected work</sub>

### [颐和](https://github.com/qiyuhuating/yihe-health) · 智慧养老管理

*岁月有伴，日常安宁。*

面向养老照护场景的设备管理、健康监测与协作工作台，涵盖长者档案、健康数据、SOS 告警及照护处置流程。

关注事务持久性、并发写入尾延迟、权限隔离与桌面交互性能。

<sub>Go · MySQL 8.4 · Vue · Rust · Tauri</sub>

[架构与文档](https://github.com/qiyuhuating/yihe-health#readme)

### [纸鸢](https://github.com/qiyuhuating/zhiyuan) · 创作智能体

*一缕清风裁作卷，万重山外放纸鸢。*

面向长篇小说、剧本与互动叙事的创作智能体。基于 InkOS 独立维护，以 Pi Agent 为执行内核，探索长程上下文治理、材料检索、工具执行与历史恢复。

<sub>TypeScript · Rust · Tauri · Pi Agent</sub>

[架构与文档](https://github.com/qiyuhuating/zhiyuan#readme)　·　[版本发布](https://github.com/qiyuhuating/zhiyuan/releases)

## 系统实验 <sub> / Lab</sub>

从故障恢复、分布式共识到索引结构与协同编辑，通过小型系统观察关键机制。

| 项目 | 研究方向 | 交互体验 |
| :--- | :--- | :--- |
| [Faultline](https://github.com/qiyuhuating/faultline-lab) | 持久化任务队列、租约、栅栏令牌与故障恢复 | [轨迹回放](https://qiyuhuating.github.io/faultline-lab/) |
| [Quorum Lab](https://github.com/qiyuhuating/quorum-lab) | Raft 共识、网络分区与确定性回放 | [在线实验](https://qiyuhuating.github.io/quorum-lab/) |
| [skipverse](https://github.com/qiyuhuating/skipverse) | HNSW 向量检索、WAL、快照恢复与量化 | [检索演示](https://qiyuhuating.github.io/skipverse/) |
| [contrapunctus](https://github.com/qiyuhuating/contrapunctus) | Fugue Max Tree CRDT、并发编辑与副本收敛 | [协同实验](https://qiyuhuating.github.io/contrapunctus/) |

<sub>在线演示包含模拟环境或预录制轨迹，具体实现范围与验证方法见各项目文档。</sub>

## 技术方向 <sub> / Focus</sub>

| 方向 | 关注的问题 |
| :--- | :--- |
| 系统工程 | 存储引擎、事务处理、并发调度、分布式系统、编译器 |
| 性能工程 | 尾延迟、内存布局、资源消耗与真实用户体验 |
| 智能体工程 | 上下文管理、工具调用、长期记忆与可恢复的执行状态 |

---

<sub>我要我们在一起</sub>
