<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile-light.svg">
  <img src="./assets/profile-light.svg" alt="Qiyu · Systems, performance and agents" width="880">
</picture>

# 祈雨 <sub>/ Qiyu</sub>

**Systems · Performance · Agent Runtimes**

软件工程在读。我喜欢弄清楚程序为什么慢，系统在什么情况下会出错，以及出错后怎样恢复。

最近在做存储和分布式系统实验，也在给长篇创作和本地开发工具写智能体运行时。

I study software engineering, build agent runtimes, and investigate how systems behave under load and recover from failure.

[作品集 / Portfolio](https://qiyuhuating.github.io/qiyuhuating/) · [开源贡献](#开源贡献) · [系统实验](#系统实验) · [代表作品](#代表作品) · [全部仓库](https://github.com/qiyuhuating?tab=repositories)

## 开源贡献

最近在 [Nsh #6804](https://github.com/longbridge/nsh/pull/6804) 中，我让列表在复用行时也复用已计算的单元格布局。这项改动已合并。

<!-- contributions:start -->
<a href="https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/contributions-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/contributions-light.svg">
    <img src="./assets/contributions-light.svg" width="880" alt="外部贡献：88 个 PR，23 个已合并，41 个开放，24 个关闭未合并，52 个 PR 仓库，12 个 Issue">
  </picture>
</a>

[全部 PR](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr) · [已合并](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Amerged) · [开放中](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aopen) · [关闭未合并](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aclosed%20is%3Aunmerged) · [Issues](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Aissue)

<sub>统计快照：2026-12-20 UTC · [自动更新记录](https://github.com/qiyuhuating/qiyuhuating/actions/workflows/contributions.yml) · 仅统计本人提交的非本人所有公开仓库，排除长期协作项目 Suining；仓库数按 PR 目标仓库去重。已合并 PR 涉及 13 个仓库。GitHub 搜索存在索引延迟。</sub>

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

### 性能优化提案 · Performance proposals

- [Node.js #68391](https://github.com/nodejs/node/pull/68391) — 复用 Readable 流的缓冲区，减少队列压缩时的数据搬移。
- [SciPy #27261](https://github.com/scipy/scipy/pull/27261) — 优化稀疏图反向 Cuthill–McKee 排序中的邻居排序步骤。

[查看仍开放的上游 PR](https://github.com/search?q=is%3Apr+is%3Aopen+is%3Apublic+author%3Aqiyuhuating+-user%3Aqiyuhuating&type=pullrequests)

## 系统实验

| 项目 | 想验证的问题 | 动手试试 |
| :--- | :--- | :--- |
| [Skipverse](https://github.com/qiyuhuating/skipverse) | 向量量化如何影响 HNSW 的检索结果？ | [检索演示](https://qiyuhuating.github.io/skipverse/) |
| [Quorum Lab](https://github.com/qiyuhuating/quorum-lab) | 网络分区后，五个 Raft 节点如何重新达成一致？ | [模拟网络分区](https://qiyuhuating.github.io/quorum-lab/) |
| [Faultline](https://github.com/qiyuhuating/faultline-lab) | 工作进程崩溃后，谁来接手 SQLite 队列中未完成的任务？ | [回放真实故障](https://qiyuhuating.github.io/faultline-lab/) |
| [Contrapunctus](https://github.com/qiyuhuating/contrapunctus) | 编辑操作乱序到达时，CRDT 如何让各端文本收敛？ | [协同编辑实验](https://qiyuhuating.github.io/contrapunctus/) |

## 代表作品

**[纸鸢](https://github.com/qiyuhuating/zhiyuan) · 长篇创作智能体**

基于 [InkOS](https://github.com/Narcooo/inkos) 独立维护。用会话日志和结构化作品状态保存创作进度，让作者重新打开项目时能接着写。[桌面版](https://github.com/qiyuhuating/zhiyuan/releases)

**[Axiom Agent](https://github.com/qiyuhuating/axiom-agent) · 本地开发工作台（预览版）**

以 Pi 执行模型调用和工具操作，复用 DeepSeek Harness 的界面与宿主组件，把代码编辑、终端和后台任务放在同一个工作台里。[集成进度](https://github.com/qiyuhuating/axiom-agent/blob/main/DSH-INTEGRATION.md)

**[颐和](https://github.com/qiyuhuating/yihe-health) · 智慧养老管理**

把手表上报的健康数据、异常告警和照护工单串联起来。重点关注写入延迟和权限隔离，实际设备与 SOS 值守仍需现场验证。[系统架构](https://github.com/qiyuhuating/yihe-health/blob/main/docs/ARCHITECTURE.md)

## 工程实证

[Faultline 故障验证](https://github.com/qiyuhuating/faultline-lab/blob/main/docs/VERIFICATION.md) · [Quorum Lab 模拟实验](https://github.com/qiyuhuating/quorum-lab/blob/main/docs/validation.md) · [算法研究](https://github.com/qiyuhuating/algorithm-research)

<details>
<summary>纸鸢 · Windows 本地性能对照实验</summary>

| 运行路径 | 对照组 | 优化组 |
| :--- | ---: | ---: |
| CLI 根帮助启动 | 1,130.76 ms | **56.25 ms** |
| 4,097 轮历史恢复（21.37 MB） | 146.45 ms | **8.73 ms** |
| 320 次工具交换回执累计处理 | 1,140.05 ms | **9.13 ms** |
| 48 次中型读取的活跃结果载荷 | 1,378,984 B | **104,440 B** |

<sub>[原始性能记录与复现方法](https://github.com/qiyuhuating/zhiyuan#性能实测) · Windows 本地基准，不代表模型推理速度、创作质量或计费 Token 的改善。</sub>

</details>

<details>
<summary>关于我 · About me</summary>

我用 Rust、Go 和 Python 做系统实验，用 TypeScript 和 Node.js 写工具。平时在 Windows 和 Linux / WSL 之间切换。

做优化时，我关心平均值之外的问题：最慢的一批请求花了多久？进程突然退出，已经确认的写入还在吗？

我也用 AI 辅助设计、实现和审查，尽量把结论落实到可复现的测试和测量上。

</details>

---

<sub>我要我们在一起</sub>
