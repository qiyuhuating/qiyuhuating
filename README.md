<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile-light.svg">
  <img src="./assets/profile-light.svg" alt="Qiyu · Systems, performance and agents" width="880">
</picture>

# 祈雨 <sub>/ Qiyu</sub>

软件工程在读，主要做存储、分布式系统和智能体运行时。我喜欢用实验回答两个问题：程序慢在哪里？进程突然退出后，哪些数据还能找回来？

[作品集](https://qiyuhuating.github.io/qiyuhuating/) · [全部仓库](https://github.com/qiyuhuating?tab=repositories)

## 精选项目

| 项目 | 做了什么 | 体验 |
| :--- | :--- | :--- |
| [Skipverse](https://github.com/qiyuhuating/skipverse) | 从零实现向量数据库，对比量化前后 HNSW 检索结果的变化。 | [检索演示](https://qiyuhuating.github.io/skipverse/) |
| [Quorum Lab](https://github.com/qiyuhuating/quorum-lab) | 在五节点 Raft 集群中模拟网络分区，观察选主和日志同步。 | [模拟故障](https://qiyuhuating.github.io/quorum-lab/) |
| [纸鸢](https://github.com/qiyuhuating/zhiyuan) | 基于 [InkOS](https://github.com/Narcooo/inkos) 的长篇创作智能体，用会话日志和作品状态恢复写作进度。 | [桌面版](https://github.com/qiyuhuating/zhiyuan/releases) |

## 开源贡献

在 [Nsh #6804](https://github.com/longbridge/nsh/pull/6804) 中，我让列表复用行时一并复用单元格布局，减少重复计算。改动已合并。

<details>
<summary>查看贡献统计与更多已合并的 PR</summary>

<!-- contributions:start -->
<a href="https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/contributions-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/contributions-light.svg">
    <img src="./assets/contributions-light.svg" width="880" alt="外部贡献：93 个 PR，26 个已合并，42 个开放，25 个关闭未合并，52 个 PR 仓库，12 个 Issue">
  </picture>
</a>

[全部 PR](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr) · [已合并](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Amerged) · [开放中](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aopen) · [关闭未合并](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aclosed%20is%3Aunmerged) · [Issues](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Aissue)

<sub>统计快照：2026-12-25 UTC · [自动更新记录](https://github.com/qiyuhuating/qiyuhuating/actions/workflows/contributions.yml) · 仅统计本人提交的非本人所有公开仓库，排除长期协作项目 Suining；仓库数按 PR 目标仓库去重。已合并 PR 涉及 13 个仓库。GitHub 搜索存在索引延迟。</sub>

### 代表性已合并贡献

| 上游项目 | 修复内容 | 代表 PR | 已合并 PR |
| :--- | :--- | :--- | ---: |
| [util-linux](https://github.com/util-linux/util-linux) | Linux 基础工具：保留挂载工具的 `AT_SECURE` 安全策略 | [#4687](https://github.com/util-linux/util-linux/pull/4687) | 2 |
| [radare2](https://github.com/radareorg/radare2) | 二进制分析：支配树区间的惰性构建 | [#27435](https://github.com/radareorg/radare2/pull/27435) | 5 |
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

</details>

---

<sub>我要我们在一起</sub>
