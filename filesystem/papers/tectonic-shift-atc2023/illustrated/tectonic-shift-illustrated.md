# Tectonic-Shift: A Composite Storage Fabric for Large-Scale ML Training — 图解

## 论文信息

- 论文：Mark Zhao, Satadru Pan, Niket Agarwal, … , Carole-Jean Wu, Christos Kozyrakis. *Tectonic-Shift: A Composite Storage Fabric for Large-Scale ML Training*, USENIX ATC 2023, pp. 433–449 — <https://www.usenix.org/conference/atc23/presentation/zhao>（[PDF](https://www.usenix.org/system/files/atc23-zhao.pdf)，本地副本：[atc23-zhao.pdf](../atc23-zhao.pdf)）
- 精读文档：[deep-read.md](../deep-read.md)（逐章精读，相关图解已嵌入对应章节）
- HTML 解读：[故事版](../storytelling.html) · [学术版](../academic.html) · [精炼版](../concise.html)
- 前作：[Tectonic（FAST 2021）图解](../../tectonic-fast2021/illustrated/README.md)
- 风格：paper-figure · 中文 · 16:9（3200×1800）· 用于论文阅读笔记
- 页数：7（封面 + 方法总览 + 负载特征 + 3 个机制 + 关键结果）
- 颜色：**蓝 = Shift / flash 缓存**，**橙 = 作业数据集规格（Future 信号）**，深灰 = 请求历史（Historic 信号），浅灰 = HDD Tectonic 与所有 baseline；页眉、编号、边框等模板元素一律用黑 / 灰
- 图源码：`src/`（Python 生成 SVG，headless Chrome 渲染）。修改后执行 `cd src && python3 figXX_*.py` 即可重新出图。图为依据论文重新绘制的示意图，非论文原图。

## 封面

![封面](00-cover.png)

**一句话**：Meta 的训练数据原来全放在 HDD 版 Tectonic 上，为了扛住训练读的 IO，要多配近 10 倍的盘。Tectonic-Shift 在每个 Tectonic 集群前面透明地加一层 flash 缓存 Shift：HDD 管容量，flash 管 IO。命中率的关键不在淘汰算法，而在**准入**：Shift 读训练作业的数据集规格，只让"将来还会被几个作业读"的数据进 flash。结果是比 LRU 多吸收 1.51–3.28 倍 IO，PB 级生产集群的存储功耗下降 29%。

## 第1页：方法总览

![方法总览](01-overview.png)

**讲解**：左栏回答"为什么复合"。论文以功耗为第一指标，算了满足 100 PB 容量 + 10 TB/s 读带宽所需的相对功耗（表 1）：纯 HDD 为了 IO 要多配盘，达 9.92；纯 flash 容量太贵，6.53；HDD 用 1.00 管容量、flash 只补 HDD 自身 IO 之外的部分（1.69），合计 2.69，低 3.69 倍。flash 因此做**无元数据、非持久的透明缓存**，而不是 Tectonic 内部的分层。

右栏是架构。Tectonic 集群原封不动（灰）；前面加一组 flash 存储节点 Shift SN（蓝），挂在一致性哈希环上，客户端按 `hash(blockId)` 选节点；每个 SN 内部是 CacheLib（DRAM + SSD）加一个自研 Control Plane。Control Plane 从全局元数据库 GMS（橙）读取作业的数据集规格。Client Library 先做缓存资格过滤，合格的读走 Shift，其余和 miss 直接读 HDD。训练数据在不可变的 sealed block 里，所以不需要缓存失效；SN 故障时客户端超时后退回 Tectonic。

## 第2页：训练负载为什么难缓存

![训练负载为什么难缓存](02-workload.png)

**讲解**：行维度上，85 张表的热度服从幂律，分区热度多峰（最新分区最热，另有几组被大作业共同使用的日期区间）。列维度上，作业只用一部分特征，约一半字节承担了几乎全部 IO，所以缓存要按**文件内的字节区间**而不是整文件来做。时间维度上，642 个作业在一周内异步启动，各跑数小时到数天，每个只读一遍。综合起来：复用只发生在不同的单 epoch 作业之间。这种负载让通用缓存遭遇 **scan**（冷门作业一次扫描冲掉整个缓存）和 **churn**（热数据被反复淘汰又插入），LRU 会被骗。

## 第3页：机制 A — 一次读请求的生命周期

![读请求生命周期](03-read-path.png)

