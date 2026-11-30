<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile-light.svg">
  <img src="./assets/profile-light.svg" alt="Qiyu · Systems, performance and agents" width="880">
</picture>

# 祈雨 <sub>/ Qiyu</sub>

软件工程在读，关注系统性能、可靠性与智能体运行时。

从真实工作负载出发，研究系统的延迟、持久化与故障恢复，以可复现的实验检验工程取舍。

<details>
<summary>关于我 · Interests, stack & tools</summary>

### 研究兴趣 · Interests

- **系统与编译器**：存储引擎、事务持久化、并发调度、分布式协议、编译器与运行时优化。
- **性能工程**：算法复杂度、数据布局、CPU 缓存、内存带宽、尾延迟与资源占用。
- **智能体系统**：Agent Runtime、任务规划、工具调用、上下文编译、长期记忆与可恢复执行。
- **推理基础设施**：本地模型推理、量化、异构计算，以及 CPU、GPU、NPU 的软硬件协同。

### 技术栈 · Stack

| 领域 | 技术 |
| :--- | :--- |
| 系统与后端 | Rust · Go · Python |
| 应用与运行时 | TypeScript · JavaScript · Node.js |
| 数据与存储 | MySQL · SQLite · WAL · 向量检索 |
| 前端与桌面 | Vue · React · Tauri · WebView2 |
| 服务与观测 | HTTP · REST API · Prometheus |
| 开发环境 | Windows · Linux · WSL · PowerShell · Bash |
| 工程协作 | Git · GitHub · GitHub CLI · GitHub Actions |

### AI 与开发工具 · AI & Tooling

| 类别 | 工具与生态 |
| :--- | :--- |
| AI 编程 | OpenAI Codex · Google Antigravity · Claude Code |
| 通用模型与研究 | ChatGPT / GPT · Claude · Gemini · DeepSeek |
| 智能体框架与协议 | Pi Agent · MCP · DeepSeek Harness |
| 工程工作流 | CLI · 终端 · Git · 自动化验证 · 性能分析 |

关注不同模型与智能体在代码理解、复杂任务执行、上下文利用和工具协作上的实际表现。AI 用于辅助设计、实现、审查与实验；工程结论以代码、测量和可复现结果为依据。

### 工程实践 · Engineering approach

- 从实际工作负载定位瓶颈，优先消除重复计算、无效 I/O、跨层复制与不必要的复杂度。
- 将正确性、事务持久性与故障恢复作为性能优化的约束，关注 P95 / P99 延迟而非单一吞吐数字。
- 通过对照实验、回归测试、故障注入及真实使用场景验证改动；开源贡献遵循上游项目的规范与审查流程。

### 近期探索 · Current explorations

围绕低延迟桌面智能体、长程叙事状态管理、数据库提交路径，以及本地推理与异构硬件调度开展实验。

</details>

