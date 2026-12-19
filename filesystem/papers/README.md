# 分布式文件存储论文

本目录收录分布式文件存储领域的论文：已解读的逐篇精读、配套图解与 HTML 解读，以及按主题分类、带解读状态的总索引（原 `README.md` 与待补清单 `papers-to-add.md` 合并于此）。

> 2026-12-19 更新，新增 12 篇。按首次公开年份收录已公开全文的次年会议论文，并标明录用状态。
>
> - **DeepSeek** 于 12 月 18 日公开 [3FS 独立系统论文](3fs-fast2027/deep-read.md)，已列入 FAST 2027 日程。与 [SC 2024 集群论文](fireflyer-aihpc-sc2024/deep-read.md)和 [2025 年开源设计说明](3fs-fireflyer-sc2024/deep-read.md)分列。
> - **11–12 月会议与研讨会**新增 [SHIO](topics/hpc-ai-storage.md#29-shio)、[CASTOR](topics/hpc-ai-storage.md#27-castor)、[Copy2](topics/hpc-ai-storage.md#28-copy2)、[Nimbus](topics/hpc-ai-storage.md#45-nimbus)、[OASIS](topics/new-hardware.md#111-oasis)、[DNoF](topics/new-hardware.md#112-dnof)、[SuperSSD](topics/new-hardware.md#113-superssd) 和 [CephMaestro](topics/client-and-general-techniques.md#46-cephmaestro)。
> - **预印本**新增 [SkyFS 客户端重排](topics/client-and-general-techniques.md#16-skyfs)、[Fast-eAID](topics/client-and-general-techniques.md#36-fast-eaid) 和 [CONVA](topics/new-hardware.md#114-conva)。
>
> 范围：2000 年至 2026 年分布式文件系统、对象 / Blob / 块存储及其直接依赖的基础设施论文，以 FAST / OSDI / SOSP / ATC / EuroSys / NSDI / ASPLOS / SC / SoCC 等系统会议为主，辅以少量期刊、workshop 与工业界技术报告（非同行评审材料均已标注）。
>
> 视角：面向分布式文件系统的设计者与研究者，为新系统设计与既有系统演进提供论文层面的参照。

## 目录

- [1. 目录结构](#1-目录结构)
- [2. 规则与状态标记](#2-规则与状态标记)
- [3. 总览](#3-总览)
- [4. 已完成解读](#4-已完成解读)
- [5. 主题详解文档](#5-主题详解文档)
- [6. 论文分类索引](#6-论文分类索引)
- [7. 阅读建议](#7-阅读建议)
- [8. 总体观察](#8-总体观察)
- [9. 待修正与检索范围](#9-待修正与检索范围)

## 1. 目录结构

```
filesystem/papers/
├── README.md                        本文件：分类总索引 + 解读状态
├── essential-papers-2000-2026.md    重要论文清单（核心必读 25 篇 + 主题清单 + 年份索引）
├── topics/                          五份主题详解（2020 年后论文的小节式解读）
│   ├── industry-production-systems.md
│   ├── metadata-scalability.md
│   ├── new-hardware.md
│   ├── hpc-ai-storage.md
│   └── client-and-general-techniques.md
└── <论文简称>-<会议><年份>/           每篇已解读论文一个目录
    ├── deep-read.md                 逐章精读（解读正文）
    ├── <论文>.pdf                   论文原文本地副本（全套才有）
    ├── storytelling.html            故事版解读（全套才有；部分另有 academic.html、concise.html）
    ├── wechat.html                  公众号复制稿（部分论文另附横版与方形封面）
    └── illustrated/                 生成的产物：图解速览 md、NN-*.png 配图，及其生成源（prompts/*.json + generate.sh，或 src/ 绘图脚本）
```

约定：解读正文（`deep-read.md`、HTML）放在论文目录根部，生成类产物（配图、作图规格、生成脚本、图解速览）统一放在 `illustrated/`。新增一篇论文时按同样结构建目录，并在第 6 节对应系列里更新状态。

## 2. 规则与状态标记

- **归属唯一**：每篇论文只归入一个系列；与其他系列相关时在该系列末尾的"相关"里列出。
- **排序**：系列内按年份升序，同年按会议先后大致排列。
- **状态**：

  | 标记 | 含义 |
  |:--:|------|
  | ✅ 全套 | 逐章精读 + 论文 PDF + 图解（`illustrated/`）+ 故事版 HTML 均已入库 |
  | 📄 精读 | 有逐章精读 `deep-read.md`，尚无图解与 HTML |
  | 📝 简述 | 未单篇精读，但在[主题详解文档](#5-主题详解文档)中有小节或简述 |
  | 📌 列名 | 只在[重要论文清单](essential-papers-2000-2026.md)或主题文档中有一句话 / 一行提及，没有解读 |
  | ⬜ 未收录 | 尚未收录，待补 |

- **优先级**（仅对未完成精读的论文）：**P0** 直接影响本仓库系统调研或主线断点，优先补；**P1** 有明确对照价值；**P2** 相邻方向，按需补。
- **★**：属于[核心必读 25 篇](essential-papers-2000-2026.md#1-核心必读-25-篇)。
- **链接**：已解读的论文链到本仓库文档，其余链到论文出处。"—"表示机构未核实。
- 未收录论文的一句话依据标题与摘要写成，没有读全文；P2 中不少只看了题目，2000–2019 部分凭题目和既有了解撰写，ATC 2026 几篇只有录用列表中的题目与作者，补充时需复核。

## 3. 总览

| 系列 | 主题 | 篇数 | ✅ | 📄 | 📝 | 📌 | ⬜ |
|---|---|---:|---:|---:|---:|---:|---:|
| **一、架构路线与生产系统** | | | | | | | |
| S01 | GFS、HDFS 与 Colossus 一线 | 8 | 0 | 1 | 0 | 5 | 2 |
| S02 | Ceph 一线 | 12 | 0 | 0 | 1 | 6 | 5 |
| S03 | 工业界生产系统（2020 年后） | 17 | 1 | 4 | 0 | 0 | 12 |
| S04 | 经典架构、对象与云存储 | 30 | 0 | 0 | 1 | 10 | 19 |
| **二、元数据** | | | | | | | |
| S05 | 元数据服务与命名空间 | 43 | 2 | 8 | 1 | 12 | 20 |
| **三、数据路径** | | | | | | | |
| S06 | 客户端、缓存与 I/O 路径 | 26 | 0 | 1 | 6 | 3 | 16 |
| S07 | 新硬件：持久内存、RDMA、DPU 与 CXL | 21 | 0 | 4 | 5 | 3 | 9 |
| **四、冗余与一致性** | | | | | | | |
| S08 | 复制、共识与基础组件 | 20 | 0 | 0 | 1 | 14 | 5 |
| S09 | 纠删码与冗余管理 | 28 | 0 | 0 | 5 | 6 | 17 |
| **五、HPC 与 AI** | | | | | | | |
| S10 | 并行文件系统与 HPC | 31 | 0 | 1 | 7 | 8 | 15 |
| S11 | AI 训练存储与 checkpoint | 26 | 2 | 2 | 9 | 1 | 12 |
| **六、可靠性** | | | | | | | |
| S12 | 可靠性、故障实证与测试验证 | 42 | 0 | 0 | 4 | 12 | 26 |
| **合计** | | **304** | **5** | **21** | **40** | **80** | **158** |

已完成解读（✅ + 📄）26 篇，其中全套 5 篇。

## 4. 已完成解读

| 系列 | 论文 | 会议 / 年份 | 状态 | 精读 | 图解 | HTML 解读 |
|---|---|---|:--:|---|---|---|
| S03 | Facebook's Tectonic Filesystem | FAST 2021 | ✅ | [精读](tectonic-fast2021/deep-read.md) | [10 张](tectonic-fast2021/illustrated/README.md) | [故事版](tectonic-fast2021/storytelling.html) · [学术版](tectonic-fast2021/academic.html) · [精炼版](tectonic-fast2021/concise.html) |
| S05 | InfiniFS | FAST 2022 | ✅ | [精读](infinifs-fast2022/deep-read.md) | [8 张](infinifs-fast2022/illustrated/README.md) | [故事版](infinifs-fast2022/storytelling.html) |
| S05 | CFS（Baidu） | EuroSys 2023 | ✅ | [精读](cfs-eurosys2023/deep-read.md) | [8 张](cfs-eurosys2023/illustrated/README.md) | [故事版](cfs-eurosys2023/storytelling.html) |
| S11 | Tectonic-Shift | ATC 2023 | ✅ | [精读](tectonic-shift-atc2023/deep-read.md) | [7 张](tectonic-shift-atc2023/illustrated/tectonic-shift-illustrated.md) | [故事版](tectonic-shift-atc2023/storytelling.html) · [学术版](tectonic-shift-atc2023/academic.html) · [精炼版](tectonic-shift-atc2023/concise.html) |
| S11 | 3FS 独立系统论文 | FAST 2027（已录用，2026-12 公开） | ✅ | [精读](3fs-fast2027/deep-read.md) | [8 张](3fs-fast2027/illustrated/README.md) | [故事版](3fs-fast2027/storytelling.html) · [公众号稿](3fs-fast2027/wechat.html) |
| S01 | Colossus（2021 博客 + 2025 续篇） | 官方博客 | 📄 | [精读](colossus-blog2021/deep-read.md) | | |
| S03 | 盘古 2.0 | FAST 2023 | 📄 | [精读](pangu-fast2023/deep-read.md) | | |
| S03 | Fisc | FAST 2023 | 📄 | [精读](fisc-fast2023/deep-read.md) | | |
| S03 | EBS Glory | FAST 2024 | 📄 | [精读](ebs-fast2024/deep-read.md) | | |
| S03 | DisCoGC | FAST 2026 | 📄 | [精读](discogc-fast2026/deep-read.md) | | |
| S05 | SingularFS | ATC 2023 | 📄 | [精读](singularfs-atc2023/deep-read.md) | | |
| S05 | λFS | ASPLOS 2023 | 📄 | [精读](lambdafs-asplos2023/deep-read.md) | | |
| S05 | FileScale | SoCC 2023 | 📄 | [精读](filescale-socc2023/deep-read.md) | | |
| S05 | Mantle | SOSP 2025 | 📄 | [精读](mantle-sosp2025/deep-read.md) | | |
| S05 | HMFS | SoCC 2025 | 📄 | [精读](hmfs-socc2025/deep-read.md) | | |
| S05 | FalconFS | NSDI 2026 | 📄 | [精读](falconfs-nsdi2026/deep-read.md) | | |
| S05 | MesaFS | EuroSys 2026 | 📄 | [精读](mesafs-eurosys2026/deep-read.md) | | |
| S05 | SwitchFS | EuroSys 2026 | 📄 | [精读](switchfs-eurosys2026/deep-read.md) | | |
| S06 | CacheSack | ATC 2022 | 📄 | [精读](cachesack-atc2022/deep-read.md) | | |
| S07 | Assise | OSDI 2020 | 📄 | [精读](assise-osdi2020/deep-read.md) | | |
| S07 | Octopus+ | ACM TOS 2021 | 📄 | [精读](octopus-plus-tos2021/deep-read.md) | | |
| S07 | LineFS | SOSP 2021 | 📄 | [精读](linefs-sosp2021/deep-read.md) | | |
| S07 | DPFS | SYSTOR 2023 | 📄 | [精读](dpfs-systor2023/deep-read.md) | | |
| S10 | DAOS | SCFA 2020 | 📄 | [精读](daos-scfa2020/deep-read.md) | | |
| S11 | Fire-Flyer AI-HPC | SC 2024 | 📄 | [精读](fireflyer-aihpc-sc2024/deep-read.md) | | |
| S11 | 3FS / Fire-Flyer File System | SC 2024 + 2025 开源报告 | 📄 | [精读](3fs-fireflyer-sc2024/deep-read.md) | | |

全套的下一步候选（已有精读、补图解与故事版即可）：盘古 2.0、FalconFS、SingularFS、Colossus。

## 5. 主题详解文档

五份主题文档只覆盖 2020 年（含）以后的论文，每篇有内容摘要、出处链接与"设计启示"。第 6 节中标 📝 的论文在这里有小节。

1. [工业界大规模生产系统](topics/industry-production-systems.md)：Meta Tectonic / Tectonic-Shift、Alibaba Pangu / Fisc、Baidu CFS、DeepSeek Fire-Flyer 与 3FS、Huawei FalconFS、Google Colossus（博客）与 CacheSack 等。看"真实生产规模下什么设计能活下来"。
2. [元数据扩展性](topics/metadata-scalability.md)：InfiniFS、CFS、SingularFS、λFS、FileScale、Mantle、HMFS、FalconFS、MesaFS、SwitchFS 等。聚焦 namespace 分区、路径解析、rename 原子性、热点与弹性扩容。
3. [新硬件方向](topics/new-hardware.md)：Assise、Octopus+、LineFS、DPFS、DAOS、Famfs、3FS 等。覆盖 persistent memory（含 Optane 停产后的格局）、RDMA、SmartNIC/DPU 卸载与 CXL。
4. [HPC 与 AI 训练存储](topics/hpc-ai-storage.md)：HadaFS、DeltaFS、UnifyFS、GekkoFS、CHFS 等 burst buffer / 超算文件系统，Quiver、SHADE、SiloD 等训练缓存，以及 CheckFreq、Gemini、ByteCheckpoint 等 checkpoint 存储。
5. [客户端与通用技术](topics/client-and-general-techniques.md)：FUSE 优化（XFUSE、RFUSE、FUSE-over-io_uring）、缓存一致性（DFUSE、Concordia）、纠删码（ECWide、wide LRC、Tiger、RepairBoost、ParaRC）、可靠性实证与 crash consistency（Perseus、EBS 演进、Metis 等）。

跨文档重叠：部分论文在多份文档中出现。主文档（详解所在）与其他出现位置如下。

| 论文 | 主文档 | 其他出现位置（视角） |
|------|--------|----------------------|
| Tectonic (FAST 2021) | 工业界生产系统 | 元数据扩展性（namespace 分层 KV 化视角） |
| Tectonic-Shift (ATC 2023) | 工业界生产系统 | HPC/AI 存储（训练 IO 视角，简述） |
| InfiniFS (FAST 2022) | 元数据扩展性 | 工业界生产系统、客户端与通用技术（客户端元数据缓存视角） |
| CFS (EuroSys 2023) | 元数据扩展性 | 工业界生产系统、客户端与通用技术（事务临界区视角） |
| EBS Glory (FAST 2024) | 客户端与通用技术 | 工业界生产系统（简述） |
| Pangu 2.0 (FAST 2023) | 工业界生产系统 | 客户端与通用技术（EC/压缩视角） |
| Fisc (FAST 2023) | 工业界生产系统 | 新硬件（DPU 卸载视角）、客户端与通用技术（轻量客户端视角） |
| SingularFS (ATC 2023) | 元数据扩展性 | 新硬件（PM + RDMA 视角） |
| SwitchFS (EuroSys 2026) | 元数据扩展性 | 新硬件（可编程交换机视角） |
| FalconFS (NSDI 2026) | 元数据扩展性 | 工业界生产系统、HPC/AI 存储（深度学习负载视角） |
| 3FS / Fire-Flyer (SC 2024 + 2025 开源报告) | 工业界生产系统 | 新硬件（RDMA+NVMe 视角）、HPC/AI 存储（AI 负载视角） |
| DPFS (SYSTOR 2023) | 客户端与通用技术 | 新硬件（DPU 视角） |
| DAOS (SCFA 2020) | HPC/AI 存储 | 新硬件（SCM/后 PM 演进视角） |
| Octopus+ (ACM TOS 2021) | 新硬件 | 元数据扩展性（DMS 集中目录、collect-dispatch 事务视角） |

## 6. 论文分类索引

### 一、架构路线与生产系统

#### S01 GFS、HDFS 与 Colossus 一线

单 master + 大块追加写的数据中心文件系统路线，及其开源实现与继任者。

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2003 | ★ [The Google File System](https://doi.org/10.1145/945445.945450) | Google | SOSP | 整条路线的起点：单 master、大块、租约与记录追加；精读时对照 HDFS、Colossus、Tectonic | P0 | 📌 列名 |
| 2009 | [GFS: Evolution on Fast-Forward（访谈）](https://queue.acm.org/detail.cfm?id=1594206) | Google | ACM Queue（非同行评审） | GFS 单 master 的局限与 Colossus 动机；建议与 GFS 合并成一篇 | P1 | 📌 列名 |
| 2010 | ★ [The Hadoop Distributed File System](https://doi.org/10.1109/msst.2010.5496972) | Yahoo! | MSST | GFS 路线的开源实现；HopsFS、FileScale 的改造起点 | P0 | 📌 列名 |
| 2011 | [TidyFS: A Simple and Small Distributed File System](https://www.usenix.org/conference/usenixatc11/tidyfs-simple-and-small-distributed-file-system) | — | ATC | GFS 路线的简化变体 | P1 | ⬜ 未收录 |
| 2013 | [The Quantcast File System](https://doi.org/10.14778/2536222.2536234) | Quantcast | VLDB | HDFS 兼容、默认 Reed-Solomon 的开源实现 | P1 | 📌 列名 |
| 2014 | [Analysis of HDFS Under HBase: A Facebook Messages Case Study](https://www.usenix.org/conference/fast14/technical-sessions/presentation/harter) | — | FAST | HDFS 上层负载与多层复制写放大的实证 | P1 | ⬜ 未收录 |
| 2017 | [Azure Data Lake Store](https://doi.org/10.1145/3035918.3056100) | Microsoft | SIGMOD | 微服务化的文件系统元数据层与分层存储 | P1 | 📌 列名 |
| 2021 | [Colossus（2021 官方博客 + 2025 两篇续篇）](colossus-blog2021/deep-read.md) | Google | 官方博客（非论文） | GFS 继任者：Curator + BigTable 元数据、D 服务器、L4 SSD 缓存 | — | 📄 精读 |

相关：[Scaling Distributed File Systems in Resource-Harvesting Datacenters](https://www.usenix.org/conference/atc17/technical-sessions/presentation/misra)（S04）、[Availability in Globally Distributed Storage Systems](https://www.usenix.org/conference/osdi10/availability-globally-distributed-storage-systems)（S12）、[Bigtable](https://www.usenix.org/conference/osdi-06/bigtable-distributed-storage-system-structured-data)（S08）、[CacheSack](cachesack-atc2022/deep-read.md)（S06）

建议成组阅读：GFS + GFS Evolution + Availability in GDSS，再接已有的 Colossus 精读；HDFS + HopsFS，再接 λFS、FileScale。

#### S02 Ceph 一线

CRUSH 计算放置、RADOS 自治对象层与 MDS 动态子树，直接服务于本仓库 [CephFS 调研](../project/cephfs/README.md)。

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2004 | ★ [Dynamic Metadata Management for Petabyte-scale File Systems](https://doi.org/10.1109/SC.2004.22) | UCSC | SC | 动态子树分区，Ceph MDS 的理论基础；读 Lunule 的前提 | P0 | 📌 列名 |
| 2006 | ★ [Ceph: A Scalable, High-Performance Distributed File System](https://www.usenix.org/conference/osdi-06/ceph-scalable-high-performance-distributed-file-system) | UCSC | OSDI | CRUSH 计算放置替代中心映射表；CephFS 调研的原始论文 | P0 | 📌 列名 |
| 2006 | [CRUSH](https://doi.org/10.1109/sc.2006.19) | UCSC | SC | 可计算的伪随机放置算法；MAPX 的基础 | P0 | 📌 列名 |
| 2007 | [RADOS](https://doi.org/10.1145/1374596.1374606) | UCSC | PDSW | 对象层的自治复制、故障检测与恢复 | P0 | 📌 列名 |
| 2013 | [Performance and Scalability Evaluation of the Ceph Parallel File System](https://doi.org/10.1145/2538542.2538562) | — | PDSW | Ceph 早期 HPC 评估 | P2 | ⬜ 未收录 |
| 2015 | [Mantle: A Programmable Metadata Load Balancer for the Ceph File System](https://doi.org/10.1145/2807591.2807607) | UCSC | SC | MDS 负载均衡策略可编程化（与 2025 年同名论文区分），与 Lunule 成对 | P1 | 📌 列名 |
| 2019 | ★ [File Systems Unfit as Distributed Storage Backends（BlueStore）](https://doi.org/10.1145/3341301.3359656) | Red Hat / UCSC | SOSP | 为什么分布式存储最终绕开本地文件系统；SeaStore 的前作 | P0 | 📌 列名 |
| 2020 | [MAPX: Controlled Data Migration in the Expansion of Decentralized Object-Based Storage Systems](https://www.usenix.org/conference/fast20/presentation/wang-li) | 滴滴 / 国防科大 / 上交 | FAST | 给 CRUSH 加时间维度以控制扩容迁移 | P1 | ⬜ 未收录 |
| 2021 | [Lunule: An Agile and Judicious Metadata Load Balancer for CephFS](https://doi.org/10.1145/3458817.3476196) | 中科大 / 内华达大学里诺分校 | SC | CephFS 动态子树分区的负载失衡问题，CephFS 调研文档未引用 | P0 | ⬜ 未收录 |
| 2025 | [Towards Agile and Judicious Metadata Load Balancing for Ceph File System via Matrix-based Modeling](https://doi.org/10.1145/3721483) | 中科大等 | ACM TOS | Lunule 的期刊后续，建议与 Lunule 合并成一篇 | P2 | ⬜ 未收录 |
| 2026 | [SeaStore: Redesigning Ceph's Storage Backend for CPU-Efficient NVMe Performance](https://sigops.org/s/conferences/atc/2026/accepted.html) | 韩国航空大学 / DDN / IBM | ATC | BlueStore 的继任后端，与 CephFS 调研强相关 | P0 | ⬜ 未收录 |
| 2026 | [CephMaestro: A Safety-Gated AI Agent for Natural-Language Ceph Storage Management](topics/client-and-general-techniques.md#46-cephmaestro) | Georgia State University | [ICPADS](https://arxiv.org/abs/2611.35236) | 把 Ceph 运维计划与变更执行分开，按风险决定是否需要确认 | P2 | 📝 简述 |

建议成组阅读：Dynamic Metadata + Ceph + CRUSH + RADOS + BlueStore；Lunule + SeaStore + MAPX（补 CephFS）。

#### S03 工业界生产系统（2020 年后）

真实生产规模下的整体设计与演进。AI 训练专用系统见 S11，块存储与对象存储的经典论文见 S04。

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2021 | ★ [Facebook's Tectonic Filesystem: Efficiency from Exascale](tectonic-fast2021/deep-read.md) | Meta | FAST | 把 Haystack、f4、HDFS 合并成单一 EB 级文件系统，元数据 KV 化分片 | — | ✅ 全套 |
| 2021 | [When Cloud Storage Meets RDMA](https://www.usenix.org/conference/nsdi21/presentation/gao) | 南京大学 / 阿里巴巴 | NSDI | 盘古存储网络引入 RDMA 的工程经验；盘古、Fisc 两篇精读都引用 | P0 | ⬜ 未收录 |
| 2023 | ★ [More Than Capacity: Performance-oriented Evolution of Pangu in Alibaba](pangu-fast2023/deep-read.md) | Alibaba | FAST | 100 Gbps 网络 + SSD 前提下重写数据路径 | — | 📄 精读 |
| 2023 | [Fisc: A Large-scale Cloud-native-oriented File System](fisc-fast2023/deep-read.md) | Alibaba | FAST | 薄客户端 + DPU 卸载的云原生文件系统接入层 | — | 📄 精读 |
| 2023 | [Empowering Azure Storage with RDMA](https://www.usenix.org/conference/nsdi23/presentation/bai) | Microsoft | NSDI | Azure 区域级（跨数据中心）RDMA 部署，与上一条成对阅读 | P1 | ⬜ 未收录 |
| 2023 | [SMRSTORE: A Storage Engine for Cloud Object Storage on HM-SMR Drives](https://www.usenix.org/conference/fast23/presentation/zhou) | 阿里巴巴 | FAST | 直接在 HM-SMR 盘上实现 chunk store 接口；盘古精读已引用 | P1 | ⬜ 未收录 |
| 2023 | [Project Silica: Towards Sustainable Cloud Archival Storage in Glass](https://doi.org/10.1145/3600006.3613208) | Microsoft | SOSP | 玻璃介质归档存储，与 TapeOBS 同属归档方向 | P2 | ⬜ 未收录 |
| 2024 | [What's the Story in EBS Glory](ebs-fast2024/deep-read.md) | Alibaba | FAST | 云块存储十年三代演进与经验，与盘古配套 | — | 📄 精读 |
| 2024 | [Burstable Cloud Block Storage with Data Processing Units](https://www.usenix.org/conference/osdi24/presentation/shu) | 北京大学 / 阿里云 | OSDI | 块存储 DPU 存储代理的突发能力，EBS Glory 的后续 | P2 | ⬜ 未收录 |
| 2024 | [I/O in a Flash: Evolution of ONTAP to Low-Latency SSDs](https://www.usenix.org/conference/fast24/presentation/curtis-maury) | NetApp | FAST | 为 HDD 设计的企业存储系统改造读路径 | P2 | ⬜ 未收录 |
| 2025 | [Insights Gained from Delivering Two Generations of AI Supercomputers and Storage Solutions in IBM Cloud](https://www.usenix.org/conference/fast25/presentation/seelam) | IBM | FAST | 云上 AI 超算与存储方案的交付经验 | P2 | ⬜ 未收录 |
| 2026 | [Discard-Based GC for Distributed Log-Structured Storage（DisCoGC）](discogc-fast2026/deep-read.md) | ByteDance | FAST | 日志结构分布式存储用 discard 结合 compaction 回收空间 | — | 📄 精读 |
| 2026 | [ACOS: Apple's Geo-Distributed Object Store at Exabyte Scale](https://www.usenix.org/conference/fast26/presentation/baron) | Apple | FAST | 生产十年以上、数 EB 对象的跨地域对象存储；补 Apple 与 geo 复制主题 | P0 | ⬜ 未收录 |
| 2026 | [Cost-efficient Archive Cloud Storage with Tape（TapeOBS）](https://www.usenix.org/conference/fast26/presentation/wang) | 清华 / 华为云 | FAST | 磁带归档云存储的设计与部署 | P1 | ⬜ 未收录 |
| 2026 | ["Range as a Key" is the Key! Fast and Compact Cloud Block Store Index with RASK](https://www.usenix.org/conference/fast26/presentation/zhao) | 上交 / 阿里巴巴 | FAST | 块存储索引按范围而非按块组织以节省内存 | P2 | ⬜ 未收录 |
| 2026 | [TCO-driven Storage Provisioning for Exascale Data Centers](https://doi.org/10.1145/3767295.3803599) | CMU / Google / Microsoft | EuroSys | EB 级下 HDD/SSD 配比的 TCO 分析 | P2 | ⬜ 未收录 |
| 2026 | [Workload Analysis of a Production BigData-Storage Cluster for ML and Data Analytics](https://sigops.org/s/conferences/atc/2026/accepted.html) | 清华 / 字节跳动 | ATC | 字节大数据存储集群的负载刻画，与 DisCoGC 同一作者群 | P1 | ⬜ 未收录 |

相关：[Tectonic-Shift](tectonic-shift-atc2023/deep-read.md)、[Fire-Flyer AI-HPC](fireflyer-aihpc-sc2024/deep-read.md)、[3FS](3fs-fireflyer-sc2024/deep-read.md)（S11）、[CFS](cfs-eurosys2023/deep-read.md)、[FalconFS](falconfs-nsdi2026/deep-read.md)（S05）、[Colossus](colossus-blog2021/deep-read.md)（S01）、[Physalia](essential-papers-2000-2026.md#2-大规模生产系统与架构路线)（S08）

#### S04 经典架构、对象与云存储

2000–2019 年的 Blob / 对象 / 云存储与通用集群存储架构，以及与之相关的综述。

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2000 | [OceanStore: An Architecture for Global-Scale Persistent Storage](https://doi.org/10.1145/378993.379239) | UC Berkeley | ASPLOS | 广域持久存储，与 FARSITE 同期 | P2 | ⬜ 未收录 |
| 2004 | [Boxwood: Abstractions as the Foundation for Storage Infrastructure](https://www.usenix.org/legacy/event/osdi04/tech/maccormick.html) | Microsoft Research | OSDI | 分布式抽象之上构建文件系统 | P2 | ⬜ 未收录 |
| 2004 | [Explicit Control in the Batch-Aware Distributed File System](https://www.usenix.org/legacy/event/nsdi04/tech/bent.html) | — | NSDI | 面向批处理负载的显式控制 | P2 | ⬜ 未收录 |
| 2005 | [Ursa Minor: Versatile Cluster-based Storage](https://www.usenix.org/conference/fast-05/ursa-minor-versatile-cluster-based-storage) | CMU | FAST | 按对象选择冗余方案的早期集群存储 | P2 | ⬜ 未收录 |
| 2007 | [Data ONTAP GX: A Scalable Storage Cluster](https://www.usenix.org/legacy/event/fast07/tech/eisler.html) | NetApp | FAST | FlexGroup 之前的集群化尝试 | P2 | ⬜ 未收录 |
| 2008 | [Avoiding the Disk Bottleneck in the Data Domain Deduplication File System](https://www.usenix.org/legacy/event/fast08/tech/zhu.html) | Data Domain | FAST | 去重存储的索引与局部性设计 | P2 | 📌 列名 |
| 2010 | ★ [Finding a Needle in Haystack: Facebook's Photo Storage](https://www.usenix.org/conference/osdi10/finding-needle-haystack-facebooks-photo-storage) | Facebook | OSDI | 小对象打包进大文件 + 内存索引；SeaweedFS、FastDFS trunk 的机制来源 | P0 | 📌 列名 |
| 2011 | ★ [Windows Azure Storage](https://doi.org/10.1145/2043556.2043571) | Microsoft | SOSP | 流层 / 分区层分离的强一致云存储；盘古、EBS 的对照 | P0 | 📌 列名 |
| 2011 | [BlobSeer: Next-Generation Data Management for Large Scale Infrastructures](https://doi.org/10.1016/j.jpdc.2010.08.004) | — | JPDC | 版本化 blob 存储 | P2 | ⬜ 未收录 |
| 2012 | [Flat Datacenter Storage](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/nightingale) | Microsoft Research | OSDI | 全互联网络下的扁平 blob 存储，去掉数据局部性假设 | P1 | 📌 列名 |
| 2012 | [Walnut: A Unified Cloud Object Store](https://doi.org/10.1145/2213836.2213947) | — | SIGMOD | 统一对象存储 | P2 | ⬜ 未收录 |
| 2012 | [Gnothi: Separating Data and Metadata for Efficient and Available Storage Replication](https://www.usenix.org/conference/atc12/technical-sessions/presentation/wang) | — | ATC | 数据与元数据分离复制 | P2 | ⬜ 未收录 |
| 2013 | [Robustness in the Salus Scalable Block Store](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/wang_yang) | UT Austin 等 | NSDI | 端到端校验的块存储 | P2 | ⬜ 未收录 |
| 2014 | ★ [f4: Facebook's Warm BLOB Storage System](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/muralidhar) | Facebook | OSDI | 热 / 温分层，用 EC 换容量效率；Tectonic 的前身之一 | P1 | 📌 列名 |
| 2014 | [Pelican: A Building Block for Exascale Cold Data Storage](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/balakrishnan) | Microsoft Research | OSDI | 受电力/冷却约束的冷存储机架，与 TapeOBS 对照 | P2 | 📌 列名 |
| 2014 | [Tachyon](https://doi.org/10.1145/2670979.2670985) | UC Berkeley | SoCC | 计算框架之上的内存级存储层（后为 Alluxio），对照 JuiceFS | P1 | 📌 列名 |
| 2014 | [Blizzard: Fast, Cloud-scale Block Storage for Cloud-oblivious Applications](https://www.usenix.org/conference/nsdi14/technical-sessions/presentation/mickens) | Microsoft Research 等 | NSDI | FDS 之上的块存储 | P2 | ⬜ 未收录 |
| 2014 | [SCFS: A Shared Cloud-backed File System](https://www.usenix.org/conference/atc14/technical-sessions/presentation/bessani) | — | ATC | 云存储后端文件系统，对照 JuiceFS | P2 | ⬜ 未收录 |
| 2015 | [Atlas: Baidu's Key-Value Storage System for Cloud Data](https://doi.org/10.1109/msst.2015.7208288) | 百度 | MSST | 百度云数据存储，Baidu CFS 之前的系统 | P2 | ⬜ 未收录 |
| 2016 | [Ambry: LinkedIn's Scalable Geo-Distributed Object Store](https://doi.org/10.1145/2882903.2903738) | LinkedIn | SIGMOD | 跨地域 blob 存储，与 ACOS 对照 | P1 | 📌 列名 |
| 2016 | [The Design and Implementation of the Warp Transactional Filesystem](https://www.usenix.org/conference/nsdi16/technical-sessions/presentation/escriva) | — | NSDI | 事务性分布式文件系统 | P2 | ⬜ 未收录 |
| 2016 | [The Freeze-Frame File System](https://doi.org/10.1145/2987550.2987578) | — | SoCC | 按时间点一致读取的文件系统 | P2 | ⬜ 未收录 |
| 2017 | [Scaling Distributed File Systems in Resource-Harvesting Datacenters](https://www.usenix.org/conference/atc17/technical-sessions/presentation/misra) | — | ATC | HDFS 联邦与扩展 | P1 | ⬜ 未收录 |
| 2018 | [PolarFS](https://doi.org/10.14778/3229863.3229872) | Alibaba | VLDB | 用户态 RDMA/SPDK + ParallelRaft，数据库专用分布式文件系统 | P1 | 📌 列名 |
| 2019 | [CFS: A Distributed File System for Large Scale Container Platforms（ChubaoFS / CubeFS）](https://doi.org/10.1145/3299869.3314046) | JD | SIGMOD | CubeFS 调研的原始论文 | P0 | 📌 列名 |
| 2019 | [URSA: Hybrid Block Storage for Cloud-Scale Virtual Disks](https://doi.org/10.1145/3302424.3303967) | 阿里巴巴 / 国防科大 / 美团等 | EuroSys | EBS 精读的对照系统之一 | P1 | ⬜ 未收录 |
| 2019 | [Everyone Loves File: File Storage Service (FSS) in Oracle Cloud Infrastructure](https://www.usenix.org/conference/atc19/presentation/kuszmaul) | Oracle | ATC | 公有云文件服务的设计论文，仓库无同类 | P1 | ⬜ 未收录 |
| 2019 | [FlexGroup Volumes: A Distributed WAFL File System](https://www.usenix.org/conference/atc19/presentation/kesavan) | NetApp | ATC | 企业级横向扩展 NAS 的命名空间分布 | P1 | ⬜ 未收录 |
| 2022 | [Survey of Distributed File System Design Choices](https://doi.org/10.1145/3465405) | NetApp | ACM TOS | DFS 设计选择综述，可与各系统调研文档对照 | P2 | ⬜ 未收录 |
| 2026 | [OASIS: Object-Based Analytics Storage for Multi-Layer SQL Offloading in Scientific Tabular Workloads](topics/new-hardware.md#111-oasis) | 西江大学 / SK hynix / LANL | [SC](https://sc26.supercomputing.org/proceedings/papers/paper_pages/pap806.html) | 在对象存储的多个处理层间选择 SQL 执行边界，减少中间数据搬运 | P1 | 📝 简述 |

### 二、元数据

#### S05 元数据服务与命名空间

namespace 分区、路径解析、rename 原子性、热点与弹性扩容。Ceph MDS 相关见 S02。

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2002 | [FARSITE](https://www.usenix.org/conference/osdi-02/farsite-federated-available-and-reliable-storage-incompletely-trusted-environment) | Microsoft Research | OSDI | 无服务器、部分可信环境；与 2006 目录服务论文合读 | P2 | 📌 列名 |
| 2006 | [Distributed Directory Service in the Farsite File System](https://www.usenix.org/legacy/event/osdi06/tech/douceur.html) | Microsoft Research | OSDI | 目录分区与跨分区 rename 的早期方案 | P1 | ⬜ 未收录 |
| 2009 | [Adaptive and Scalable Metadata Management to Support a Trillion Files](https://doi.org/10.1145/1654059.1654086) | — | SC | 大规模目录自适应划分 | P1 | ⬜ 未收录 |
| 2009 | [Spyglass: Fast, Scalable Metadata Search for Large-Scale Storage Systems](https://www.usenix.org/conference/fast-09/spyglass-fast-scalable-metadata-search-large-scale-storage-systems) | — | FAST | 元数据检索，GUFI 的先行工作 | P2 | ⬜ 未收录 |
| 2010 | [A Transparently-Scalable Metadata Service for the Ursa Minor Storage System](https://www.usenix.org/conference/usenix-atc-10/transparently-scalable-metadata-service-ursa-minor-storage-system) | CMU 等 | ATC | 跨分区元数据操作，GIGA+ 同期的另一路线 | P1 | ⬜ 未收录 |
| 2011 | ★ [Scale and Concurrency of GIGA+](https://www.usenix.org/conference/fast11/scale-and-concurrency-giga-file-system-directories-millions-files) | CMU | FAST | 单目录内可分裂的哈希分片；IndexFS 的前提 | P1 | 📌 列名 |
| 2011 | [Parallel I/O and the Metadata Wall](https://doi.org/10.1145/2159352.2159356) | — | PDSW | HPC 元数据瓶颈的问题陈述 | P2 | ⬜ 未收录 |
| 2013 | [TABLEFS](https://www.usenix.org/conference/atc13/technical-sessions/presentation/ren) | CMU | ATC | 元数据放进 LSM 树，IndexFS 的单机基础 | P1 | 📌 列名 |
| 2014 | ★ [IndexFS](https://doi.org/10.1109/sc.2014.25) | CMU | SC | 元数据落 LSM 树 + 无状态客户端缓存 + 批量插入 | P0 | 📌 列名 |
| 2014 | [BatchFS: Scaling the File System Control Plane with Client-Funded Metadata Servers](https://doi.org/10.1109/pdsw.2014.7) | CMU 等 | PDSW | IndexFS 到 DeltaFS 之间的一环 | P1 | ⬜ 未收录 |
| 2014 | [From Research to Practice: Experiences Engineering a Production Metadata Database for a Scale Out File System](https://www.usenix.org/conference/fast14/technical-sessions/presentation/johnson) | — | FAST | 横向扩展文件系统的生产元数据库经验 | P1 | ⬜ 未收录 |
| 2015 | [CalvinFS](https://www.usenix.org/conference/fast15/technical-sessions/presentation/thomson) | Yale | FAST | 确定性事务承载元数据，FileScale 同一课题组的前作 | P1 | 📌 列名 |
| 2015 | [ShardFS vs. IndexFS](https://doi.org/10.1145/2806777.2806844) | CMU | SoCC | 目录复制与分片两条路线的对比 | P1 | 📌 列名 |
| 2015 | [DeltaFS（初始提案）](https://doi.org/10.1145/2834976.2834984) | CMU / LANL | PDSW | 无专用元数据服务器的初始提案，与 SC 2021 版合并 | P2 | 📌 列名 |
| 2017 | ★ [HopsFS](https://www.usenix.org/conference/fast17/technical-sessions/presentation/niazi) | KTH / Logical Clocks | FAST | NameNode 状态迁入 NewSQL；λFS 的改造对象与基线 | P0 | 📌 列名 |
| 2017 | [LocoFS](https://doi.org/10.1145/3126908.3126928) | 清华 | SC | 目录与文件元数据解耦，InfiniFS 的先声 | P1 | 📌 列名 |
| 2020 | [Pacon: Improving Scalability and Efficiency of Metadata Service through Partial Consistency](https://doi.org/10.1109/ipdps47924.2020.00105) | 中山大学 / 亚利桑那州立大学 | IPDPS | 按应用放松一致性的 HPC 元数据 | P1 | ⬜ 未收录 |
| 2020 | [HopsFS-S3: Extending Object Stores with POSIX-like Semantics and more](https://doi.org/10.1145/3429357.3430521) | KTH | Middleware（industry track） | 对象存储 + 外置元数据的强语义文件系统，JuiceFS 路线的学术对照 | P1 | ⬜ 未收录 |
| 2021 | [DeltaFS: A Scalable No-Ground-Truth Filesystem for Massively-Parallel Computing](topics/hpc-ai-storage.md) | CMU / LANL | SC | 元数据即数据、批量导入，HPC 创建风暴的解法 | P0 | 📝 简述 |
| 2022 | ★ [InfiniFS: An Efficient Metadata Service for Large-Scale Distributed Filesystems](infinifs-fast2022/deep-read.md) | 清华 | FAST | 访问-内容解耦分区 + 推测式路径解析，千亿级文件 | — | ✅ 全套 |
| 2022 | [MetaWBC: POSIX-Compliant Metadata Write-Back Caching for Distributed File Systems](https://doi.org/10.1109/sc41404.2022.00061) | 华中科大 / 之江实验室 / JGU Mainz 等 | SC | 符合 POSIX 的客户端元数据写回缓存 | P0 | ⬜ 未收录 |
| 2022 | [GUFI: Fast, Secure File System Metadata Search for Both Privileged and Unprivileged Users](https://doi.org/10.1109/sc41404.2022.00062) | LANL 等 | SC | 保留权限的层级元数据索引；元数据检索方向目前空白 | P1 | ⬜ 未收录 |
| 2022 | [The State of the Art of Metadata Managements in Large-Scale Distributed File Systems](https://doi.org/10.1109/tpds.2022.3170574) | 中科院等 | TPDS | 元数据管理综述，适合作为专题入口 | P1 | ⬜ 未收录 |
| 2022 | [LDPP: A Learned Directory Placement Policy in Distributed File Systems](https://doi.org/10.1145/3545008.3545057) | 华中科大 / 华为 | ICPP | 学习式目录放置 | P2 | ⬜ 未收录 |
| 2023 | [CFS: Scaling Metadata Service for Distributed File System via Pruned Scope of Critical Sections](cfs-eurosys2023/deep-read.md) | 中科大 / Baidu | EuroSys | 分层组织 + 单分片原子原语，去掉 2PC 缩小临界区 | — | ✅ 全套 |
| 2023 | [SingularFS: A Billion-Scale Distributed File System Using a Single Metadata Server](singularfs-atc2023/deep-read.md) | 清华 | ATC | 单元数据服务器 + PM/RDMA 达到十亿文件级 | — | 📄 精读 |
| 2023 | [λFS: Scalable and Elastic DFS Metadata Service using Serverless Functions](lambdafs-asplos2023/deep-read.md) | GMU 等 | ASPLOS | NameNode 改写成 serverless 函数的弹性元数据缓存层 | — | 📄 精读 |
| 2023 | [FileScale: Fast and Elastic Metadata Management for Distributed File Systems](filescale-socc2023/deep-read.md) | UMD | SoCC | 前缀独占写回缓存 + DDBMS 跨分区事务的三层架构 | — | 📄 精读 |
| 2023 | [Xfast: Extreme File Attribute Stat Acceleration for Lustre](https://doi.org/10.1145/3581784.3607080) | 之江实验室 / JGU Mainz / Intel | SC | Lustre 目录遍历 stat 加速；仓库只有一行提及 | P1 | 📌 列名 |
| 2023 | [ArkFS: A Distributed File System on Object Storage for Archiving Data in HPC Environment](https://doi.org/10.1109/ipdps54959.2023.00038) | 首尔大学 | IPDPS | 对象存储之上、去中心化元数据的文件系统，与 JuiceFS 对照 | P1 | ⬜ 未收录 |
| 2023 | [Low-Latency and Scalable Full-path Indexing Metadata Service for Distributed File Systems](https://doi.org/10.1109/iccd58817.2023.00051) | 华中科大 | ICCD | 全路径索引路线，与 FileScale 对照 | P2 | ⬜ 未收录 |
| 2025 | [Mantle: Efficient Hierarchical Metadata Management for Cloud Object Storage](mantle-sosp2025/deep-read.md) | 中科大 / Baidu / 清华 | SOSP | TafDB + 每命名空间 IndexNode 的两层元数据 | — | 📄 精读 |
| 2025 | [HMFS: Decoupling Directory Semantics from Metadata Indexing](hmfs-socc2025/deep-read.md) | 清华 | SoCC | PM 哈希表点查 + 目录内链表，无日志崩溃一致 | — | 📄 精读 |
| 2025 | [Cheetah: Metadata Aggregation for Fast Object Storage without Distributed Ordering](https://doi.org/10.1145/3689031.3696080) | 厦门大学 / 上交 / 清华等 | EuroSys | 聚合卷元数据与偏移元数据，去掉对象 put 的分布式排序 | P1 | ⬜ 未收录 |
| 2025 | [Origami: Efficient ML-Driven Metadata Load Balancing for Distributed File Systems](https://doi.org/10.1145/3754598.3754617) | 中国电信等 | ICPP | 机器学习驱动的元数据均衡 | P2 | ⬜ 未收录 |
| 2025 | [Bridging Metadata Service and CXL: A Metadata-Grained and Directory-Aware Storage Engine](https://doi.org/10.1109/cluster59342.2025.11186458) | — | CLUSTER | CXL 与元数据引擎的结合 | P2 | ⬜ 未收录 |
| 2026 | [FalconFS: Distributed File System for Large-Scale Deep Learning Pipeline](falconfs-nsdi2026/deep-read.md) | Huawei / 上交 IPADS | NSDI | 文件名哈希 + 选择性重定向，单 RPC 路径解析 | — | 📄 精读 |
| 2026 | [MesaFS: An I/O-Efficient Metadata Service for Distributed File Systems](mesafs-eurosys2026/deep-read.md) | 清华 | EuroSys | 不变式感知有序更新 + WO-HTree，多数更新只写一次 SSD | — | 📄 精读 |
| 2026 | [SwitchFS: Asynchronous Metadata Updates with In-Network Coordination](switchfs-eurosys2026/deep-read.md) | 上交 IPADS | EuroSys | 父目录更新异步记入 change-log，Tofino 网内跟踪脏目录 | — | 📄 精读 |
| 2026 | [Fletch: File-System Metadata Caching in Programmable Switches](https://doi.org/10.1109/ton.2026.3726917) | 香港中文大学 / 厦门大学 | IEEE ToN | 交换机内元数据缓存；仓库中标"待确认"，现已有正式出处 | P1 | 📌 列名 |
| 2026 | [SwitchDelta（SwitchΔ）: Asynchronous Metadata Updating with In-Network Data Visibility](https://doi.org/10.1109/icde65706.2026.00031) | 清华 / 南京大学 / 华为 | ICDE | 元数据更新移出关键路径、由交换机提供数据可见性 | P1 | 📌 列名 |
| 2026 | [Switch-Assisted Hybrid Metadata Service for Large-Scale Distributed File Systems](https://doi.org/10.1109/tpds.2026.3758243) | 天津大学 / 港科大 / 南京大学 | TPDS | 层级与扁平命名空间的混合方案，网内方向第三篇 | P1 | ⬜ 未收录 |
| 2026 | [Lustre Query: Periodic Offline Metadata Monitoring from MDT Backups](https://doi.org/10.1145/3806645.3816126) | — | HPDC | 从 MDT 备份离线分析 Lustre 元数据，与 GUFI 合读 | P2 | ⬜ 未收录 |

相关：[Dynamic Metadata Management](https://doi.org/10.1109/SC.2004.22)、[Mantle（SC 2015）](https://doi.org/10.1145/2807591.2807607)、[Lunule](https://doi.org/10.1145/3458817.3476196)（S02）、[Tectonic](tectonic-fast2021/deep-read.md)（S03）、[Octopus+](octopus-plus-tos2021/deep-read.md)（S07）

建议成组阅读：GIGA+ + TABLEFS + IndexFS + ShardFS，再接 LocoFS、InfiniFS；Fletch + SwitchDelta + Switch-Assisted，对照 SwitchFS。

### 三、数据路径

#### S06 客户端、缓存与 I/O 路径

FUSE 与内核通道、客户端缓存一致性、分布式锁、flash 缓存准入。

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2005 | [Speculative Execution in a Distributed File System](https://doi.org/10.1145/1095810.1095829) | — | SOSP | 客户端推测执行掩盖同步延迟 | P2 | ⬜ 未收录 |
| 2010 | [Panache: A Parallel File System Cache for Global File Access](https://www.usenix.org/conference/fast-10/panache-parallel-file-system-cache-global-file-access) | IBM | FAST | GPFS 之上的广域并行缓存 | P2 | 📌 列名 |
| 2013 | [Janus: Optimal Flash Provisioning for Cloud Storage Workloads](https://www.usenix.org/conference/atc13/technical-sessions/presentation/albrecht) | Google | ATC | Colossus flash 配置，CacheSack 的前置工作 | P2 | ⬜ 未收录 |
| 2017 | ★ [To FUSE or Not to FUSE](https://www.usenix.org/conference/fast17/technical-sessions/presentation/vangoor) | Stony Brook | FAST | FUSE 开销的系统性量化；XFUSE / RFUSE 的起点 | P1 | 📌 列名 |
| 2019 | [ExtFUSE](https://www.usenix.org/conference/atc19/presentation/bijlani) | Stony Brook / Google | ATC | 用 eBPF 把部分 FUSE 处理下沉到内核 | P2 | 📌 列名 |
| 2020 | [The CacheLib Caching Engine: Design and Experiences at Scale](https://www.usenix.org/conference/osdi20/presentation/berg) | Meta 等 | OSDI | Tectonic-Shift 的底层缓存引擎，CacheSack 精读的对照对象 | P1 | ⬜ 未收录 |
| 2021 | [XFUSE: An Infrastructure for Running Filesystem Services in User Space](topics/client-and-general-techniques.md) | Alibaba | ATC | 生产环境 FUSE 的并行化与热升级 | P1 | 📝 简述 |
| 2021 | [Concordia: DSM with In-Network Cache Coherence](topics/client-and-general-techniques.md) | — | FAST | 交换机辅助的分布式共享内存缓存一致性 | P2 | 📝 简述 |
| 2021 | [NVMM-Oriented Hierarchical Persistent Client Caching for Lustre](https://doi.org/10.1145/3404190) | 华中科大 / JGU Mainz | ACM TOS | Lustre 客户端持久缓存 | P2 | ⬜ 未收录 |
| 2022 | [CacheSack: Admission Optimization for Google Datacenter Flash Caches](cachesack-atc2022/deep-read.md) | Google | ATC | Colossus Flash Cache 的分类准入，分数背包 + TTL 近似 LRU | — | 📄 精读 |
| 2022 | [SeqDLM: A Sequencer-Based Distributed Lock Manager for Efficient Shared File Access](https://doi.org/10.1109/sc41404.2022.00060) | 清华 / 阿里巴巴 / 无锡超算 | SC | 并行写下的排序式锁，直接对照 Lustre LDLM | P1 | ⬜ 未收录 |
| 2024 | [RFUSE: Modernizing Userspace Filesystem Framework for Scalable Kernel-Userspace Communication](topics/client-and-general-techniques.md) | 首尔大学 | FAST | 每核 ring channel 的 FUSE 通道重构 | P1 | 📝 简述 |
| 2024 | [Combining Buffered I/O and Direct I/O in Distributed File Systems](https://www.usenix.org/conference/fast24/presentation/qian) | DDN / Whamcloud / JGU Mainz / 清华等 | FAST | 按 I/O 大小与锁竞争动态切换缓冲与直接 I/O | P0 | ⬜ 未收录 |
| 2024 | [Baleen: ML Admission & Prefetching for Flash Caches](https://www.usenix.org/conference/fast24/presentation/wong) | CMU / Meta 等 | FAST | flash 缓存准入与预取，与 CacheSack 对照 | P2 | ⬜ 未收录 |
| 2025 | [FUSE-over-io_uring](topics/client-and-general-techniques.md) | Linux 内核社区 | Linux 6.14（内核工程，非论文） | FUSE 通道正式并入 io_uring | P2 | 📝 简述 |
| 2025 | [DFUSE: Strongly Consistent Write-Back Kernel Caching for Distributed File Systems](topics/client-and-general-techniques.md) | — | SoCC | 分布式文件系统写回缓存的强一致方案 | P1 | 📝 简述 |
| 2025 | [A Fast, Efficient, and Strongly-Consistent Object Store](https://doi.org/10.1145/3772052.3772272) | Northeastern University | SoCC | 面向小读写的 S3 兼容存储，对照 SeaweedFS | P1 | ⬜ 未收录 |
| 2026 | [Umap: Revisiting Memory-Mapped I/O on Distributed File Systems for Efficient Matrix Access](https://www.usenix.org/conference/osdi26/presentation/he-yongchao) | 清华 / ScitiX AI / 北京大学等 | OSDI（Operational Systems） | 生产中 DFS 上 mmap 的活锁、低吞吐和内存膨胀 | P0 | ⬜ 未收录 |
| 2026 | [Lockify: Understanding Linux Distributed Lock Management Overheads in Shared Storage](https://www.usenix.org/conference/fast26/presentation/park) | 成均馆大学 | FAST | 内核 DLM 低竞争时的加锁开销，与 Lustre LDLM 对照 | P1 | ⬜ 未收录 |
| 2026 | [CETOFS: A High-Performance File System with Host-Server Collaboration for Remote Storage](https://www.usenix.org/conference/fast26/presentation/jia) | 中科院计算所 | FAST | 分离式 NVMe SSD 上主机与存储端协作 | P1 | ⬜ 未收录 |
| 2026 | [Cache-Centric Multi-Resource Allocation for Storage Services（HARE）](https://www.usenix.org/conference/fast26/presentation/ye) | 威斯康星大学 | FAST | 多租户多资源分配，与 Tectonic 的 TrafficGroup 对照 | P2 | ⬜ 未收录 |
| 2026 | [A Logically Disaggregated Cache for Replicated Storage Systems](https://doi.org/10.1145/3767295.3803608) | UIUC | EuroSys | 消除副本间重复缓存 | P2 | ⬜ 未收录 |
| 2026 | [Rearchitecting Buffered I/O in the Era of High-Bandwidth SSDs](https://www.usenix.org/conference/fast26/presentation/zhan) | 华中科大 | FAST | 缓冲写路径重构（单机），客户端页缓存可借鉴 | P2 | ⬜ 未收录 |
| 2026 | [Oxbow: A Coordinated Architecture for Multi-Component File Systems](https://www.usenix.org/conference/osdi26/presentation/kim-jongyul) | UIUC / KAIST | OSDI | 内核、用户态与设备协同的文件系统（单机） | P2 | ⬜ 未收录 |
| 2026 | [WriteGuards: Distributed Storage Support for Strongly Consistent Caches](https://www.usenix.org/conference/osdi26/presentation/mao-ziming-writeguards) | UC Berkeley / Databricks 等 | OSDI | 键范围粒度的可线性化缓存 | P2 | ⬜ 未收录 |
| 2026 | [Similarity-Aware Client-Side Reordering for Server-Side Storage Compression in Distributed File Systems（SkyFS）](topics/client-and-general-techniques.md#16-skyfs) | 国科大 / 中科院计算所 / 北京交大等 | [arXiv（预印本）](https://arxiv.org/abs/2611.22847) | 客户端在有限窗口内重排相似块，提升服务端压缩率 | P1 | 📝 简述 |

相关：[Fisc](fisc-fast2023/deep-read.md)（S03，轻量客户端）、[DPFS](dpfs-systor2023/deep-read.md)（S07，DPU 卸载客户端）、[Tectonic-Shift](tectonic-shift-atc2023/deep-read.md)（S11，应用感知 flash 缓存）

建议成组阅读：MetaWBC + SeqDLM + Lockify + Combining Buffered/Direct I/O（补 Lustre 与客户端缓存、锁）。

#### S07 新硬件：持久内存、RDMA、DPU 与 CXL

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2017 | [Octopus: An RDMA-enabled Distributed Persistent Memory File System（会议版）](https://www.usenix.org/conference/atc17/technical-sessions/presentation/lu) | 清华 | ATC | PM + RDMA 一体化；已有 Octopus+ 精读覆盖主要内容 | P2 | 📌 列名 |
| 2017 | [Strata: A Cross Media File System](https://doi.org/10.1145/3132747.3132770) | UT Austin 等 | SOSP | Assise 的前身思路（操作日志 + 摘要） | P2 | ⬜ 未收录 |
| 2019 | [Orion: A Distributed File System for Non-Volatile Main Memory and RDMA-Capable Networks](https://www.usenix.org/conference/fast19/presentation/yang) | UCSD | FAST | 内核态 PM + RDMA，单边 RDMA 元数据访问 | P2 | 📌 列名 |
| 2019 | [SplitFS: Reducing Software Overhead in File Systems for Persistent Memory](https://doi.org/10.1145/3341301.3359631) | UT Austin 等 | SOSP | 用户态数据路径 + 内核元数据的分工 | P2 | ⬜ 未收录 |
| 2020 | [Assise: Performance and Availability via Client-local NVM in a Distributed File System](assise-osdi2020/deep-read.md) | UW / KTH / KAIST / UT Austin 等 | OSDI | 客户端本地 NVM 作为一致性缓存与复制起点 | — | 📄 精读 |
| 2020 | [Pegasus: Tolerating Skewed Workloads in Distributed Storage with In-Network Coherence Directories](https://www.usenix.org/conference/osdi20/presentation/li-jialin) | — | OSDI | 交换机内一致性目录，SwitchFS 精读已引用 | P1 | ⬜ 未收录 |
| 2021 | [LineFS: Efficient SmartNIC Offload of a DFS with Pipeline Parallelism](linefs-sosp2021/deep-read.md) | KAIST 等 | SOSP（Best Paper） | 后台任务流水线卸载到 BlueField SmartNIC | — | 📄 精读 |
| 2021 | [Octopus+: An RDMA-Enabled Distributed Persistent Memory File System](octopus-plus-tos2021/deep-read.md) | 清华 | ACM TOS | RDMA 原语揉进文件系统内部机制，Octopus 的期刊扩展 | — | 📄 精读 |
| 2022 | [Building Blocks for Network-Accelerated Distributed File Systems](https://doi.org/10.1109/sc41404.2022.00015) | ETH Zurich | SC | 复制、纠删码等 DFS 策略下沉到网卡，补 LineFS 之外的卸载路线 | P1 | ⬜ 未收录 |
| 2022 | [Hydra: A Decentralized File System for Persistent Memory and RDMA Networks](https://doi.org/10.1109/tpds.2022.3180369) | 上交 / 清华 | TPDS | 去中心化 PM + RDMA 文件系统 | P2 | ⬜ 未收录 |
| 2023 | [DPFS: DPU-Powered File System Virtualization](dpfs-systor2023/deep-read.md) | IBM Research / VU Amsterdam | SYSTOR | 现成 DPU + virtio-fs 把云文件系统客户端卸载出租户主机 | — | 📄 精读 |
| 2023 | [Disaggregated RAID Storage in Modern Datacenters](https://doi.org/10.1145/3582016.3582027) | 北京大学等 | ASPLOS | 远端块设备上的 RAID | P2 | ⬜ 未收录 |
| 2024 | [DPC: DPU-accelerated High-Performance File System Client](topics/new-hardware.md) | 重庆大学等 | ICPP | 文件系统客户端卸载到 DPU | P1 | 📝 简述 |
| 2024 | [Ethane: An Asymmetric File System for Disaggregated Persistent Memory](https://www.usenix.org/conference/atc24/presentation/cai) | 南航 / 河海大学 / 南京大学 | ATC | 分离式持久内存文件系统，补 Assise / Octopus+ 之后的 PM 路线 | P1 | ⬜ 未收录 |
| 2024 | [Cheap & Fast File-aaS for AI by Combining Scale-out Virtiofs, Block layouts and Delegations](https://doi.org/10.1145/3688351.3689167) | — | SYSTOR | virtiofs + DPU 的文件服务，DPFS 路线延续 | P2 | ⬜ 未收录 |
| 2025 | [Famfs（CXL 共享内存 fs-dax）](topics/new-hardware.md) | Micron | FAST poster + 内核 RFC | CXL 共享内存上的 fs-dax 文件系统 | P2 | 📝 简述 |
| 2026 | [DPC: A Distributed Page Cache over CXL](https://doi.org/10.48550/arxiv.2604.19494) | — | arXiv（预印本） | CXL 分布式页缓存；仓库已有一行简述，待正式出处 | P2 | 📌 列名 |
| 2026 | [DAXFS: A Lock-Free Shared Filesystem for CXL Disaggregated Memory](https://arxiv.org/abs/2604.01620) | — | arXiv（预印本） | CXL 共享文件系统，Famfs 的对照；待正式出处 | P2 | ⬜ 未收录 |
| 2026 | [DNoF: Rearchitecting the Collaborative I/O Processing Stack Between CPU and DPU for NVMe Over Fabrics](topics/new-hardware.md#112-dnof) | 国防科大 | [SC](https://sc26.supercomputing.org/proceedings/papers/paper_pages/pap182.html) | 在 CPU 和 DPU 之间分配远程 NVMe-oF 请求处理工作 | P1 | 📝 简述 |
| 2026 | [SuperSSD: Rethinking JBOF to Break the Cost-Performance Trade-Off in All-Flash Storage](topics/new-hardware.md#113-superssd) | Flyslice / 合肥工业大学 / Altera | [SC](https://sc26.supercomputing.org/proceedings/papers/paper_pages/pap447.html) | 在全闪存盘柜中统一网络协议转换和存储处理，减少重复搬运 | P1 | 📝 简述 |
| 2026 | [SmartNIC-Accelerated Object Access for Distributed NVMe Storage（CONVA）](topics/new-hardware.md#114-conva) | 汉诺威莱布尼茨大学 | [arXiv（预印本）](https://arxiv.org/abs/2612.14951) | SmartNIC 将对象请求直接转换成 NVMe 命令，并支持跨节点转发 | P1 | 📝 简述 |

相关：[SingularFS](singularfs-atc2023/deep-read.md)、[HMFS](hmfs-socc2025/deep-read.md)、[SwitchFS](switchfs-eurosys2026/deep-read.md)（S05）、[DAOS](daos-scfa2020/deep-read.md)（S10）、[Concordia](topics/client-and-general-techniques.md)（S06）

### 四、冗余与一致性

#### S08 复制、共识与基础组件

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2001 | [Paxos Made Simple](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf) | Microsoft Research | ACM SIGACT News（非会议） | Paxos 的可读版本，背景材料 | P2 | 📌 列名 |
| 2004 | ★ [Chain Replication for Supporting High Throughput and Availability](https://www.usenix.org/conference/osdi-04/chain-replication-supporting-high-throughput-and-availability) | Cornell | OSDI | 链式复制协议，与 CRAQ 合读 | P1 | 📌 列名 |
| 2006 | [The Chubby Lock Service](https://www.usenix.org/conference/osdi-06/chubby-lock-service-loosely-coupled-distributed-systems) | Google | OSDI | 粗粒度锁协调服务，GFS master 选举依赖 | P2 | 📌 列名 |
| 2006 | [Bigtable](https://www.usenix.org/conference/osdi-06/bigtable-distributed-storage-system-structured-data) | Google | OSDI | GFS 的主要上层，Colossus 元数据宿主 | P1 | 📌 列名 |
| 2007 | [Dynamo](https://doi.org/10.1145/1294261.1294281) | Amazon | SOSP | 一致性哈希 + 最终一致，与 GFS 相对的去中心化路线 | P2 | 📌 列名 |
| 2007 | [Sinfonia](https://doi.org/10.1145/1294261.1294278) | HP Labs | SOSP | mini-transaction 抽象 | P2 | 📌 列名 |
| 2007 | [Paxos Made Live](https://doi.org/10.1145/1281100.1281103) | Google | PODC | 共识工程化 | P2 | 📌 列名 |
| 2009 | ★ [Object Storage on CRAQ](https://www.usenix.org/conference/usenix-09/object-storage-craq-high-throughput-chain-replication-read-mostly-workloads) | Princeton | ATC | 链式复制的读扩展；3FS 数据复制协议的来源 | P0 | 📌 列名 |
| 2010 | ★ [ZooKeeper](https://www.usenix.org/conference/usenix-atc-10/zookeeper-wait-free-coordination-internet-scale-systems) | Yahoo! | ATC | 分布式协调服务，HDFS HA 等依赖 | P2 | 📌 列名 |
| 2012 | [Spanner](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/corbett) | Google | OSDI | TrueTime + 跨地域 Paxos，全局一致背景 | P2 | 📌 列名 |
| 2012 | [CORFU: A Shared Log Design for Flash Clusters](https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/balakrishnan) | Microsoft Research 等 | NSDI | 共享日志路线起点 | P2 | ⬜ 未收录 |
| 2013 | [Copysets](https://www.usenix.org/conference/atc13/technical-sessions/presentation/cidon) | Stanford | ATC | 放置组合数与丢失概率，3FS 链表布局的参照 | P1 | 📌 列名 |
| 2014 | ★ [Raft](https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro) | Stanford | ATC | 元数据/控制面共识的事实标准，背景材料 | P2 | 📌 列名 |
| 2018 | [Protocol-Aware Recovery for Consensus-Based Storage](https://www.usenix.org/conference/fast18/presentation/alagappan) | 威斯康星大学 | FAST | 共识存储的局部损坏恢复，承接 Redundancy Does Not Imply Fault Tolerance | P1 | ⬜ 未收录 |
| 2020 | [Fine-Grained Replicated State Machines for a Cluster Storage System](https://www.usenix.org/conference/nsdi20/presentation/liu-ming) | 华盛顿大学 / 密歇根大学 / Nutanix | NSDI | 把每个 KV 对当作独立复制状态机的块存储元数据索引 | P1 | ⬜ 未收录 |
| 2020 | [Strong and Efficient Consistency with Consistency-Aware Durability](https://www.usenix.org/conference/fast20/presentation/ganesan) | 威斯康星大学 | FAST | 持久化与一致性协同（ZooKeeper 改造） | P2 | ⬜ 未收录 |
| 2020 | [Millions of Tiny Databases（Physalia）](essential-papers-2000-2026.md#2-大规模生产系统与架构路线) | AWS | NSDI | 为 EBS 提供配置存储的细粒度共识单元，"爆炸半径"设计 | P1 | 📌 列名 |
| 2021 | [FoundationDB: A Distributed Unbundled Transactional Key Value Store](essential-papers-2000-2026.md#2-大规模生产系统与架构路线) | Apple / Snowflake | SIGMOD | 3FS 等外置元数据事务层的依赖，确定性模拟测试 | P1 | 📌 列名 |
| 2021 | [Exploiting Nil-Externality for Fast Replicated Storage](https://doi.org/10.1145/3477132.3483543) | VMware / 威斯康星大学 | SOSP | 利用接口语义加速复制写 | P1 | ⬜ 未收录 |
| 2026 | [Fast Paxos meets Erasure-Codes and Elastic Quorums（Fast-eAID）](topics/client-and-general-techniques.md#36-fast-eaid) | UCSB / 科罗拉多大学博尔德分校 | [arXiv（预印本）](https://arxiv.org/abs/2612.12481) | 用纠删码分散提案数据，快速路径和领导者接管路径复用同一编码 | P1 | 📝 简述 |

建议成组阅读：Chain Replication + CRAQ，再接 3FS。

#### S09 纠删码与冗余管理

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2010 | ★ [Network Coding for Distributed Storage Systems](https://doi.org/10.1109/TIT.2010.2054295) | USC / UC Berkeley | IEEE TIT | 再生码理论，定义修复带宽下界 | P2 | 📌 列名 |
| 2012 | ★ [Erasure Coding in Windows Azure Storage](https://www.usenix.org/conference/atc12/technical-sessions/presentation/huang) | Microsoft | ATC | LRC 生产引入，与 WAS 合读 | P1 | 📌 列名 |
| 2013 | [XORing Elephants](https://doi.org/10.14778/2535573.2488339) | USC / Facebook | VLDB | HDFS 上的 LRC | P2 | 📌 列名 |
| 2014 | [Hitchhiker](https://doi.org/10.1145/2619239.2626325) | UC Berkeley / Facebook | SIGCOMM | 在 RS 上叠加 piggyback 降低修复 I/O | P2 | 📌 列名 |
| 2014 | [Parity Logging with Reserved Space](https://www.usenix.org/conference/fast14/technical-sessions/presentation/chan) | 香港中文大学 | FAST | EC 更新，TSUE 的前置 | P2 | ⬜ 未收录 |
| 2015 | [A Tale of Two Erasure Codes in HDFS](https://www.usenix.org/conference/fast15/technical-sessions/presentation/xia) | — | FAST | 按冷热切换两种码，Morph 转码方向的早期工作 | P1 | ⬜ 未收录 |
| 2016 | [EC-Cache: Load-Balanced, Low-Latency Cluster Caching with Online Erasure Coding](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/rashmi) | — | OSDI | EC 用于集群缓存 | P2 | ⬜ 未收录 |
| 2017 | [Giza](https://www.usenix.org/conference/atc17/technical-sessions/presentation/chen-yu-lin) | Microsoft | ATC | 跨数据中心 EC，与 ACOS 对照 | P2 | 📌 列名 |
| 2017 | [Repair Pipelining for Erasure-Coded Storage](https://www.usenix.org/conference/atc17/technical-sessions/presentation/li-runhui) | 香港中文大学等 | ATC | 单块修复流水线，RepairBoost 的前置 | P2 | ⬜ 未收录 |
| 2017 | [PARIX: Speculative Partial Writes in Erasure-Coded Systems](https://www.usenix.org/conference/atc17/technical-sessions/presentation/li-huiba) | — | ATC | EC 部分写 | P2 | ⬜ 未收录 |
| 2018 | [Clay Codes](https://www.usenix.org/conference/fast18/presentation/vajha) | IISc 等 | FAST | 实用 MSR 码，已进入 Ceph | P2 | 📌 列名 |
| 2019 | [Cluster Storage Systems Gotta Have HeART](https://www.usenix.org/conference/fast19/presentation/kadekodi) | CMU 等 | FAST | PACEMAKER / Tiger 的起点 | P1 | ⬜ 未收录 |
| 2019 | [OpenEC: Toward Unified and Configurable Erasure Coding Management](https://www.usenix.org/conference/fast19/presentation/li) | 香港中文大学等 | FAST | 可配置 EC 管理框架 | P2 | ⬜ 未收录 |
| 2020 | [PACEMAKER: Avoiding HeART Attacks in Storage Clusters with Disk-Adaptive Redundancy](https://www.usenix.org/conference/osdi20/presentation/kadekodi) | CMU 等 | OSDI | Tiger 的直接前作，缺它则演进线断开 | P1 | ⬜ 未收录 |
| 2021 | [ECWide: Exploiting Combined Locality for Wide-Stripe Erasure Coding](topics/client-and-general-techniques.md) | 中科大 / CUHK | FAST | 宽条带纠删码降低冗余率 | P2 | 📝 简述 |
| 2021 | [RepairBoost: Boosting Full-Node Repair in Erasure-Coded Storage](topics/client-and-general-techniques.md) | CUHK 等 | ATC | 整节点修复的调度与并行 | P2 | 📝 简述 |
| 2022 | [Tiger: Disk-Adaptive Redundancy Without Placement Restrictions](topics/client-and-general-techniques.md) | CMU | OSDI | 按磁盘可靠性自适应调整冗余 | P1 | 📝 简述 |
| 2023 | [Practical Design Considerations for Wide Locally Recoverable Codes](topics/client-and-general-techniques.md) | Google 等 | FAST | 生产宽 LRC 的参数选择 | P2 | 📝 简述 |
| 2023 | [ParaRC: Embracing Sub-Packetization for Repair Parallelization in MSR-Coded Storage](topics/client-and-general-techniques.md) | CUHK 等 | FAST | MSR 码修复的并行化 | P2 | 📝 简述 |
| 2023 | [Design Considerations and Analysis of Multi-Level Erasure Coding in Large-Scale Data Centers](https://doi.org/10.1145/3581784.3607072) | 芝加哥大学 / LANL / Seagate 等 | SC | 多级 EC 的系统性分析 | P1 | ⬜ 未收录 |
| 2024 | [Morph: Efficient File-Lifetime Redundancy Management for Cluster File Systems](https://doi.org/10.1145/3694715.3695981) | CMU / Google | SOSP | 文件生命周期内的冗余转码，Tiger 一线的关键后续 | P0 | ⬜ 未收录 |
| 2024 | [CoRD: Combining Raid and Delta for Fast Partial Updates in Erasure-Coded Storage Clusters](https://doi.org/10.1109/sc41406.2024.00113) | 华中科大 / 海康威视 | SC | EC 部分更新，与 TSUE 合读 | P2 | ⬜ 未收录 |
| 2025 | [Okapi: Decoupling Data Striping and Redundancy Grouping in Cluster File Systems](https://www.usenix.org/conference/osdi25/presentation/athlur) | CMU / Google | OSDI | 条带化与冗余分组解耦，与 Morph 成对 | P0 | ⬜ 未收录 |
| 2025 | [TSUE: A Two-Stage Data Update Method for an Erasure Coded Cluster File System](https://doi.org/10.1145/3731545.3731577) | 中科院计算所 / 特拉华大学 | HPDC | EC 集群文件系统的更新路径 | P1 | ⬜ 未收录 |
| 2025 | [Revisiting Network Coding for Warm Blob Storage](https://www.usenix.org/conference/fast25/presentation/gan) | 华中科大等 | FAST | 非系统 MSR 码用于温数据 | P2 | ⬜ 未收录 |
| 2025 | [A Survey of the Past, Present, and Future of Erasure Coding for Storage Systems](https://doi.org/10.1145/3708994) | 厦门大学 / 香港中文大学 / 华中科大 / 清华 | ACM TOS | 纠删码综述，适合作为专题入口 | P2 | ⬜ 未收录 |
| 2026 | [LESS is More for I/O-Efficient Repairs in Erasure-Coded Storage](https://www.usenix.org/conference/fast26/presentation/cheng) | 香港中文大学等 | FAST | 同时降低修复读量与寻道 | P1 | ⬜ 未收录 |
| 2026 | [DRBoost: Boosting Degraded Read Performance in MSR-Coded Storage Clusters](https://www.usenix.org/conference/fast26/presentation/niu) | 清华 | FAST | MSR 降级读，ParaRC 的后续方向 | P2 | ⬜ 未收录 |

建议成组阅读：Morph + Okapi + PACEMAKER（冗余管理演进）。

### 五、HPC 与 AI

#### S10 并行文件系统与 HPC

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2000 | [PVFS: A Parallel File System for Linux Clusters](https://www.usenix.org/conference/als-2000/pvfs-parallel-file-system-linux-clusters) | Clemson / ANL | Annual Linux Showcase | 早期开源并行文件系统 | P2 | 📌 列名 |
| 2002 | [GPFS: A Shared-Disk File System for Large Computing Clusters](https://www.usenix.org/conference/fast-02/gpfs-shared-disk-file-system-large-computing-clusters) | IBM | FAST | 共享磁盘 + 分布式锁，对照 Lustre LDLM、Lockify | P1 | 📌 列名 |
| 2003 | [Lustre: Building a File System for 1,000-node Clusters](https://www.kernel.org/doc/ols/2003/ols2003-pages-380-386.pdf) | Cluster File Systems | OLS（非同行评审） | Lustre 调研的公开原始说明 | P1 | 📌 列名 |
| 2008 | [Scalable Performance of the Panasas Parallel File System](https://www.usenix.org/conference/fast-08/scalable-performance-panasas-parallel-file-system) | Panasas | FAST | 对象存储设备 + 客户端 RAID | P1 | 📌 列名 |
| 2009 | [PLFS: A Checkpoint Filesystem for Parallel Applications](https://doi.org/10.1145/1654059.1654081) | LANL / CMU | SC | N-1 转 N-N 的 checkpoint | P1 | 📌 列名 |
| 2010 | [Efficient Object Storage Journaling in a Distributed Parallel File System](https://www.usenix.org/legacy/event/fast10/tech/full_papers/oral.pdf) | ORNL 等 | FAST | Lustre OST 日志优化 | P2 | ⬜ 未收录 |
| 2011 | [On the Duality of Data-Intensive File System Design: Reconciling HDFS and PVFS](https://doi.org/10.1145/2063384.2063474) | — | SC | HDFS 与并行文件系统的对照 | P2 | ⬜ 未收录 |
| 2012 | [On the Role of Burst Buffers in Leadership-Class Storage Systems](https://doi.org/10.1109/msst.2012.6232369) | — | MSST | burst buffer 方向的起点 | P1 | ⬜ 未收录 |
| 2014 | [Best Practices and Lessons Learned from Deploying and Operating Large-Scale Data-Centric Parallel File Systems](https://doi.org/10.1109/sc.2014.23) | — | SC | 大规模并行文件系统部署与运维经验 | P1 | ⬜ 未收录 |
| 2016 | [An Ephemeral Burst-Buffer File System for Scientific Applications（BurstFS）](https://doi.org/10.1109/sc.2016.68) | Florida State / ORNL / LLNL | SC | UnifyFS 前身，建议与 UnifyFS 合读 | P1 | 📌 列名 |
| 2016 | [DAOS and Friends: A Proposal for an Exascale Storage System](https://doi.org/10.1109/sc.2016.49) | — | SC | 已有 DAOS 精读的前身 | P1 | ⬜ 未收录 |
| 2018 | [GekkoFS（会议版）](https://doi.org/10.1109/cluster.2018.00049) | JGU Mainz / BSC | CLUSTER | 放弃 POSIX 完备性换元数据吞吐，与期刊版合并 | P2 | 📌 列名 |
| 2018 | [A Year in the Life of a Parallel File System](https://doi.org/10.1109/sc.2018.00077) | NERSC / ANL 等 | SC | 生产 PFS 一年的性能与故障实测 | P1 | 📌 列名 |
| 2020 | [DAOS: A Scale-Out High Performance Storage Stack for Storage Class Memory](daos-scfa2020/deep-read.md) | Intel | SCFA | 全用户态、面向 Optane PM + NVMe 的对象存储栈 | — | 📄 精读 |
| 2020 | [GekkoFS（期刊扩展版）](topics/hpc-ai-storage.md) | JGU Mainz / BSC | JCST | 临时分布式文件系统的期刊扩展 | P2 | 📝 简述 |
| 2020 | [GIFT: A Coupon Based Throttle-and-Reward Mechanism for Fair and Efficient I/O Bandwidth Management](https://www.usenix.org/conference/fast20/presentation/patel-gift) | Northeastern / Nutanix | FAST | 并行存储带宽公平 | P2 | ⬜ 未收录 |
| 2020 | [Uncovering Access, Reuse, and Sharing Characteristics of I/O-Intensive Files on Large-Scale Production HPC Systems](https://www.usenix.org/conference/fast20/presentation/patel-hpc-systems) | Northeastern / LBNL | FAST | 超算文件访问特征 | P2 | ⬜ 未收录 |
| 2021 | [File System Semantics Requirements of HPC Applications](https://doi.org/10.1145/3431379.3460637) | UIUC / LLNL | HPDC | HPC 应用到底需要多强的 POSIX 语义 | P1 | ⬜ 未收录 |
| 2022 | [CHFS: Parallel Consistent Hashing File System for Node-local PM](topics/hpc-ai-storage.md) | 筑波大学 | HPC Asia | 节点本地 PM 上的一致性哈希并行文件系统 | P2 | 📝 简述 |
| 2022 | [The Role of Storage Target Allocation in Applications' I/O Performance with BeeGFS](https://doi.org/10.1109/cluster51413.2022.00039) | CNRS / Inria 等 | CLUSTER | 少有的 BeeGFS 专题实证 | P2 | ⬜ 未收录 |
| 2023 | [HadaFS: Bridging Local and Shared Burst Buffer for Exascale Supercomputers](topics/hpc-ai-storage.md) | 无锡超算 / 清华 | FAST | 神威超算 burst buffer 文件系统 | P0 | 📝 简述 |
| 2023 | [UnifyFS: A User-level Shared File System for Unified Access to Distributed Local Storage](topics/hpc-ai-storage.md) | ORNL / LLNL | IPDPS | BurstFS 的生产化版本 | P1 | 📝 简述 |
| 2024 | [PeakFS: An Ultra-High Performance Parallel File System via Computing-Network-Storage Co-Optimization](https://doi.org/10.1109/tpds.2024.3485754) | 华中科大等 | TPDS | 多核 + RDMA + NVMe 协同的并行文件系统 | P1 | ⬜ 未收录 |
| 2024 | [Formal Definitions and Performance Comparison of Consistency Models for Parallel File Systems](https://doi.org/10.1109/tpds.2024.3391058) | LLNL / UIUC | TPDS | 并行文件系统一致性模型的形式化 | P1 | ⬜ 未收录 |
| 2024 | [FINCHFS: Design of Ad-Hoc File System for I/O Heavy HPC Workloads](https://doi.org/10.1109/cluster59578.2024.00045) | 筑波大学 | CLUSTER | CHFS 团队的后续 ad-hoc 文件系统 | P2 | ⬜ 未收录 |
| 2025 | [STELLAR: Storage Tuning Engine Leveraging LLM Autonomous Reasoning for HPC Parallel File Systems](https://doi.org/10.1145/3712285.3759887) | 特拉华大学 / ANL | SC | 大模型自动调参并行文件系统 | P2 | ⬜ 未收录 |
| 2026 | [CARAT: Client-Side Adaptive RPC and Cache Co-Tuning for Parallel File Systems](https://doi.org/10.1109/ipdps65963.2026.00110) | 特拉华大学 / PNNL / 爱荷华州立 | IPDPS | 客户端 RPC 与缓存联合在线调优 | P2 | ⬜ 未收录 |
| 2026 | [Storage Evolution for Exascale Supercomputers: Lessons from Sunway TaihuLight to OceanLight](https://sigops.org/s/conferences/atc/2026/accepted.html) | 天津大学 / 清华 | ATC | 神威两代超算的存储演进，与 HadaFS 配套 | P0 | ⬜ 未收录 |
| 2026 | [Measurement-Driven Contention-Aware, Herd-Safe Stripe Placement for Lustre（CASTOR）](topics/hpc-ai-storage.md#27-castor) | 美因茨大学 | [PDSW](https://sc26.supercomputing.org/proceedings/workshops/workshop_pages/ws_pdsw103.html) | 探测 Lustre 各 OST 的实时竞争程度，按作业决定是否调整条带放置 | P0 | 📝 简述 |
| 2026 | [Copy2: Data Sync Tool For High Performance Storages](topics/hpc-ai-storage.md#28-copy2) | Georgia Tech | [PDSW](https://sc26.supercomputing.org/proceedings/workshops/workshop_pages/ws_pdsw120.html) | 并行遍历元数据，在内存受限的跨文件系统迁移中保留硬链接 | P1 | 📝 简述 |
| 2026 | [A Tale of Scale: Enabling Scalable and Holistic Storage QoS for Exascale HPC Systems（SHIO）](topics/hpc-ai-storage.md#29-shio) | INESC TEC / 米尼奥大学 / AIST / TACC | [Middleware](https://doi.org/10.1145/3801927.3858650) | 分层控制器为跨节点作业协调共享文件系统带宽 | P1 | 📝 简述 |

相关：[DeltaFS（SC 2021）](topics/hpc-ai-storage.md)、[Pacon](https://doi.org/10.1109/ipdps47924.2020.00105)（S05）、[Lustre 调研](../project/lustre/README.md)、[BeeGFS 调研](../project/beegfs/README.md)

#### S11 AI 训练存储与 checkpoint

训练数据读取、训练缓存、checkpoint 与面向 AI 的整机存储。

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2020 | [Quiver: An Informed Storage Cache for Deep Learning](topics/hpc-ai-storage.md) | MSR India | FAST | 训练感知的缓存替换，AI 存储缓存研究的起点 | P2 | 📝 简述 |
| 2020 | [DIESEL: A Dataset-Based Distributed Storage and Caching System for Large-Scale Deep Learning Training](https://doi.org/10.1145/3404397.3404472) | — | ICPP | 面向训练数据集的存储与缓存；Tectonic-Shift 精读已引用 | P1 | ⬜ 未收录 |
| 2021 | [Analyzing and Mitigating Data Stalls in DNN Training（CoorDL）](essential-papers-2000-2026.md#7-hpc-并行文件系统与-ai-训练存储) | UT Austin / MSR | VLDB | 量化训练中的数据加载停顿 | P2 | 📌 列名 |
| 2021 | [CheckFreq: Frequent, Fine-Grained DNN Checkpointing](topics/hpc-ai-storage.md) | UT Austin / MSR | FAST | 高频 checkpoint 的流水线化 | P2 | 📝 简述 |
| 2022 | [Understanding Data Storage and Ingestion for Large-Scale Deep Recommendation Model Training](https://doi.org/10.1145/3470496.3533044) | Meta / Stanford | ISCA | Meta 训练数据存储与摄取管线刻画，Tectonic-Shift 的负载背景 | P0 | ⬜ 未收录 |
| 2022 | [Check-N-Run: A Checkpointing System for Training Deep Learning Recommendation Models](topics/hpc-ai-storage.md) | Meta / USC | NSDI | 推荐模型的增量、量化 checkpoint | P2 | 📝 简述 |
| 2022 | [Fluid: Dataset Abstraction and Elastic Acceleration for Cloud-native DL](topics/hpc-ai-storage.md) | 南大 / Alibaba | ICDE | 云原生训练的数据集抽象与弹性加速 | P2 | 📝 简述 |
| 2022 | [Cachew: Machine Learning Input Data Processing as a Service](https://www.usenix.org/conference/atc22/presentation/graur) | ETH Zurich / Google | ATC | 输入管线的服务化与自动缓存；Tectonic-Shift 精读已引用 | P1 | ⬜ 未收录 |
| 2023 | [SHADE: Enable Fundamental Cacheability for Distributed Deep Learning Training](topics/hpc-ai-storage.md) | Virginia Tech | FAST | 按样本重要性缓存 | P2 | 📝 简述 |
| 2023 | [SiloD: A Co-design of Caching and Scheduling for Deep Learning Clusters](topics/hpc-ai-storage.md) | MSR 等 | EuroSys | 缓存与调度协同 | P2 | 📝 简述 |
| 2023 | [Gemini: Fast Failure Recovery in Distributed Training with In-Memory Checkpoints](topics/hpc-ai-storage.md) | Rice / AWS | SOSP | 内存级 checkpoint 与快速恢复 | P2 | 📝 简述 |
| 2023 | [Tectonic-Shift: A Composite Storage Fabric for Large-Scale ML Training](tectonic-shift-atc2023/deep-read.md) | Meta / Stanford | ATC | HDD Tectonic 前的透明 flash 缓存，按作业规格准入，功耗 −29% | — | ✅ 全套 |
| 2024 | [Fire-Flyer AI-HPC: A Cost-Effective Software-Hardware Co-Design for Deep Learning](fireflyer-aihpc-sc2024/deep-read.md) | DeepSeek | SC | 万卡 PCIe A100 集群的整机软硬协同 | — | 📄 精读 |
| 2025 | [3FS（Fire-Flyer File System）](3fs-fireflyer-sc2024/deep-read.md) | DeepSeek | SC 2024 + 2025 开源报告（非同行评审） | 无状态 meta + FoundationDB + CRAQ + 全闪 RDMA | — | 📄 精读 |
| 2025 | [ByteCheckpoint: A Unified Checkpointing System for Large Foundation Models](topics/hpc-ai-storage.md) | ByteDance / HKU | NSDI | 大模型训练 checkpoint 的统一存储层 | P0 | 📝 简述 |
| 2025 | [Universal Checkpointing](https://www.usenix.org/conference/atc25/presentation/lian) | UIUC 等 | ATC | 并行度可变的 checkpoint，与 ByteCheckpoint 对照 | P1 | ⬜ 未收录 |
| 2025 | [OS2G: A High-Performance DPU Offloading Architecture for GPU-based Deep Learning with Object Storage](https://doi.org/10.1145/3676641.3716265) | 浙江大学 / 阿里巴巴 | ASPLOS | 对象存储客户端卸载到 DPU 服务训练 | P1 | ⬜ 未收录 |
| 2025 | [GeminiFS: A Companion File System for GPUs](https://www.usenix.org/conference/fast25/presentation/qiu) | 厦门大学等 | FAST | GPU 直访存储的文件抽象 | P2 | ⬜ 未收录 |
| 2025 | [Managing Scalable Direct Storage Accesses for GPUs with GoFS](https://doi.org/10.1145/3731569.3764857) | UIUC | SOSP | 与 GeminiFS 成对阅读 | P2 | ⬜ 未收录 |
| 2026 | [Fast Cloud Storage for AI Jobs via Grouped I/O API with Transparent Read/Write Optimizations（AITURBO）](https://www.usenix.org/conference/fast26/presentation/hao) | 上交 / 华为云 | FAST | 借加速器间网络满足 AI 作业带宽，分组 I/O API 自动生成读写计划 | P0 | ⬜ 未收录 |
| 2026 | [SOLO: Making Single-Local-Replica Storage Practical for Geo-Distributed Recommendation Model Training](https://sigops.org/s/conferences/atc/2026/accepted.html) | 中科大 / 字节跳动 | ATC | 跨地域训练的单本地副本存储 | P1 | ⬜ 未收录 |
| 2026 | [CacheFS: Peer-to-Peer Cooperative Caching for LLM Weight Distribution at Cloud Scale](https://sigops.org/s/conferences/atc/2026/accepted.html) | 浙江大学 / 阿里巴巴 | ATC | 大模型权重分发的 P2P 缓存文件系统 | P1 | ⬜ 未收录 |
| 2026 | [Preparation Meets Opportunity: Enhancing Data Preprocessing for ML Training With Seneca](https://www.usenix.org/conference/fast26/presentation/desai) | Syracuse 等 | FAST | 并发训练的缓存划分与采样，SHADE 的后续方向 | P2 | ⬜ 未收录 |
| 2026 | [Checkmate: Zero Performance Overhead Model Checkpointing via Network Gradient Replication](https://www.usenix.org/conference/nsdi26/presentation/bhardwaj) | — | NSDI | 网络复制梯度的 checkpoint | P2 | ⬜ 未收录 |
| 2026 | [Sharing a Fabric with Collective Communication: Two Storage Penalties in DL Training（Nimbus）](topics/hpc-ai-storage.md#45-nimbus) | 南洋理工大学 / LLNL | [PDSW](https://sc26.supercomputing.org/proceedings/workshops/workshop_pages/ws_pdsw101.html) | 区分共享网络上的数据加载长尾与集合通信阻塞 | P1 | 📝 简述 |
| 2026 | [3FS: A High-Bandwidth Distributed File System for AI Infrastructure](3fs-fast2027/deep-read.md) | DeepSeek-AI | [FAST 2027](https://www.usenix.org/conference/fast27/presentation/zhou)（已录用，2026-12 公开） | 按块切换副本与纠删码，区分普通文件与可重算 KV Cache 的恢复策略 | — | ✅ 全套 |

相关：[FalconFS](falconfs-nsdi2026/deep-read.md)（S05，深度学习流水线元数据）、[CacheSack](cachesack-atc2022/deep-read.md)（S06）、[CacheLib](https://www.usenix.org/conference/osdi20/presentation/berg)（S06）、[3FS 调研](../project/3fs/README.md)

### 六、可靠性

#### S12 可靠性、故障实证与测试验证

| 年份 | 论文 | 机构 | 会议 | 一句话 | 优先级 | 状态 |
|:--:|------|------|------|------|:--:|:--:|
| 2005 | [IRON File Systems](https://doi.org/10.1145/1095810.1095830) | — | SOSP | 部分磁盘故障下的文件系统行为 | P2 | ⬜ 未收录 |
| 2007 | [Failure Trends in a Large Disk Drive Population](https://www.usenix.org/legacy/event/fast07/tech/pinheiro.html) | Google | FAST | 首个十万级磁盘故障实证 | P2 | 📌 列名 |
| 2007 | [Disk Failures in the Real World](https://www.usenix.org/legacy/event/fast07/tech/schroeder.html) | CMU | FAST | 磁盘年化故障率远高于厂商 MTTF | P2 | 📌 列名 |
| 2007 | [A Five-Year Study of File-System Metadata](https://www.usenix.org/conference/fast-07/five-year-study-file-system-metadata) | — | FAST | 文件大小、目录等分布的基础数据 | P1 | ⬜ 未收录 |
| 2008 | [An Analysis of Data Corruption in the Storage Stack](https://www.usenix.org/legacy/event/fast08/tech/bairavasundaram.html) | Wisconsin / NetApp | FAST | 静默数据损坏的规模与分布 | P2 | 📌 列名 |
| 2008 | [Measurement and Analysis of Large-Scale Network File System Workloads](https://www.usenix.org/conference/2008-usenix-annual-technical-conference/measurement-and-analysis-large-scale-network-file) | — | ATC | 网络文件系统负载刻画 | P1 | ⬜ 未收录 |
| 2008 | [Measurement and Analysis of TCP Throughput Collapse in Cluster-based Storage Systems](https://www.usenix.org/legacy/event/fast08/tech/phanishayee.html) | CMU 等 | FAST | incast 问题；3FS 防拥塞的背景 | P2 | ⬜ 未收录 |
| 2008 | [Are Disks the Dominant Contributor for Storage Failures?](https://www.usenix.org/legacy/event/fast08/tech/jiang.html) | — | FAST | 存储子系统故障归因 | P2 | ⬜ 未收录 |
| 2010 | ★ [Availability in Globally Distributed Storage Systems](https://www.usenix.org/conference/osdi10/availability-globally-distributed-storage-systems) | Google | OSDI | GFS 集群上的可用性实证，与 GFS 合读 | P1 | 📌 列名 |
| 2013 | [The Tail at Scale](https://doi.org/10.1145/2408776.2408794) | Google | CACM | 尾延迟来源与对冲请求 | P2 | 📌 列名 |
| 2013 | [HARDFS: Hardening HDFS with Selective and Lightweight Versioning](https://www.usenix.org/conference/fast13/technical-sessions/presentation/do) | — | FAST | HDFS 加固 | P2 | ⬜ 未收录 |
| 2014 | [What Bugs Live in the Cloud?](https://doi.org/10.1145/2670979.2670986) | Chicago 等 | SoCC | 云系统缺陷研究 | P2 | 📌 列名 |
| 2014 | [All File Systems Are Not Created Equal](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/pillai) | 威斯康星大学 | OSDI | 应用级 crash consistency 的奠基工作（ALICE） | P1 | ⬜ 未收录 |
| 2014 | [Simple Testing Can Prevent Most Critical Failures](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan) | — | OSDI | 分布式系统生产故障分析，含 HDFS | P2 | ⬜ 未收录 |
| 2015 | [A Large-Scale Study of Flash Memory Failures in the Field](https://doi.org/10.1145/2745844.2745848) | CMU / Facebook | SIGMETRICS | SSD 现场故障实证 | P2 | 📌 列名 |
| 2016 | [Flash Reliability in Production](https://www.usenix.org/conference/fast16/technical-sessions/presentation/schroeder) | Toronto / Google | FAST | Google 数据中心 SSD 六年可靠性数据 | P2 | 📌 列名 |
| 2016 | [Correlated Crash Vulnerabilities](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/alagappan) | 威斯康星大学 | OSDI | 相关崩溃下的分布式存储漏洞 | P2 | ⬜ 未收录 |
| 2016 | [Uncovering Bugs in Distributed Storage Systems during Testing (Not in Production!)](https://www.usenix.org/conference/fast16/technical-sessions/presentation/deligiannis) | Microsoft 等 | FAST | 分布式存储系统化测试 | P2 | ⬜ 未收录 |
| 2017 | ★ [Redundancy Does Not Imply Fault Tolerance](https://www.usenix.org/conference/fast17/technical-sessions/presentation/ganesan) | Wisconsin | FAST | 单点损坏击穿冗余 | P1 | 📌 列名 |
| 2017 | [Gray Failure](https://doi.org/10.1145/3102980.3103005) | Microsoft Research | HotOS | 灰色故障概念的提出 | P2 | 📌 列名 |
| 2018 | ★ [Fail-Slow at Scale](https://www.usenix.org/conference/fast18/presentation/gunawi) | Chicago 等 | FAST | 慢故障比宕机更常见也更难处理；Perseus 的前提 | P1 | 📌 列名 |
| 2018 | [An Analysis of Network-Partitioning Failures in Cloud Systems](https://www.usenix.org/conference/osdi18/presentation/alquraan) | 滑铁卢大学 | OSDI | 网络分区故障实证，含存储系统 | P1 | ⬜ 未收录 |
| 2018 | [Finding Crash-Consistency Bugs with Bounded Black-Box Crash Testing（CrashMonkey / ACE）](https://www.usenix.org/conference/osdi18/presentation/mohan) | UT Austin 等 | OSDI | 后续并行文件系统 crash 测试的方法来源 | P1 | ⬜ 未收录 |
| 2019 | [IASO: A Fail-Slow Detection and Mitigation Framework for Distributed Storage Services](https://www.usenix.org/conference/atc19/presentation/panda) | — | ATC | Fail-Slow at Scale 与 Perseus 之间的一环 | P1 | ⬜ 未收录 |
| 2019 | [Lessons and Actions: What We Learned from 10K SSD-Related Storage System Failures](https://www.usenix.org/conference/atc19/presentation/xu) | — | ATC | SSD 相关存储系统故障研究 | P1 | ⬜ 未收录 |
| 2019 | [Dayu: Fast and Low-interference Data Recovery in Very-large Storage Systems](https://www.usenix.org/conference/atc19/presentation/wang-zhufan) | — | ATC | 大规模恢复调度 | P1 | ⬜ 未收录 |
| 2020 | [Understanding and Finding Crash-Consistency Bugs in Parallel File Systems](topics/client-and-general-techniques.md) | Texas A&M | HotStorage | 并行文件系统的 crash consistency 缺陷 | P2 | 📝 简述 |
| 2020 | [Storage Systems are Distributed Systems (So Verify Them That Way!)](https://www.usenix.org/conference/osdi20/presentation/hance) | CMU / ETH / Microsoft Research 等 | OSDI | 存储系统的验证方法论 | P2 | ⬜ 未收录 |
| 2021 | ★ [Using Lightweight Formal Methods to Validate a Key-Value Storage Node in Amazon S3（ShardStore）](essential-papers-2000-2026.md#1-核心必读-25-篇) | AWS | SOSP | 生产存储系统引入轻量形式化验证的范例 | P1 | 📌 列名 |
| 2021 | [Pinpointing Crash-Consistency Bugs in the HPC I/O Stack: A Cross-Layer Approach（ParaCrash）](https://doi.org/10.1145/3458817.3476144) | UIUC | SC | 从并行文件系统到 I/O 库的跨层 crash 测试 | P1 | ⬜ 未收录 |
| 2021 | [Failure Recovery and Logging of High-Performance Parallel File Systems](topics/client-and-general-techniques.md) | — | ACM TOS | 并行文件系统故障恢复与日志机制（见第 9 节出处修正） | P2 | 📝 简述 |
| 2022 | [NVMe SSD Failures in the Field: the Fail-Stop and the Fail-Slow](https://www.usenix.org/conference/atc22/presentation/lu) | 上交 / 阿里巴巴等 | ATC | 百万级 NVMe SSD 现场故障，Perseus 的前置 | P1 | ⬜ 未收录 |
| 2023 | [Perseus: A Fail-Slow Detection Framework for Cloud Storage Systems](topics/client-and-general-techniques.md) | Alibaba / 中科大 | FAST | 生产环境慢故障检测框架 | P1 | 📝 简述 |
| 2023 | [FaultyRank: A Graph-based Parallel File System Checker](https://doi.org/10.1109/ipdps54959.2023.00029) | UNC Charlotte / 爱荷华州立 | IPDPS | 图方法判定 fsck 中哪份元数据可信 | P1 | ⬜ 未收录 |
| 2024 | [Metis: File System Model Checking via Versatile Input and State Exploration](topics/client-and-general-techniques.md) | Stony Brook 等 | FAST | 文件系统模型检查 | P2 | 📝 简述 |
| 2024 | [Monarch: A Fuzzing Framework for Distributed File Systems](https://www.usenix.org/conference/atc24/presentation/lyu) | EPFL / 滑铁卢大学等 | ATC | 面向 DFS 的模糊测试框架 | P0 | ⬜ 未收录 |
| 2025 | [Themis: Finding Imbalance Failures in Distributed File Systems via a Load Variance Model](https://doi.org/10.1145/3689031.3696082) | 清华 / 哈工大 | EuroSys | DFS 负载均衡缺陷的系统化测试 | P0 | ⬜ 未收录 |
| 2025 | [Be Aware of Metadata Corruption in Parallel File System: It can be Silent and Catastrophic](https://doi.org/10.1109/ipdps64566.2025.00063) | UNC Charlotte / 爱荷华州立等 | IPDPS | Lustre 等 PFS 的元数据损坏影响 | P1 | ⬜ 未收录 |
| 2025 | [Understanding and Detecting Fail-Slow Hardware Failure Bugs in Cloud Systems](https://www.usenix.org/conference/atc25/presentation/dong) | 华中科大 / Purdue 等 | ATC | 慢故障触发的软件缺陷研究 | P2 | ⬜ 未收录 |
| 2026 | [Validating a Production Cloud Object Store with Lightweight Formal Methods](https://doi.org/10.1145/3830418.3843899) | AWS 等 | SOSP | ShardStore 之后 AWS 的又一篇；Crossref 题名为 "…a High-Performance Cloud Object Store…"，以正式版为准 | P1 | ⬜ 未收录 |
| 2026 | [UpFuzz: Detecting Data Format Incompatibility Bugs during Distributed Storage System Upgrade](https://www.usenix.org/conference/nsdi26/presentation/han) | Purdue 等 | NSDI | 升级时数据格式不兼容；升级测试方向目前空白 | P1 | ⬜ 未收录 |
| 2026 | [Advancing Data Integrity in Linux](https://www.usenix.org/conference/fast26/presentation/gupta) | Samsung 等 | FAST | Linux 端到端数据保护 | P2 | ⬜ 未收录 |

相关：[Protocol-Aware Recovery](https://www.usenix.org/conference/fast18/presentation/alagappan)（S08）、[EBS Glory](ebs-fast2024/deep-read.md)（S03，爆炸半径与故障域）

建议成组阅读：Monarch + Themis + UpFuzz（DFS 测试）。

## 7. 阅读建议

1. **入门**：先按[核心必读 25 篇](essential-papers-2000-2026.md#1-核心必读-25-篇)建立整体框架，再按关注点进入第 6 节的系列。
2. **设计元数据服务 / namespace**：先读[元数据扩展性](topics/metadata-scalability.md)全篇，再按 S05 的精读顺序读 InfiniFS → CFS → SingularFS → Mantle → FalconFS → MesaFS / SwitchFS，并对照 [Tectonic](tectonic-fast2021/deep-read.md) 的取舍。
3. **设计数据路径 / 存储节点**：读 S03 的盘古、Fisc、EBS，[新硬件](topics/new-hardware.md)的 RDMA / 用户态栈部分，以及 S09 的纠删码。
4. **面向 AI 训练负载选型 / 优化**：读 S11，先读 [Tectonic-Shift](tectonic-shift-atc2023/deep-read.md)、[3FS 系统论文](3fs-fast2027/deep-read.md)，再看[HPC 与 AI 训练存储](topics/hpc-ai-storage.md)的负载特征综述与 [FalconFS](falconfs-nsdi2026/deep-read.md)。
5. **设计客户端（FUSE vs SDK）**：读 S06 与[客户端与通用技术](topics/client-and-general-techniques.md)第 1–2 章，对照 Fisc 的轻量客户端路线。
6. **评估可靠性工程**：读 S12 与[客户端与通用技术](topics/client-and-general-techniques.md)第 4 章（Perseus、故障注入研究、Metis）。
7. **结合具体系统**：用[重要论文清单第 11 节](essential-papers-2000-2026.md#11-与本仓库的对应关系)的对照表跳到本仓库对应的系统调研。

## 8. 总体观察

2020 年之后的分布式文件系统研究呈现几条清晰主线：

1. **元数据服务成为主战场**。FAST / SOSP / EuroSys 上 DFS 论文的多数创新集中在 namespace 分区、路径解析与 rename 原子性上；共识是"目录树语义与元数据索引解耦"（InfiniFS、HMFS、FalconFS、Mantle 均属此路线的不同切法）。
2. **工业界论文从"容量导向"转向"性能与成本导向"**。盘古的演进论文直接以 100 Gbps+ 网络与 SSD 为前提重写数据路径；Fisc 把客户端做薄并卸载到 DPU。
3. **AI 训练负载重塑设计目标**。2023 年后新系统（3FS、FalconFS、Tectonic-Shift）普遍以"海量小文件随机读 + 大文件 checkpoint 写 + 读多写少"为第一负载假设，快速故障恢复与吞吐密度优先于 POSIX 完备性。
4. **Optane 停产使 PM 路线转向**。Assise / Octopus+ / SingularFS 的 PM 假设需重新评估，社区转向 CXL（Famfs）与 NVMe 用户态栈（DAOS 演进、3FS）。
5. **FUSE 不再被默认接受**。XFUSE / RFUSE / io_uring 改造内核通道，Fisc / DPFS 干脆绕开，自研 SDK + 薄客户端成为生产系统主流。

各文档内的具体数字、链接与"待确认"标注以各文档正文为准。

## 9. 待修正与检索范围

### 9.1 现有文档中需要顺手修正的地方

本次核对时发现，尚未改动原文：

1. Physalia、ShardStore、FoundationDB、CoorDL 四篇在清单中，但主题文档没有小节（第 6 节标为 📌）。
2. [metadata-scalability.md](topics/metadata-scalability.md) 第 3 节：Fletch 现为 IEEE ToN 2026，SwitchDelta 现为 ICDE 2026，"待确认"可以去掉。
3. "Failure Recovery and Logging of High-Performance Parallel File Systems"标为 TOS 2021，Crossref 登记为 TOS 18(2)，2022 年（在线 2022-04）；机构可补爱荷华州立大学等。
4. 清单第 11 节对应表写 BeeGFS"无同行评审论文"，建议改为"无官方系统论文"，并加上 CLUSTER 2022 的实证研究。

### 9.2 检索范围与遗漏风险

| 来源 | 覆盖 | 方式 |
|------|------|------|
| FAST 2020–2026 | 完整 | USENIX 官网 program 逐条看题目 |
| OSDI 2020–2026、ATC 2020–2025、NSDI 2020–2026 | 题目全量抓取 | 按关键词过滤后看题目 |
| SOSP 2025、SOSP 2026、ATC 2026 | 录用列表 | 按关键词过滤后看题目 |
| EuroSys、SoCC、SC、ASPLOS、ICPP、HPDC、HotStorage、SYSTOR、TOS、TPDS、IPDPS、CLUSTER、VLDB、SIGMOD、SOSP 2021–2024（均指 2020 年后） | **不完整** | Crossref 关键词检索，受返回条数限制，必有遗漏 |
| [SC26](https://sc26.supercomputing.org/proceedings/papers/index.html)、[PDSW 2026](https://sc26.supercomputing.org/proceedings/workshops/workshop_sessions.html) | 题名筛选 | 对照会议归档摘要，区分主会和研讨会 |
| [SoCC 2026](https://acmsocc.org/2026/socc26-program-papers.html)、[Middleware 2026](https://middleware-conf.github.io/2026/program/full-program/)、[ICPADS 2026](https://www.cloud-conf.net/icpads2026/program.html) | 部分 | 检索存储、文件系统、复制等相关议程，SoCC 本轮未新增 |
| arXiv 2026-11 至 2026-12-19 | 部分 | 按 storage、file system、erasure 等关键词检索 cs.DC、cs.OS 等分类，已有会议版本的按同一篇计 |
| MSST 2020 年后 | 未覆盖 | 待检索 |
| FAST 2003–2019、OSDI 2004–2018、ATC / USENIX 2003–2019、NSDI 2004–2019 | 大部分 | USENIX 官网 program，按关键词过滤后看题目；2012 年前为旧版页面，FAST 2012 与 ATC 2010、FAST 2009–2010、OSDI 2008、NSDI 2009–2010、USENIX 2003 / 2008–2009 解析不完整 |
| SOSP、EuroSys、SC、MSST、SoCC、SIGMOD、VLDB、PDSW、CLUSTER、TOS、ASPLOS 2000–2019 | **不完整** | Crossref 关键词检索，按引用数看前列 |
| 清单 2000–2019 条目 | 完整 | 全部列入第 6 节 |

收录时剔除了纯单机文件系统、KV 存储、向量检索、移动端存储、LLM KV cache 等方向，少数与客户端或数据路径直接相关的除外。本次补充中，3FS 的 KV Cache 直接使用分布式存储的 chunk 接口，相关内容随系统论文收录。

[FAST 2027 日程](https://www.usenix.org/conference/fast27/technical-sessions)已公布。3FS 有作者公开全文，已按 2026 年公开版收录。待会议论文集发布后核对终稿，并复查 MossFS、BLAST、ByteTier、Norns、Kratos 等条目。后续继续补查 EuroSys、SoCC、SC 历年议程及 NSDI 2027。
