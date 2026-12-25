<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/profile-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="./assets/profile-light.svg">
  <img src="./assets/profile-light.svg" alt="Qiyu · Systems, performance and agents" width="880">
</picture>

# 祈雨 <sub>/ Qiyu</sub>

软件工程在读，关注系统性能、二进制分析与智能体运行时。喜欢用可复现的实验寻找瓶颈，也关心程序在异常退出后能否可靠恢复。

[作品集](https://qiyuhuating.github.io/qiyuhuating/) · [全部仓库](https://github.com/qiyuhuating?tab=repositories)

## 开源贡献 · Selected upstream contributions

| 上游项目 | 已合并贡献与验证 |
| :--- | :--- |
| **[V #35602](https://github.com/vlang/v/pull/35602)** | 标准库字符串替换快速路径：用查表与线性扫描替代匹配记录及排序。仓库 PNG 的完整 Base64URL 解码 **948.8 → 213.8 µs/次（4.44×）**；30,000 组差分验证。 |
| **[radare2 #28006](https://github.com/radareorg/radare2/pull/28006)** | 批量移除 ESIL 数据流图中的已消费节点，避免重复图列表搜索。两个 4,000 次更新的合成负载中，构建、折叠与过滤合计 **69–129×** 加速。 |
| **[util-linux #4687](https://github.com/util-linux/util-linux/pull/4687)** | 将 libmount 的共享库兼容性与命令行挂载工具的 AT_SECURE 策略分离，新增公开 API，保留原有安全策略。 |
| **[rea #10360](https://github.com/morluto/rea/pull/10360)** | 修复反编译导出文件头的 Unicode 边界问题，保持伪代码不变；超长诊断信息的文件头处理基准 **0.459 → 0.013 ms**，维护者批准并在更新日志致谢。 |

<sub>性能数据均来自所链接 PR 的特定基准，并非整个项目的加速；radare2 的百倍结果为合成负载，上游后续有正确性补充。部分贡献使用 AI 辅助研发，具体以 PR 中的变更、验证和披露为准。</sub>

<details>
<summary>查看贡献统计与更多已合并的 PR</summary>

<!-- contributions:start -->
<a href="https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/contributions-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="./assets/contributions-light.svg">
    <img src="./assets/contributions-light.svg" width="880" alt="外部贡献：93 个 PR，27 个已合并，41 个开放，25 个关闭未合并，52 个 PR 仓库，12 个 Issue">
  </picture>
</a>

[全部 PR](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr) · [已合并](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Amerged) · [开放中](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aopen) · [关闭未合并](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Apr%20is%3Aclosed%20is%3Aunmerged) · [Issues](https://github.com/search?type=issues&q=author%3Aqiyuhuating%20-user%3Aqiyuhuating%20is%3Apublic%20-repo%3AWatchTestCs%2Fsmart-elderly-watch-management%20is%3Aissue)

<sub>统计快照：2026-12-25 UTC · [自动更新记录](https://github.com/qiyuhuating/qiyuhuating/actions/workflows/contributions.yml) · 仅统计本人提交的非本人所有公开仓库，排除长期协作项目 Suining；仓库数按 PR 目标仓库去重。已合并 PR 涉及 14 个仓库。GitHub 搜索存在索引延迟。</sub>

### 代表性已合并贡献

| 上游项目 | 修复内容 | 代表 PR | 已合并 PR |
| :--- | :--- | :--- | ---: |
| [V](https://github.com/vlang/v) | 标准库字符串替换：单字节查表与线性扫描 | [#35602](https://github.com/vlang/v/pull/35602) | 2 |
| [radare2](https://github.com/radareorg/radare2) | ESIL 数据流图常量折叠：批量移除节点 | [#28006](https://github.com/radareorg/radare2/pull/28006) | 5 |
| [util-linux](https://github.com/util-linux/util-linux) | libmount：恢复共享库兼容性并保留挂载工具安全策略 | [#4687](https://github.com/util-linux/util-linux/pull/4687) | 2 |
| [rea](https://github.com/morluto/rea) | 反编译导出：保持元数据注释完整并限制处理开销 | [#10360](https://github.com/morluto/rea/pull/10360) | 1 |
| [Nsh](https://github.com/longbridge/nsh) | 列表渲染：复用行的单元格布局 | [#6804](https://github.com/longbridge/nsh/pull/6804) | 1 |
| [AFL++](https://github.com/AFLplusplus/AFLplusplus) | 模糊测试：QASan 对不透明 FILE 类型的 libc 兼容性 | [#2909](https://github.com/AFLplusplus/AFLplusplus/pull/2909) | 2 |
| [uutils/coreutils](https://github.com/uutils/coreutils) | Rust 基础命令行工具：保留标准输入参数语义 | [#15716](https://github.com/uutils/coreutils/pull/15716) | 1 |
| [RustFS](https://github.com/rustfs/rustfs) | S3 访问策略：补充通配符匹配回归测试 | [#9486](https://github.com/rustfs/rustfs/pull/9486) | 1 |

<details>
<summary>了解这些开源项目 · About the upstream projects</summary>

**[V](https://github.com/vlang/v)**

V 编程语言标准库。单字节替换快速路径避免记录和排序匹配位置；仓库 PNG 的完整 Base64URL 解码基准从 948.8 降至 213.8 µs/次。 [已合并记录](https://github.com/vlang/v/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[radare2](https://github.com/radareorg/radare2)**

逆向工程框架。批量移除已消费节点、避免反复遍历图列表；另有支配树惰性构建、调试和程序分析修复。 [已合并记录](https://github.com/radareorg/radare2/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[util-linux](https://github.com/util-linux/util-linux)**

Linux 系统基础工具。将执行时 AT_SECURE 策略与共享库的当前凭据决策分离；新增公开 API mnt_context_set_restricted，保留命令行工具的原有保护。 [已合并记录](https://github.com/util-linux/util-linux/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[rea](https://github.com/morluto/rea)**

修复 Unicode 分隔符和控制字符破坏导出文件头的问题，保留伪代码字节；超长诊断信息只处理可见前缀。 [已合并记录](https://github.com/morluto/rea/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[Nsh](https://github.com/longbridge/nsh)**

复用列表中的单元格几何信息，减少重复布局计算。 [已合并记录](https://github.com/longbridge/nsh/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[AFL++](https://github.com/AFLplusplus/AFLplusplus)**

覆盖率引导的模糊测试框架。贡献涉及 QASan 的 libc 兼容性与 Frida 模式的覆盖率查询时序。 [已合并记录](https://github.com/AFLplusplus/AFLplusplus/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[uutils/coreutils](https://github.com/uutils/coreutils)**

GNU coreutils 的 Rust 实现。修复 expand、unexpand 对标准输入参数的处理。 [已合并记录](https://github.com/uutils/coreutils/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

**[RustFS](https://github.com/rustfs/rustfs)**

S3 兼容对象存储。最终合并的是回归测试；匹配算法实现由维护者在另一 PR 中完成。 [已合并记录](https://github.com/rustfs/rustfs/pulls?q=is%3Apr+is%3Amerged+author%3Aqiyuhuating)。

</details>

[GitHub 贡献日历](https://github.com/qiyuhuating#js-contribution-activity) · [Suining 协作记录](https://github.com/WatchTestCs/smart-elderly-watch-management/pulls?q=is%3Apr+author%3Aqiyuhuating)
<!-- contributions:end -->

</details>

## 精选项目

| 项目 | 做了什么 | 体验 |
| :--- | :--- | :--- |
| [Skipverse](https://github.com/qiyuhuating/skipverse) | 从零实现向量数据库，对比量化前后 HNSW 检索结果的变化。 | [检索演示](https://qiyuhuating.github.io/skipverse/) |
| [Quorum Lab](https://github.com/qiyuhuating/quorum-lab) | 在五节点 Raft 集群中模拟网络分区，观察选主和日志同步。 | [模拟故障](https://qiyuhuating.github.io/quorum-lab/) |
| [纸鸢](https://github.com/qiyuhuating/zhiyuan) | 基于 [InkOS](https://github.com/Narcooo/inkos) 的长篇创作智能体，用会话日志和作品状态恢复写作进度。 | [桌面版](https://github.com/qiyuhuating/zhiyuan/releases) |

---

<sub>我要我们在一起</sub>
