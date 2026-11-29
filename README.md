<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile-light.svg">
  <img src="./assets/profile-light.svg" alt="Qiyu · Build. Measure. Refine. · Systems, Performance, Agents" width="880">
</picture>

# 祈雨

软件工程在读，关注系统性能、可靠性与智能体工程。

我希望理解复杂系统如何运行、如何失效，以及如何恢复。通过可复现的实验、性能测量与源码改进，让工程决策有据可查。

[作品集 · Portfolio](https://qiyuhuating.github.io/qiyuhuating/)　·　[开源贡献](https://github.com/pulls?q=is%3Apr+author%3Aqiyuhuating)　·　[全部仓库](https://github.com/qiyuhuating?tab=repositories)

## 代表作品 <sub> / Selected work</sub>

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

### [Axiom Agent](https://github.com/qiyuhuating/axiom-agent) · 本地工程工作台

基于 Pi 与 DeepSeek Harness 组件的本地工程智能体工作台，探索可恢复会话、文件编辑、终端、团队编排与独立任务运行时。

<sub>Pi · React · Node.js · Rust · Tauri · Preview</sub>

[项目文档](https://github.com/qiyuhuating/axiom-agent#readme)　·　[版本发布](https://github.com/qiyuhuating/axiom-agent/releases)

## 系统实验 <sub> / Research lab</sub>

围绕可靠性与分布式协议建立可重复的实验环境，观察故障、检查状态并验证恢复过程。

### [Faultline](https://github.com/qiyuhuating/faultline-lab) · 持久化任务执行

通过真实 Worker 进程崩溃、租约接管与旧令牌拒绝，观察单机任务执行器的恢复行为。探索持久化队列、栅栏令牌、幂等回执及故障诊断。

[故障轨迹](https://qiyuhuating.github.io/faultline-lab/)　·　[设计与验证](https://github.com/qiyuhuating/faultline-lab#readme)

### [Quorum Lab](https://github.com/qiyuhuating/quorum-lab) · 分布式共识

在五节点 Raft 模拟环境中逐事件观察选举、日志复制、网络分区与恢复，并通过确定性回放复现实验。

[在线实验](https://qiyuhuating.github.io/quorum-lab/)　·　[架构与测试](https://github.com/qiyuhuating/quorum-lab#readme)

<sub>Faultline 的在线页面回放已录制轨迹；Quorum Lab 使用模拟网络与时钟，并非生产级 Raft 实现。</sub>

<details>
<summary>更多实验 / Other experiments</summary>

| 项目 | 方向 | 演示 |
| :--- | :--- | :--- |
| [skipverse](https://github.com/qiyuhuating/skipverse) | HNSW、WAL 与向量量化 | [检索演示](https://qiyuhuating.github.io/skipverse/) |
| [contrapunctus](https://github.com/qiyuhuating/contrapunctus) | Fugue Max Tree CRDT 与协同编辑 | [在线实验](https://qiyuhuating.github.io/contrapunctus/) |

</details>

## 技术方向 <sub> / Focus</sub>

| 方向 | 关注的问题 |
| :--- | :--- |
| 系统工程 | 存储引擎、事务处理、并发调度、分布式系统、编译器 |
| 性能工程 | 尾延迟、内存布局、资源消耗与真实用户体验 |
| 智能体工程 | 上下文管理、工具调用、长期记忆与可恢复的执行状态 |

## 工程实践 <sub> / Practice</sub>

以真实使用场景为出发点，优先保证正确性与稳定性，再依据实际测量改善性能。将故障复现、边界验证与维护成本纳入设计决策。

[浏览开源贡献](https://github.com/pulls?q=is%3Apr+author%3Aqiyuhuating)　·　[完整作品集](https://qiyuhuating.github.io/qiyuhuating/)

---

<sub>我要我们在一起</sub>
