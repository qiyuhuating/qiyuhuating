<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile-light.svg">
  <img src="./assets/profile-light.svg" alt="Qiyu · Build. Measure. Refine. · Systems, Performance, Agents" width="880">
</picture>

# 祈雨 <sub> / Qiyu</sub>

软件工程在读，研究系统性能、可靠性与智能体运行时。

我更关心系统实际如何运行：数据何时持久化、故障如何恢复、延迟消耗在哪里，以及改动能否通过可复现的实验验证。

**Systems engineering · Performance · Agent runtimes**

[个人作品集](https://qiyuhuating.github.io/qiyuhuating/) · [开源贡献](#开源贡献--open-source) · [全部仓库](https://github.com/qiyuhuating?tab=repositories)

## 代表作品 <sub> / Selected work</sub>

### [颐和](https://github.com/qiyuhuating/yihe-health) · 智慧养老管理

*岁月有伴，日常安宁。*

面向养老照护的设备管理、健康监测与协作工作台，连接长者档案、穿戴设备、SOS 告警及照护处置流程。

工程重点：MySQL 单库事务持久性、健康数据写入尾延迟、权限隔离、告警可靠性与桌面响应。当前持续开发，提供源码构建。

<sub>Go · MySQL 8.4 · Vue · Rust · Tauri</sub>

[系统架构](https://github.com/qiyuhuating/yihe-health/blob/main/docs/ARCHITECTURE.md) · [项目文档](https://github.com/qiyuhuating/yihe-health#readme)

### [纸鸢](https://github.com/qiyuhuating/zhiyuan) · 创作智能体

*一缕清风裁作卷，万重山外放纸鸢。*

面向长篇小说、剧本、互动叙事和多语言创作，基于 InkOS 独立维护，以 Pi Agent 为执行内核。

工程重点：长程上下文管理、可验证的工具结果、增量检索、会话恢复与创作事实的一致性。通过 Studio、TUI 和 CLI 共享执行能力。

<sub>TypeScript · Rust · SQLite · Tauri · Pi Agent</sub>

[系统架构](https://github.com/qiyuhuating/zhiyuan#架构) · [性能实验](https://github.com/qiyuhuating/zhiyuan#性能实测) · [版本发布](https://github.com/qiyuhuating/zhiyuan/releases)

### [Axiom Agent](https://github.com/qiyuhuating/axiom-agent) · 本地工程工作台

以 Pi 为模型执行内核，复用 DeepSeek Harness 的界面与宿主组件，探索文件编辑、终端、会话恢复、团队编排与独立后台任务。

<sub>Pi · React · Node.js · Rust · Tauri · Preview</sub>

[架构与运行方式](https://github.com/qiyuhuating/axiom-agent#architecture) · [功能覆盖](https://github.com/qiyuhuating/axiom-agent/blob/main/FEATURES.md)

## 系统实验 <sub> / Research lab</sub>

将存储、并发与分布式协议中的抽象问题变成可复现、可观察、可验证的实验。

| 项目 | 实验与机制 | 入口 |
| :--- | :--- | :--- |
| **[Faultline](https://github.com/qiyuhuating/faultline-lab)** | 独立 Worker 崩溃、SQLite 持久化队列、租约接管、栅栏令牌与幂等回执 | [故障轨迹](https://qiyuhuating.github.io/faultline-lab/) · [验证记录](https://github.com/qiyuhuating/faultline-lab/blob/main/docs/VERIFICATION.md) |
| **[Quorum Lab](https://github.com/qiyuhuating/quorum-lab)** | 五节点 Raft、网络分区、日志复制、故障恢复与确定性回放 | [在线实验](https://qiyuhuating.github.io/quorum-lab/) · [验证记录](https://github.com/qiyuhuating/quorum-lab/blob/main/docs/validation.md) |
| [skipverse](https://github.com/qiyuhuating/skipverse) | HNSW、WAL 与向量量化 | [检索演示](https://qiyuhuating.github.io/skipverse/) |
| [contrapunctus](https://github.com/qiyuhuating/contrapunctus) | Fugue Max Tree CRDT 与协同编辑 | [在线实验](https://qiyuhuating.github.io/contrapunctus/) |

<sub>Faultline 的在线页面回放已录制的进程故障轨迹；Quorum Lab 使用模拟网络与时钟，并非生产级 Raft 实现。</sub>

## 性能与可靠性 <sub> / Engineering evidence</sub>

纸鸢主分支文档中的独立对照实验：

| 本地运行路径 | 对照组 | 优化组 |
| :--- | ---: | ---: |
| CLI 根帮助启动 | 1,130.76 ms | **56.25 ms** |
| 4,097 轮历史恢复（21.37 MB） | 146.45 ms | **8.73 ms** |
| 320 次工具交换回执累计处理 | 1,140.05 ms | **9.13 ms** |
| 48 次中型读取的活跃结果载荷 | 1,378,984 B | **104,440 B** |

<sub>来源：[纸鸢性能记录与复现方法](https://github.com/qiyuhuating/zhiyuan#性能实测)。这些是 Windows 上的独立本地基准，不代表整体模型推理加速；真实在线模型质量和计费 Token 仍需独立验收。</sub>

可靠性方面，Faultline 通过真实进程崩溃与旧令牌提交验证恢复逻辑，Quorum Lab 通过确定性故障注入与协议状态检查观察共识行为。

## 开源贡献 <sub> / Open source</sub>

围绕系统工具、运行时、存储与智能体项目，参与正确性、性能和可靠性修复。以下列出已获上游合并的贡献，开放中的提案不计入已合并成果。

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

| 方向 | 研究与实践 |
| :--- | :--- |
| 系统工程 | 存储引擎、事务、并发调度、分布式协议、编译器 |
| 性能工程 | 算法复杂度、CPU 缓存、内存布局、尾延迟、资源占用 |
| 智能体工程 | 任务执行、上下文编译、长期记忆、工具协议与状态恢复 |

关注真实工作负载，以正确性和稳定性为约束；通过测量定位瓶颈，以故障注入、回归测试和可复现实验检验工程取舍。

[完整作品集](https://qiyuhuating.github.io/qiyuhuating/) · [全部外部贡献](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr)

---

<sub>我要我们在一起</sub>
