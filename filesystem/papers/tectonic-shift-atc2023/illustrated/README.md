# Tectonic-Shift: A Composite Storage Fabric for Large-Scale ML Training — 图解

## 论文信息

- 论文：Mark Zhao, Satadru Pan, Niket Agarwal, … , Carole-Jean Wu, Christos Kozyrakis. *Tectonic-Shift: A Composite Storage Fabric for Large-Scale ML Training*, USENIX ATC 2023, pp. 433–449 — <https://www.usenix.org/conference/atc23/presentation/zhao>（[PDF](https://www.usenix.org/system/files/atc23-zhao.pdf)，本地副本：[atc23-zhao.pdf](../atc23-zhao.pdf)）
- 精读文档：[deep-read.md](../deep-read.md)（逐章精读，相关图解已嵌入对应章节）
- HTML 解读：[故事版](../storytelling.html) · [学术版](../academic.html) · [精炼版](../concise.html)
- 前作：[Tectonic（FAST 2021）图解](../../tectonic-fast2021/illustrated/README.md)
- 风格：sketchnote · 中文 · 16:9 · 用于论文阅读笔记
- 页数：10（封面 + 9 页背景 / 机制 / 结果）
- 生成方式：`prompts/*.json` 为每页作图规格；图片由 Codex CLI 内置 imagegen 生成。也可用 `bash generate.sh [页号...]` 走 Giiisp 重新生成（需 `GIIISP_AUTH_TOKEN`）。图为重新绘制的示意图，非论文原图。

## 封面

![封面](00-cover.png)

**一句话**：Meta 的训练数据原来全放在 HDD 版 Tectonic 上，为了扛住训练读的 IO，要多配近 10 倍的盘。Tectonic-Shift 在每个 Tectonic 集群前面透明地加一层 flash 缓存 Shift：HDD 管容量，flash 管 IO。命中率的关键不在淘汰算法，而在**准入**：Shift 读训练作业的数据集规格，只让"将来还会被几个作业读"的数据进 flash。结果是比 LRU flash 缓存多吸收 1.51–3.28 倍 IO，PB 级生产集群的存储功耗下降 29%。

## 第1页：训练数据从哪来、怎么读

![DSI 流水线](01-dsi-pipeline.png)

**讲解**：推荐模型（DLRM）的训练样本来自线上推理日志：经 Scribe 汇集，由 ETL 作业 join、打标签后写进 Hive 表。表按时间（如每小时）不断追加新分区，旧分区定期过期删除；每个分区是 Tectonic 里一个目录下的若干 DWRF 列存文件。工程师提交作业时给出**数据集规格**：读哪些表分区、用哪些特征 ID。DPP Readers 按规格只读所需特征对应的字节区间，并把读合并成约 1 MB 的大 IO，再把样本整理成张量交给 GPU Trainers。这里有两个后面反复用到的前提：作业读什么在启动时就确定了，只是不知道何时读到；每个作业只读一遍（单 epoch）。

## 第2页：为什么要"复合"存储

![硬件设计空间](02-power-design-space.png)

**讲解**：论文以功耗为第一指标，算了满足 100 PB 容量 + 10 TB/s 读带宽所需的功耗（表 1，以"HDD 只满足容量"为 1）。纯 HDD 为了 IO 要多配 9.92 倍容量，按 RS(9,6) 约 1.6 EB 盘，而且 IO 需求的增速是容量需求的 2 倍。纯 flash 满足 IO 很省（1.88），满足容量很贵（6.53）。理想的 HDD + flash 组合中，HDD 用 1.00 管容量，flash 只需补上这些 HDD 自身 IO 之外的部分（1.69），合计 2.69，比纯 HDD 低 3.69 倍。DRAM 不选，因为 DRAM 节点的瓶颈在网卡，flash 节点功耗相近而容量大得多。flash 也不做 Tectonic 内部的分层（会带来 RS 编码、block 迁移元数据和 sub-block 粒度改造），而是做**无元数据、非持久的缓存**。

## 第3页：训练负载为什么难缓存

![负载特征](03-workload.png)

**讲解**：行维度上，85 张表的热度服从幂律，分区热度是多峰的（最新分区最热，另有几组被大作业共同使用的日期区间），大部分 IO 来自读 20 个以上分区的作业。列维度上，作业只用一部分特征，约一半字节（热门特征）承担了几乎全部 IO，所以缓存要按**文件内的字节区间**而不是整文件来做。时间维度上，作业高度异步、持续数小时到数天，复用只发生在少数几个作业之间。综合起来：复用只存在于不同的单 epoch 作业之间，单个作业的工作集就可达 PB 级。这种负载会让通用缓存遭遇 **scan**（冷门作业一次扫描冲掉整个缓存）和 **churn**（热数据被反复淘汰又插入）。

## 第4页：整体架构与四条原则

![整体架构](04-architecture.png)

**讲解**：Shift 是一组 flash 存储节点（SN），挂在一致性哈希环上，客户端按 `hash(blockId)` 选节点；每个 SN 内部用 CacheLib 管理 DRAM 和 SSD，再加一个自研的 Control Plane。四条原则：**透明**（API 和语义与 Tectonic 完全一样，用户零改动）、**简单**（只能经 Client Library 访问，ACL 和文件到 block 的映射都由 Tectonic Metadata Layer 负责；训练数据在不可变的 sealed block 里，不需要缓存失效）、**可扩展**（完全去中心化，决策只在 SN 本地做）、**智能**（从作业规格推断未来访问）。Shift 只服务读，没有 `put`；SN 故障时客户端超时后直接读 Tectonic。