[作品集](https://qiyuhuating.github.io/qiyuhuating/) · [开源贡献](#开源贡献) · [全部仓库](https://github.com/qiyuhuating?tab=repositories)

## 代表作品

**[颐和](https://github.com/qiyuhuating/yihe-health)** · 智慧养老管理

*岁月有伴，日常安宁。*

设备管理、健康监测与照护协作。关注 MySQL 事务持久性、健康数据写入尾延迟、权限隔离、SOS 告警与桌面响应。

<sub>Go · MySQL 8.4 · Vue · Rust · Tauri</sub>

[架构](https://github.com/qiyuhuating/yihe-health/blob/main/docs/ARCHITECTURE.md) · [项目文档](https://github.com/qiyuhuating/yihe-health#readme)

**[纸鸢](https://github.com/qiyuhuating/zhiyuan)** · 创作智能体

*一缕清风裁作卷，万重山外放纸鸢。*

基于 InkOS 独立维护，以 Pi Agent 为执行内核。探索长程上下文、增量检索、会话恢复与创作事实一致性，支持 Studio、TUI 和 CLI。

<sub>TypeScript · Rust · SQLite · Tauri · Pi Agent</sub>

[架构](https://github.com/qiyuhuating/zhiyuan#架构) · [性能实验](https://github.com/qiyuhuating/zhiyuan#性能实测) · [版本发布](https://github.com/qiyuhuating/zhiyuan/releases)

**[Axiom Agent](https://github.com/qiyuhuating/axiom-agent)** · 本地工程工作台

复用 Pi 与 DeepSeek Harness 组件，探索文件编辑、终端、可恢复会话、团队编排与独立后台任务。

<sub>React · Node.js · Rust · Tauri · Preview</sub>

[架构](https://github.com/qiyuhuating/axiom-agent#architecture) · [功能覆盖](https://github.com/qiyuhuating/axiom-agent/blob/main/FEATURES.md)

## 开源贡献

围绕系统工具、存储、语言运行时与智能体，参与可复现的正确性、性能与可靠性修复。

<!-- contributions:start -->
<a href="https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/contributions-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/contributions-light.svg">
    <img src="./assets/contributions-light.svg" width="880" alt="外部贡献：78 个 PR，21 个已合并，45 个开放，12 个关闭未合并，43 个 PR 仓库，12 个 Issue">
  </picture>
</a>

[全部 PR](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr) · [已合并](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Amerged) · [开放中](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aopen) · [关闭未合并](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aclosed%20is%3Aunmerged) · [Issues](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Aissue)

<sub>统计快照：2026-11-30 UTC · [自动更新记录](https://github.com/qiyuhuating/qiyuhuating/actions/workflows/contributions.yml) · 仅统计本人提交的非本人所有公开仓库，排除长期协作项目 Suining；仓库数按 PR 目标仓库去重。已合并 PR 涉及 11 个仓库。GitHub 搜索存在索引延迟。</sub>

### 代表性已合并贡献

| 上游项目 | 修复内容 | 代表 PR | 已合并 PR |
| :--- | :--- | :--- | ---: |
| [util-linux](https://github.com/util-linux/util-linux) | Linux 基础工具：保留挂载工具的 `AT_SECURE` 安全策略 | [#4687](https://github.com/util-linux/util-linux/pull/4687) | 2 |
| [radare2](https://github.com/radareorg/radare2) | 二进制分析：支配树区间的惰性构建 | [#27435](https://github.com/radareorg/radare2/pull/27435) | 3 |
| [AFL++](https://github.com/AFLplusplus/AFLplusplus) | 模糊测试：QASan 对不透明 `FILE` 类型的 libc 兼容性 | [#2909](https://github.com/AFLplusplus/AFLplusplus/pull/2909) | 2 |
| [uutils/coreutils](https://github.com/uutils/coreutils) | Rust 基础命令行工具：保留标准输入参数语义 | [#15716](https://github.com/uutils/coreutils/pull/15716) | 1 |
| [RustFS](https://github.com/rustfs/rustfs) | S3 兼容对象存储：限制策略通配符匹配的最坏情况开销 | [#9486](https://github.com/rustfs/rustfs/pull/9486) | 1 |

<details>
<summary>了解这些开源项目 · About the upstream projects</summary>

**[util-linux](https://github.com/util-linux/util-linux)**

Linux 系统基础设施。提供挂载、块设备、分区、登录及系统管理等常用底层工具，广泛用于 Linux 发行版。贡献集中在挂载安全策略与状态文件字段转义。 [已合并记录](https://github.com/util-linux/util-linux/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[radare2](https://github.com/radareorg/radare2)**

面向二进制文件的逆向工程框架，覆盖反汇编、程序分析、调试及自动化脚本。贡献涉及支配树计算、ARM 单步调试与全局变量注册正确性。 [已合并记录](https://github.com/radareorg/radare2/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[AFL++](https://github.com/AFLplusplus/AFLplusplus)**

覆盖率引导的模糊测试框架，由 AFL 演进而来，用于自动发现软件中的崩溃、内存错误及潜在漏洞。贡献涉及 QASan 的 libc 兼容性与 Frida 模式的覆盖率查询时序。 [已合并记录](https://github.com/AFLplusplus/AFLplusplus/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[uutils/coreutils](https://github.com/uutils/coreutils)**

使用 Rust 重写 GNU coreutils 的跨平台项目，目标是在保持命令行行为兼容的同时改善可移植性与内存安全。贡献修复了 expand、unexpand 对标准输入参数的处理。 [已合并记录](https://github.com/uutils/coreutils/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[RustFS](https://github.com/rustfs/rustfs)**

基于 Rust 的高性能 S3 兼容对象存储系统，面向大规模非结构化数据及对象存储生态。贡献限制了对抗性输入下访问策略通配符匹配的最坏情况开销。 [已合并记录](https://github.com/rustfs/rustfs/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

</details>

[GitHub 贡献日历](https://github.com/qiyuhuating#js-contribution-activity) · [Suining 协作记录](https://github.com/WatchTestCs/smart-elderly-watch-management/pulls?q=is%3Apr+author%3Aqiyuhuating)
<!-- contributions:end -->

## 系统实验

| 项目 | 研究内容 | 实验 |
| :--- | :--- | :--- |
| [Faultline](https://github.com/qiyuhuating/faultline-lab) | SQLite 持久化队列、进程崩溃、租约接管与幂等回执 | [故障轨迹](https://qiyuhuating.github.io/faultline-lab/) · [验证](https://github.com/qiyuhuating/faultline-lab/blob/main/docs/VERIFICATION.md) |
| [Quorum Lab](https://github.com/qiyuhuating/quorum-lab) | 五节点 Raft、网络分区、日志复制与确定性回放 | [在线实验](https://qiyuhuating.github.io/quorum-lab/) · [验证](https://github.com/qiyuhuating/quorum-lab/blob/main/docs/validation.md) |
| [skipverse](https://github.com/qiyuhuating/skipverse) | HNSW、WAL 与向量量化 | [检索演示](https://qiyuhuating.github.io/skipverse/) |
| [contrapunctus](https://github.com/qiyuhuating/contrapunctus) | Fugue Max Tree CRDT 与协同编辑 | [在线实验](https://qiyuhuating.github.io/contrapunctus/) |

<sub>Faultline 回放已录制的真实进程故障轨迹；Quorum Lab 使用模拟网络与时钟，并非生产级 Raft 实现。</sub>

## 工程实证

纸鸢独立本地对照实验：

| 运行路径 | 对照组 | 优化组 |
| :--- | ---: | ---: |
| CLI 根帮助启动 | 1,130.76 ms | **56.25 ms** |
| 4,097 轮历史恢复（21.37 MB） | 146.45 ms | **8.73 ms** |
| 320 次工具交换回执累计处理 | 1,140.05 ms | **9.13 ms** |
| 48 次中型读取的活跃结果载荷 | 1,378,984 B | **104,440 B** |

<sub>[原始性能记录与复现方法](https://github.com/qiyuhuating/zhiyuan#性能实测) · Windows 本地基准，不代表模型推理速度、创作质量或计费 Token 的改善。</sub>

---

<sub>我要我们在一起</sub>