**讲解**：Client Library 把 `pread` 拆成若干 block 读，先做**缓存资格**判断：非 ML 流量和冷门表直接读 HDD（①a）；合格的向 Shift 发 `get(blockId, offset, length)`，捎带文件路径、作业 ID 等 tag（①b）。SN 把 72 MiB 的 block 按 256 KB 切成 segment：全部命中就返回（②a）；有缺失时先做**准入**判断：只要有一个 segment 不准入，就回"不可缓存 miss"，由客户端自己读 HDD（②b）；全部准入时由 SN 回源读 HDD（③），数据回到 SN 并插入缓存（④）。插入引起淘汰，高优先级的被淘汰 segment 可以**重插入**。关键在于：不准入时 SN 根本不碰 HDD，回源只发生一次。

## 第4页：机制 B — bucket 与优先级

![bucket 与优先级](04-bucket-priority.png)

**讲解**：每个 segment 按所在**目录**（即表分区）归入一个 bucket，决策单元从海量 segment 压缩成少量目录。bucket 优先级的含义是"预计每个 segment 近期还会被读几次"，有两个来源：**Historic**（深灰）来自 6 小时的请求历史窗口 RHW，等于总字节 / 唯一字节；**Future**（橙）来自 GMS 中的作业规格，等于规格里包含这个分区、且还没读完它的活跃作业数。**Hybrid** 取两者最大值。控制面每 10 秒刷新一次所有 bucket 的二元策略：优先级 ≥ AdmitThreshold 就准入，≥ ReinsertThreshold（= 准入阈值 + 1）就重插入。数据面只查表。底部的示例表演示了三类 bucket 的去向（数值为示意）。

## 第5页：机制 C — 阈值调节与 flash 寿命

![阈值调节与 flash 寿命](05-threshold-endurance.png)

**讲解**：准入阈值有两层约束。一是**最小阈值**严格大于 1，只收预计至少还会被再读一次的数据。二是一个 **PID 反馈环**，让"准入 + 重插入"的 flash 写入速率始终低于耐久上限：写多了就抬高阈值。与 CacheLib 自带的 Dynamic 限速（灰）相比，Shift 的判断发生在**读 HDD 之前**：Dynamic 要先把数据读进 DRAM 再随机决定是否写 flash，被拒的那次 HDD 读就白做了。右下是论文图 9：同样 100 MB/s 的写入上限下，Historic / Future / Hybrid 的 IO 吸收分别是 Dynamic 的 2.14 / 3.07 / 2.99 倍，写入量与 Dynamic 相差不到 5%，cache fill（HDD 回源读）少 96%；Admit All 吸收 2.66 倍，但写入是 10.38 倍，超出上限。

## 第6页：关键结果

![关键结果](06-results.png)

**讲解**：左栏是三种基准负载（Synchronized、Pipelined、Sequential）的平均 IO 吸收和分负载数值，以 LRU 为 1：FIFO 1.31，Historic 1.51，**Future 3.28**，Hybrid 1.67。Pipelined 最能说明问题：三个作业分别读 {P1,P2,P3}、{P2,P3}、{P3}，Future 从规格里知道三个作业都要读 P3，首次读就收（5.84）；Hybrid 因 P2 历史上很热而持续收 P2，把 P3 挤出缓存，只有 0.99——用 max 合并信号时，历史的误报会盖过未来的判断。

右栏是一个 PB 级生产集群的 9 小时 trace，以"功耗持平点"为 1：专家手调、只放高 IOPS 表的基线省不了电，不加准入（Admit All）的 IO 吸收接近 0；Shift 线上（Hybrid、最小阈值 3.0、不开重插入）大部分时间高于持平线，存储功耗比纯 HDD 降低 **29%**。曲线为示意，具体数值见论文图 10。

## 总结：3 个核心要点

1. **按功耗算账，异构介质各管一维**：HDD 管容量、flash 管 IO，理想情况下功耗低 3.69 倍；flash 做非持久的透明缓存，Tectonic 一行元数据代码都不用改。
2. **准入比淘汰重要**：训练负载的 scan 和 churn 会冲垮 LRU。Shift 按目录聚合 segment，在回源之前决定准不准入，同时用 PID 把 flash 写入压在寿命上限以下。
3. **作业规格就是未来**：作业启动时就声明了要读哪些分区，Future 信号把这条信息接进缓存决策，平均吸收 3.28 倍于 LRU 的 IO，生产中省下 29% 的存储功耗。
