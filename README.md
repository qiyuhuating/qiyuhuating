<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile-light.svg">
  <img src="./assets/profile-light.svg" alt="Qiyu · Build. Measure. Refine. · Systems, Performance, Agents" width="880">
</picture>

# 祈雨

软件工程在读，关注系统性能、可靠性与智能体工程。

我希望理解复杂系统如何运行、如何失效，以及如何恢复。通过可复现的实验、性能测量与源码改进，让工程决策有据可查。

[作品集 · Portfolio](https://qiyuhuating.github.io/qiyuhuating/)　·　[开源贡献](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr)　·　[全部仓库](https://github.com/qiyuhuating?tab=repositories)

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

## 开源贡献 <sub> / Open source</sub>

关注具有可复现证据的正确性、性能与可靠性问题。通过最小改动、针对性验证及上游审查推进修复。

<a href="https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/contributions-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/contributions-light.svg">
    <img src="./assets/contributions-light.svg" width="880" alt="公开外部贡献：78 个 PR，21 个已合并，45 个开放中，12 个关闭未合并，涉及 43 个仓库；12 个 Issues">
  </picture>
</a>

[已合并 PR](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Amerged) · [开放 PR](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aopen) · [全部外部 PR](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr) · [Issues](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Aissue)

<sub>统计快照：2026-11-29。仅统计 qiyuhuating 在非本人所有的公开仓库中的记录，另排除长期参与开发的 Suining 项目。43 为提交过 PR 的去重仓库数；21 个已合并 PR 涉及 11 个仓库。实时记录以 GitHub 搜索结果为准。</sub>

### 已合并的代表性贡献

| 项目 | 贡献方向 | 示例 |
| :--- | :--- | :--- |
| [radare2](https://github.com/radareorg/radare2) | 二进制分析、支配树计算与 ARM 调试 | [#27435](https://github.com/radareorg/radare2/pull/27435) |
| [RustFS](https://github.com/rustfs/rustfs) | 限制通配符匹配的最坏情况开销 | [#9486](https://github.com/rustfs/rustfs/pull/9486) |
| [V](https://github.com/vlang/v) | 消除字符串查找中的重复扫描 | [#32361](https://github.com/vlang/v/pull/32361) |
| [AFL++](https://github.com/AFLplusplus/AFLplusplus) | 模糊测试运行时兼容性 | [#2909](https://github.com/AFLplusplus/AFLplusplus/pull/2909) |
| [util-linux](https://github.com/util-linux/util-linux) | 挂载工具安全策略及字段转义 | [#4687](https://github.com/util-linux/util-linux/pull/4687) |
| [uutils/coreutils](https://github.com/uutils/coreutils) | 保留标准输入参数语义 | [#15716](https://github.com/uutils/coreutils/pull/15716) |
| [OpenHarness](https://github.com/HKUDS/OpenHarness) | 会话恢复、记忆扫描与配置持久化 | [#375](https://github.com/HKUDS/OpenHarness/pull/375) |
| [avante.nvim](https://github.com/avante-corp/avante.nvim) | 准确切换模型服务商 | [#3409](https://github.com/avante-corp/avante.nvim/pull/3409) |

<details>
<summary>其他已合并贡献</summary>

- [Algo #15057](https://github.com/trailofbits/algo/pull/15057)：Ubuntu Pro 安全更新来源。
- [DocsGPT #3059](https://github.com/arc53/DocsGPT/pull/3059)：Context7 MCP 连接器配置。
- [Dex #553](https://github.com/exmergo/dex/pull/553)：结构校验错误定位。

</details>

[GitHub 原生贡献日历](https://github.com/qiyuhuating#js-contribution-activity) · [Suining 协作记录](https://github.com/WatchTestCs/smart-elderly-watch-management/pulls?q=is%3Apr+author%3Aqiyuhuating)

## 技术方向 <sub> / Focus</sub>

| 方向 | 关注的问题 |
| :--- | :--- |
| 系统工程 | 存储引擎、事务处理、并发调度、分布式系统、编译器 |
| 性能工程 | 尾延迟、内存布局、资源消耗与真实用户体验 |
| 智能体工程 | 上下文管理、工具调用、长期记忆与可恢复的执行状态 |

## 工程实践 <sub> / Practice</sub>

以真实使用场景为出发点，优先保证正确性与稳定性，再依据实际测量改善性能。将故障复现、边界验证与维护成本纳入设计决策。

[浏览全部外部贡献](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr)　·　[完整作品集](https://qiyuhuating.github.io/qiyuhuating/)

---

<sub>我要我们在一起</sub>