## 第5页：一次读请求的生命周期

![读请求生命周期](05-read-path.png)

**讲解**：Client Library 把 `pread` 拆成若干 block 读，先做**缓存资格**判断：非 ML 流量和冷门表直接读 HDD（①a）；合格的向 Shift 发 `get(blockId, offset, length)`，并捎带文件路径、作业 ID 等 tag（①b）。SN 把 72 MiB 的 block 按 256 KB 切成 segment：全部命中就返回数据（②a）；有缺失时先做**准入**判断（③），只要有一个 segment 不准入，就回一个"不可缓存 miss"，由客户端自己读 HDD（②b）；全部准入时由 SN 回源读 HDD 并插入缓存（④）。插入会引起淘汰（⑤），高优先级的被淘汰 segment 可以**重插入**（⑥）。关键在于：不准入时 SN 根本不碰 HDD，回源只发生一次。

## 第6页：bucket 与优先级

![bucket 与优先级](06-bucket-priority.png)

**讲解**：每个 segment 按所在**目录**（即表分区）归入一个 bucket，决策单元因此从海量 segment 压缩成数量少得多的目录。bucket 的优先级含义是"预计其中每个 segment 近期还会被读几次"，有两种来源：**Historic** 来自请求历史窗口 RHW（默认 6 小时），等于总字节 / 唯一字节；**Future** 来自全局元数据库 GMS 中的作业规格，等于规格里包含这个分区、且还没读完它的活跃作业数。**Hybrid** 取两者最大值。控制面每 10 秒刷新一次所有 bucket 的二元策略：优先级 ≥ AdmitThreshold 就准入，≥ ReinsertThreshold（= 准入阈值 + 1）就重插入。数据面只查表。

## 第7页：阈值调节与 flash 寿命

![阈值调节与 flash 寿命](07-threshold-endurance.png)

**讲解**：准入阈值有两层约束。一是**最小阈值**严格大于 1，冷门负载进不来。二是一个 **PID 反馈环**，让"准入 + 重插入"的写入速率始终低于 flash 耐久上限：写多了就把阈值抬高。只调准入阈值，重插入阈值固定为它加一个偏移，优先保准入。与 CacheLib 自带的 Dynamic 限速相比，Shift 的判断发生在**读 HDD 之前**：Dynamic 要先把数据读进 DRAM 再随机决定是否写 flash，被拒的那次 HDD 读就白做了。实验中 Shift 各策略的 cache fill（HDD 回源读）比 Dynamic 少 96%。

## 第8页：策略评估

![策略评估](08-policy-eval.png)

**讲解**：三种从生产 trace 缩小而来的基准负载（Synchronized、Pipelined、Sequential），6 节点 Shift 集群，以 LRU 为 1。平均 IO 吸收：FIFO 1.31，Historic 1.51，**Future 3.28**，Hybrid 1.67。最能说明问题的是 Pipelined：三个作业分别读 {P1,P2,P3}、{P2,P3}、{P3}，P3 最值得缓存。Historic 要等 P3 被读过才收（0.80）；Future 从规格里知道三个作业都要读 P3，首次读就收（5.84）；Hybrid 因 P2 历史上很热而持续收 P2，把 P3 挤出了缓存（0.99）。写入受限（每节点 100 MB/s）时，Shift 的写入量与 CacheLib Dynamic 相当（差距 5% 以内），IO 吸收是它的 2.14–3.07 倍；不加准入（Admit All）要多写 10.38 倍。

## 第9页：生产结果与经验

![生产结果与经验](09-production.png)

**讲解**：在一个 PB 级生产集群的 9 小时 trace 上，以"功耗持平点"（Shift 至少要吸收多少 IO，加 flash 才不比纯 HDD 费电）为 1：不加准入接近 0；专家手调、只放高 IOPS 表的基线全程低于持平线；Shift Hybrid（最小阈值 3.0、不开重插入）大部分时间高于持平线，存储功耗比纯 HDD 降低 **29%**。经验包括：透明接口让接入、A/B 测试和回滚都只需改配置；这个规模下数据损坏很常见，每个 segment 都存校验和，上线前用影子流量比对；DRAM 优先放 RHW 等元数据。开放问题是缓存感知的数据放置与作业路由，以及在 CacheLib 中支持按优先级淘汰以替代代价高的重插入。

## 总结：3 个核心要点

1. **按功耗算账，异构介质各管一维**：HDD 管容量、flash 管 IO，理想情况下功耗低 3.69 倍；flash 做非持久的透明缓存，Tectonic 一行元数据代码都不用改。
2. **准入比淘汰重要**：训练负载的 scan 和 churn 会冲垮 LRU。Shift 按目录聚合 segment，在回源之前决定准不准入，同时用 PID 把 flash 写入压在寿命上限以下。
3. **作业规格就是未来**：作业启动时就声明了要读哪些分区，Future 优先级把这条信息接进缓存决策，平均吸收 3.28 倍于 LRU 的 IO，生产中省下 29% 的存储功耗。
