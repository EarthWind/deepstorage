# 待补充论文清单（filesystem）

> 整理日期：2026-12-01
>
> 用途：维护 `filesystem/papers/` **尚未收录**或**收录但未精读**的论文。补完一篇就更新状态，收录后的正式索引仍以 [essential-papers-2000-2026.md](essential-papers-2000-2026.md) 和 [README.md](README.md) 为准。
>
> 现状：待补 **162 篇**（P0 14、P1 69、P2 79，其中 4 篇已有一行提及）；另有已收录但缺精读 **100 篇**（第 4 节：含 GFS 在内的 2000–2019 经典 72 篇，2020 年后 28 篇）。

## 1. 使用说明

- 优先级：**P0** 直接影响本仓库系统调研或主线断点，优先补；**P1** 有明确对照价值；**P2** 相邻方向，按需补。
- 状态：`☐` 未收录　`◐` 总清单或主题文档中已有条目、提及或简述　`☑` 已完成精读。
- “—”表示本次没有核实作者机构，补充时再填。
- 定位一句话依据论文标题与摘要写成，**没有读全文**，P2 中不少只看了题目；2000–2019 部分（3.8 与 4.1）凭题目和既有了解撰写；ATC 2026 五篇只看到录用列表里的题目和作者，没有摘要，定位尤其需要复核。

## 2. 优先补充（P0）

### 2.1 经典：GFS 及之后（2003–2019，已在总清单、缺精读）

按年份排列，即建议阅读顺序。

| # | 论文 | 会议 | 脉络 | 为什么先做 |
|---|------|------|------|------------|
| 1 | [The Google File System](https://doi.org/10.1145/945445.945450) | SOSP 2003 | GFS、HDFS 与 Colossus 一线 | 整条路线的起点：单 master、大块、租约与记录追加；精读时对照 HDFS、Colossus、Tectonic |
| 2 | [Dynamic Metadata Management for Petabyte-scale File Systems](https://doi.org/10.1109/SC.2004.22) | SC 2004 | Ceph 一线 | 动态子树分区，读 Lunule 的前提 |
| 3 | [Ceph: A Scalable, High-Performance Distributed File System](https://www.usenix.org/conference/osdi-06/ceph-scalable-high-performance-distributed-file-system) | OSDI 2006 | Ceph 一线 | CephFS 调研的原始论文 |
| 4 | [CRUSH](https://doi.org/10.1109/sc.2006.19) | SC 2006 | Ceph 一线 | 放置算法，MAPX 的基础 |
| 5 | [RADOS](https://doi.org/10.1145/1374596.1374606) | PDSW 2007 | Ceph 一线 | 对象层复制、故障检测与恢复 |
| 6 | [Object Storage on CRAQ](https://www.usenix.org/conference/usenix-09/object-storage-craq-high-throughput-chain-replication-read-mostly-workloads) | ATC 2009 | 复制、共识与基础组件 | 3FS 数据复制协议的来源 |
| 7 | [The Hadoop Distributed File System](https://doi.org/10.1109/msst.2010.5496972) | MSST 2010 | GFS、HDFS 与 Colossus 一线 | HopsFS、FileScale 的改造起点，多篇元数据论文的对照 |
| 8 | [Finding a Needle in Haystack](https://www.usenix.org/conference/osdi10/finding-needle-haystack-facebooks-photo-storage) | OSDI 2010 | 对象、小文件与云存储 | SeaweedFS、FastDFS trunk 的机制来源 |
| 9 | [Windows Azure Storage](https://doi.org/10.1145/2043556.2043571) | SOSP 2011 | 对象、小文件与云存储 | 流层 / 分区层分离，盘古、EBS 的对照 |
| 10 | [IndexFS](https://doi.org/10.1109/sc.2014.25) | SC 2014 | 元数据服务 | CMU 元数据路线的核心一篇 |
| 11 | [HopsFS](https://www.usenix.org/conference/fast17/technical-sessions/presentation/niazi) | FAST 2017 | 元数据服务 | λFS 的改造对象与基线 |
| 12 | [File Systems Unfit as Distributed Storage Backends（BlueStore）](https://doi.org/10.1145/3341301.3359656) | SOSP 2019 | Ceph 一线 | SeaStore 的前作 |
| 13 | [CFS: A Distributed File System for Large Scale Container Platforms（ChubaoFS / CubeFS）](https://doi.org/10.1145/3299869.3314046) | SIGMOD 2019 | 对象、小文件与云存储 | CubeFS 调研的原始论文 |

### 2.2 2020 年以后（未收录）

| # | 论文 | 会议 | 归入主题 |
|---|------|------|----------|
| 1 | [ACOS: Apple’s Geo-Distributed Object Store at Exabyte Scale](https://www.usenix.org/conference/fast26/presentation/baron) | FAST 2026 | 工业界生产系统 |
| 2 | [Fast Cloud Storage for AI Jobs via Grouped I/O API with Transparent Read/Write Optimizations（AITURBO）](https://www.usenix.org/conference/fast26/presentation/hao) | FAST 2026 | 工业界生产系统 |
| 3 | [When Cloud Storage Meets RDMA](https://www.usenix.org/conference/nsdi21/presentation/gao) | NSDI 2021 | 工业界生产系统 |
| 4 | [Lunule: An Agile and Judicious Metadata Load Balancer for CephFS](https://doi.org/10.1145/3458817.3476196) | SC 2021 | 元数据与命名空间 |
| 5 | [MetaWBC: POSIX-Compliant Metadata Write-Back Caching for Distributed File Systems](https://doi.org/10.1109/sc41404.2022.00061) | SC 2022 | 元数据与命名空间 |
| 6 | [Combining Buffered I/O and Direct I/O in Distributed File Systems](https://www.usenix.org/conference/fast24/presentation/qian) | FAST 2024 | 数据路径、客户端与缓存 |
| 7 | [SeaStore: Redesigning Ceph’s Storage Backend for CPU-Efficient NVMe Performance](https://sigops.org/s/conferences/atc/2026/accepted.html) | ATC 2026 | 数据路径、客户端与缓存 |
| 8 | [Umap: Revisiting Memory-Mapped I/O on Distributed File Systems for Efficient Matrix Access](https://www.usenix.org/conference/osdi26/presentation/he-yongchao) | OSDI 2026（Operational Systems） | 数据路径、客户端与缓存 |
| 9 | [Understanding Data Storage and Ingestion for Large-Scale Deep Recommendation Model Training](https://doi.org/10.1145/3470496.3533044) | ISCA 2022 | HPC 与 AI 训练存储 |
| 10 | [Storage Evolution for Exascale Supercomputers: Lessons from Sunway TaihuLight to OceanLight](https://sigops.org/s/conferences/atc/2026/accepted.html) | ATC 2026 | HPC 与 AI 训练存储 |
| 11 | [Morph: Efficient File-Lifetime Redundancy Management for Cluster File Systems](https://doi.org/10.1145/3694715.3695981) | SOSP 2024 | 冗余与纠删码 |
| 12 | [Okapi: Decoupling Data Striping and Redundancy Grouping in Cluster File Systems](https://www.usenix.org/conference/osdi25/presentation/athlur) | OSDI 2025 | 冗余与纠删码 |
| 13 | [Monarch: A Fuzzing Framework for Distributed File Systems](https://www.usenix.org/conference/atc24/presentation/lyu) | ATC 2024 | 可靠性、测试与验证 |
| 14 | [Themis: Finding Imbalance Failures in Distributed File Systems via a Load Variance Model](https://doi.org/10.1145/3689031.3696082) | EuroSys 2025 | 可靠性、测试与验证 |

建议成组阅读：GFS + GFS Evolution + Availability in GDSS（再接已有的 Colossus 精读）；Dynamic Metadata + Ceph + CRUSH + RADOS + BlueStore；GIGA+ + TABLEFS + IndexFS + ShardFS（再接 LocoFS、InfiniFS）；HDFS + HopsFS（再接 λFS、FileScale）；Chain Replication + CRAQ（再接 3FS）；Morph + Okapi + PACEMAKER（冗余管理演进）；Fletch + SwitchDelta + Switch-Assisted（对照 SwitchFS）；Lunule + SeaStore + MAPX（补 CephFS）；MetaWBC + SeqDLM + Lockify + Combining Buffered/Direct I/O（补 Lustre 与客户端缓存、锁）；Monarch + Themis + UpFuzz（DFS 测试）。

## 3. 未收录论文

### 3.1 工业界生产系统（16 篇）

| 状态 | 优先级 | 论文 | 机构 | 会议 / 年份 | 为什么补 |
|:--:|:--:|------|------|------|------|
| ☐ | P0 | [ACOS: Apple’s Geo-Distributed Object Store at Exabyte Scale](https://www.usenix.org/conference/fast26/presentation/baron) | Apple | FAST 2026 | 生产十年以上、数 EB 对象的跨地域对象存储；补上仓库里没有的 Apple 一侧，并补 geo 复制主题 |
| ☐ | P0 | [Fast Cloud Storage for AI Jobs via Grouped I/O API with Transparent Read/Write Optimizations（AITURBO）](https://www.usenix.org/conference/fast26/presentation/hao) | 上交 / 华为云 | FAST 2026 | 借加速器间的计算网络满足 AI 作业带宽，用分组 I/O API 让存储层自动生成读写计划；与 3FS、FalconFS 对照 |
| ☐ | P0 | [When Cloud Storage Meets RDMA](https://www.usenix.org/conference/nsdi21/presentation/gao) | 南京大学 / 阿里巴巴 | NSDI 2021 | 盘古存储网络引入 RDMA 的工程经验；盘古、Fisc 两篇精读都引用，但未收录 |
| ☐ | P1 | [Empowering Azure Storage with RDMA](https://www.usenix.org/conference/nsdi23/presentation/bai) | Microsoft | NSDI 2023 | Azure 区域级（跨数据中心）RDMA 部署，与上一条成对阅读 |
| ☐ | P1 | [SMRSTORE: A Storage Engine for Cloud Object Storage on HM-SMR Drives](https://www.usenix.org/conference/fast23/presentation/zhou) | 阿里巴巴 | FAST 2023 | 直接在 HM-SMR 盘上实现 chunk store 接口的日志结构引擎；盘古精读已引用 |
| ☐ | P1 | [Cost-efficient Archive Cloud Storage with Tape: Design and Deployment（TapeOBS）](https://www.usenix.org/conference/fast26/presentation/wang) | 清华 / 华为云 | FAST 2026 | 磁带归档云存储的设计与部署，仓库目前没有归档层的近年论文（只有 Pelican 2014） |
| ☐ | P1 | [Workload Analysis of a Production BigData-Storage Cluster for ML and Data Analytics](https://sigops.org/s/conferences/atc/2026/accepted.html) | 清华 / 字节跳动 | ATC 2026 | 字节大数据存储集群的负载刻画，与 DisCoGC 同一作者群 |
| ☐ | P1 | [Fine-Grained Replicated State Machines for a Cluster Storage System](https://www.usenix.org/conference/nsdi20/presentation/liu-ming) | 华盛顿大学 / 密歇根大学 / Nutanix | NSDI 2020 | 把每个 KV 对当作独立复制状态机的块存储元数据索引 |
| ☐ | P1 | [The CacheLib Caching Engine: Design and Experiences at Scale](https://www.usenix.org/conference/osdi20/presentation/berg) | Meta 等 | OSDI 2020 | Tectonic-Shift 的底层缓存引擎，CacheSack 精读的对照对象 |
| ☐ | P2 | [Baleen: ML Admission & Prefetching for Flash Caches](https://www.usenix.org/conference/fast24/presentation/wong) | CMU / Meta 等 | FAST 2024 | 面向大容量存储系统的 flash 缓存准入与预取，与 CacheSack 对照 |
| ☐ | P2 | [TCO-driven Storage Provisioning for Exascale Data Centers](https://doi.org/10.1145/3767295.3803599) | CMU / Google / Microsoft | EuroSys 2026 | EB 级下 HDD/SSD 配比的 TCO 分析 |
| ☐ | P2 | [Burstable Cloud Block Storage with Data Processing Units](https://www.usenix.org/conference/osdi24/presentation/shu) | 北京大学 / 阿里云 | OSDI 2024 | 块存储 DPU 存储代理的突发能力，EBS Glory 的后续 |
| ☐ | P2 | ["Range as a Key" is the Key! Fast and Compact Cloud Block Store Index with RASK](https://www.usenix.org/conference/fast26/presentation/zhao) | 上交 / 阿里巴巴 | FAST 2026 | 块存储索引按范围而非按块组织以节省内存 |
| ☐ | P2 | [I/O in a Flash: Evolution of ONTAP to Low-Latency SSDs](https://www.usenix.org/conference/fast24/presentation/curtis-maury) | NetApp | FAST 2024 | 为 HDD 设计的企业存储系统改造读路径的经验 |
| ☐ | P2 | [Insights Gained from Delivering Two Generations of AI Supercomputers and Storage Solutions in IBM Cloud](https://www.usenix.org/conference/fast25/presentation/seelam) | IBM | FAST 2025 | 云上 AI 超算与存储方案的交付经验 |
| ☐ | P2 | [Project Silica: Towards Sustainable Cloud Archival Storage in Glass](https://doi.org/10.1145/3600006.3613208) | Microsoft | SOSP 2023 | 玻璃介质归档存储，与 TapeOBS 同属归档方向 |

### 3.2 元数据与命名空间（18 篇）

| 状态 | 优先级 | 论文 | 机构 | 会议 / 年份 | 为什么补 |
|:--:|:--:|------|------|------|------|
| ☐ | P0 | [Lunule: An Agile and Judicious Metadata Load Balancer for CephFS](https://doi.org/10.1145/3458817.3476196) | 中科大 / 内华达大学里诺分校 | SC 2021 | CephFS 动态子树分区的负载失衡问题，直接服务于本仓库 CephFS 调研（调研文档未引用） |
| ☐ | P0 | [MetaWBC: POSIX-Compliant Metadata Write-Back Caching for Distributed File Systems](https://doi.org/10.1109/sc41404.2022.00061) | 华中科大 / 之江实验室 / JGU Mainz 等 | SC 2022 | 符合 POSIX 的客户端元数据写回缓存；现有收录以服务端扩展为主，这是缺失的另一条路线 |
| ◐ | P1 | [Fletch: File-System Metadata Caching in Programmable Switches](https://doi.org/10.1109/ton.2026.3726917) | 香港中文大学 / 厦门大学 | IEEE ToN 2026 | 交换机内元数据缓存；仓库中标“待确认”，现已有正式出处 |
| ◐ | P1 | [SwitchDelta（SwitchΔ）: Asynchronous Metadata Updating for Distributed Storage with In-Network Data Visibility](https://doi.org/10.1109/icde65706.2026.00031) | 清华 / 南京大学 / 华为 | ICDE 2026 | 元数据更新移出关键路径、由交换机提供数据可见性；仓库中标“待确认 venue” |
| ☐ | P1 | [Switch-Assisted Hybrid Metadata Service for Large-Scale Distributed File Systems](https://doi.org/10.1109/tpds.2026.3758243) | 天津大学 / 港科大 / 南京大学 | TPDS 2026 | 层级与扁平命名空间的混合方案，网内方向第三篇，适合与上两条及 SwitchFS 合读 |
| ☐ | P1 | [Cheetah: Metadata Aggregation for Fast Object Storage without Distributed Ordering](https://doi.org/10.1145/3689031.3696080) | 厦门大学 / 上交 / 清华等 | EuroSys 2025 | 聚合卷元数据与偏移元数据，去掉对象 put 的分布式排序开销 |
| ☐ | P1 | [Pacon: Improving Scalability and Efficiency of Metadata Service through Partial Consistency](https://doi.org/10.1109/ipdps47924.2020.00105) | 中山大学 / 亚利桑那州立大学 | IPDPS 2020 | 按应用放松一致性的 HPC 元数据，与 DeltaFS、GekkoFS 同类 |
| ◐ | P1 | [Xfast: Extreme File Attribute Stat Acceleration for Lustre](https://doi.org/10.1145/3581784.3607080) | 之江实验室 / JGU Mainz / Intel | SC 2023 | Lustre 目录遍历 stat 加速；仓库只有一行提及 |
| ☐ | P1 | [HopsFS-S3: Extending Object Stores with POSIX-like Semantics and more](https://doi.org/10.1145/3429357.3430521) | KTH | Middleware 2020（industry track） | 对象存储 + 外置元数据的强语义文件系统，JuiceFS 路线的学术对照 |
| ☐ | P1 | [ArkFS: A Distributed File System on Object Storage for Archiving Data in HPC Environment](https://doi.org/10.1109/ipdps54959.2023.00038) | 首尔大学 | IPDPS 2023 | 对象存储之上、去中心化元数据的文件系统，与 JuiceFS 对照 |
| ☐ | P1 | [GUFI: Fast, Secure File System Metadata Search for Both Privileged and Unprivileged Users](https://doi.org/10.1109/sc41404.2022.00062) | LANL 等 | SC 2022 | 保留权限的层级元数据索引；元数据检索方向目前空白 |
| ☐ | P1 | [The State of the Art of Metadata Managements in Large-Scale Distributed File Systems](https://doi.org/10.1109/tpds.2022.3170574) | 中科院等 | TPDS 2022 | 元数据管理综述，适合作为元数据专题入口 |
| ☐ | P2 | [Towards Agile and Judicious Metadata Load Balancing for Ceph File System via Matrix-based Modeling](https://doi.org/10.1145/3721483) | 中科大等 | ACM TOS 2025 | Lunule 的期刊后续，建议与 Lunule 合并成一篇 |
| ☐ | P2 | [Lustre Query: Periodic Offline Metadata Monitoring from MDT Backups](https://doi.org/10.1145/3806645.3816126) | — | HPDC 2026 | 从 MDT 备份离线分析 Lustre 元数据，与 GUFI 合读 |
| ☐ | P2 | [Origami: Efficient ML-Driven Metadata Load Balancing for Distributed File Systems](https://doi.org/10.1145/3754598.3754617) | 中国电信等 | ICPP 2025 | 机器学习驱动的元数据均衡 |
| ☐ | P2 | [LDPP: A Learned Directory Placement Policy in Distributed File Systems](https://doi.org/10.1145/3545008.3545057) | 华中科大 / 华为 | ICPP 2022 | 学习式目录放置 |
| ☐ | P2 | [Low-Latency and Scalable Full-path Indexing Metadata Service for Distributed File Systems](https://doi.org/10.1109/iccd58817.2023.00051) | 华中科大 | ICCD 2023 | 全路径索引路线，与 FileScale 对照 |
| ☐ | P2 | [Bridging Metadata Service and CXL: A Metadata-Grained and Directory-Aware Storage Engine for Distributed Storage Systems](https://doi.org/10.1109/cluster59342.2025.11186458) | — | CLUSTER 2025 | CXL 与元数据引擎的结合 |

### 3.3 数据路径、客户端与缓存（17 篇）

| 状态 | 优先级 | 论文 | 机构 | 会议 / 年份 | 为什么补 |
|:--:|:--:|------|------|------|------|
| ☐ | P0 | [Combining Buffered I/O and Direct I/O in Distributed File Systems](https://www.usenix.org/conference/fast24/presentation/qian) | DDN / Whamcloud / JGU Mainz / 清华等 | FAST 2024 | 在文件系统内按 I/O 大小与锁竞争等条件动态切换缓冲与直接 I/O；作者含 Lustre 核心开发者 |
| ☐ | P0 | [SeaStore: Redesigning Ceph’s Storage Backend for CPU-Efficient NVMe Performance](https://sigops.org/s/conferences/atc/2026/accepted.html) | 韩国航空大学 / DDN / IBM | ATC 2026 | BlueStore（SOSP 2019）的继任后端，与 CephFS 调研强相关 |
| ☐ | P0 | [Umap: Revisiting Memory-Mapped I/O on Distributed File Systems for Efficient Matrix Access](https://www.usenix.org/conference/osdi26/presentation/he-yongchao) | 清华 / ScitiX AI / 北京大学等 | OSDI 2026（Operational Systems） | 生产中 DFS 上 mmap 的活锁、低吞吐和内存膨胀问题 |
| ☐ | P1 | [Lockify: Understanding Linux Distributed Lock Management Overheads in Shared Storage](https://www.usenix.org/conference/fast26/presentation/park) | 成均馆大学 | FAST 2026 | 内核 DLM 低竞争时的加锁开销（GFS2 / OCFS2）；与 Lustre LDLM 对照 |
| ☐ | P1 | [SeqDLM: A Sequencer-Based Distributed Lock Manager for Efficient Shared File Access in a Parallel File System](https://doi.org/10.1109/sc41404.2022.00060) | 清华 / 阿里巴巴 / 无锡超算 | SC 2022 | 并行写下锁冲突消解的根因与排序式锁，直接对照 Lustre LDLM |
| ☐ | P1 | [Building Blocks for Network-Accelerated Distributed File Systems](https://doi.org/10.1109/sc41404.2022.00015) | ETH Zurich | SC 2022 | 复制、纠删码等 DFS 策略下沉到网卡的构件，补 LineFS 之外的卸载路线 |
| ☐ | P1 | [CETOFS: A High-Performance File System with Host-Server Collaboration for Remote Storage](https://www.usenix.org/conference/fast26/presentation/jia) | 中科院计算所 | FAST 2026 | 分离式 NVMe SSD 上主机与存储端协作的文件系统 |
| ☐ | P1 | [CacheFS: Peer-to-Peer Cooperative Caching for LLM Weight Distribution at Cloud Scale](https://sigops.org/s/conferences/atc/2026/accepted.html) | 浙江大学 / 阿里巴巴 | ATC 2026 | 大模型权重分发的 P2P 缓存文件系统 |
| ☐ | P1 | [MAPX: Controlled Data Migration in the Expansion of Decentralized Object-Based Storage Systems](https://www.usenix.org/conference/fast20/presentation/wang-li) | 滴滴 / 国防科大 / 上交 | FAST 2020 | 给 CRUSH 加时间维度以控制扩容迁移，Ceph 放置策略的直接延伸 |
| ☐ | P1 | [A Fast, Efficient, and Strongly-Consistent Object Store](https://doi.org/10.1145/3772052.3772272) | Northeastern University | SoCC 2025 | 面向小读写的 S3 兼容存储，对照 SeaweedFS |
| ☐ | P2 | [WriteGuards: Distributed Storage Support for Strongly Consistent Caches](https://www.usenix.org/conference/osdi26/presentation/mao-ziming-writeguards) | UC Berkeley / Databricks 等 | OSDI 2026 | 键范围粒度的可线性化缓存，可借鉴到客户端元数据缓存 |
| ☐ | P2 | [Cache-Centric Multi-Resource Allocation for Storage Services（HARE）](https://www.usenix.org/conference/fast26/presentation/ye) | 威斯康星大学 | FAST 2026 | 多租户多资源分配，与 Tectonic 的 TrafficGroup 对照 |
| ☐ | P2 | [NVMM-Oriented Hierarchical Persistent Client Caching for Lustre](https://doi.org/10.1145/3404190) | 华中科大 / JGU Mainz | ACM TOS 2021 | Lustre 客户端持久缓存 |
| ☐ | P2 | [A Logically Disaggregated Cache for Replicated Storage Systems](https://doi.org/10.1145/3767295.3803608) | UIUC | EuroSys 2026 | 消除副本间重复缓存 |
| ☐ | P2 | [Rearchitecting Buffered I/O in the Era of High-Bandwidth SSDs](https://www.usenix.org/conference/fast26/presentation/zhan) | 华中科大 | FAST 2026 | 缓冲写路径重构（单机），客户端页缓存可借鉴 |
| ☐ | P2 | [Oxbow: A Coordinated Architecture for Multi-Component File Systems](https://www.usenix.org/conference/osdi26/presentation/kim-jongyul) | UIUC / KAIST | OSDI 2026 | 内核、用户态与设备协同的文件系统（单机） |
| ☐ | P2 | [Cheap & Fast File-aaS for AI by Combining Scale-out Virtiofs, Block layouts and Delegations](https://doi.org/10.1145/3688351.3689167) | — | SYSTOR 2024 | virtiofs + DPU 的文件服务，DPFS 路线延续 |

### 3.4 HPC 与 AI 训练存储（20 篇）

| 状态 | 优先级 | 论文 | 机构 | 会议 / 年份 | 为什么补 |
|:--:|:--:|------|------|------|------|
| ☐ | P0 | [Understanding Data Storage and Ingestion for Large-Scale Deep Recommendation Model Training](https://doi.org/10.1145/3470496.3533044) | Meta / Stanford | ISCA 2022 | Meta 训练数据存储与摄取管线刻画，Tectonic-Shift 的负载背景 |
| ☐ | P0 | [Storage Evolution for Exascale Supercomputers: Lessons from Sunway TaihuLight to OceanLight](https://sigops.org/s/conferences/atc/2026/accepted.html) | 天津大学 / 清华 | ATC 2026 | 神威两代超算的存储演进，与 HadaFS 配套 |
| ☐ | P1 | [PeakFS: An Ultra-High Performance Parallel File System via Computing-Network-Storage Co-Optimization for HPC Applications](https://doi.org/10.1109/tpds.2024.3485754) | 华中科大等 | TPDS 2024 | 多核 + RDMA + NVMe 协同的并行文件系统 |
| ☐ | P1 | [File System Semantics Requirements of HPC Applications](https://doi.org/10.1145/3431379.3460637) | UIUC / LLNL | HPDC 2021 | HPC 应用到底需要多强的 POSIX 语义，放松一致性的实证依据 |
| ☐ | P1 | [Formal Definitions and Performance Comparison of Consistency Models for Parallel File Systems](https://doi.org/10.1109/tpds.2024.3391058) | LLNL / UIUC | TPDS 2024 | 上一条的后续：并行文件系统一致性模型的形式化 |
| ☐ | P1 | [Universal Checkpointing](https://www.usenix.org/conference/atc25/presentation/lian) | UIUC 等 | ATC 2025 | 并行度可变的 checkpoint，与 ByteCheckpoint 对照 |
| ☐ | P1 | [SOLO: Making Single-Local-Replica Storage Practical for Geo-Distributed Recommendation Model Training](https://sigops.org/s/conferences/atc/2026/accepted.html) | 中科大 / 字节跳动 | ATC 2026 | 跨地域训练的单本地副本存储 |
| ☐ | P1 | [OS2G: A High-Performance DPU Offloading Architecture for GPU-based Deep Learning with Object Storage](https://doi.org/10.1145/3676641.3716265) | 浙江大学 / 阿里巴巴 | ASPLOS 2025 | 对象存储客户端卸载到 DPU 服务训练 |
| ☐ | P1 | [Cachew: Machine Learning Input Data Processing as a Service](https://www.usenix.org/conference/atc22/presentation/graur) | ETH Zurich / Google | ATC 2022 | 输入管线的服务化与自动缓存；Tectonic-Shift 精读已引用 |
| ☐ | P1 | [DIESEL: A Dataset-Based Distributed Storage and Caching System for Large-Scale Deep Learning Training](https://doi.org/10.1145/3404397.3404472) | — | ICPP 2020 | 面向训练数据集的存储与缓存；Tectonic-Shift 精读已引用 |
| ☐ | P2 | [Preparation Meets Opportunity: Enhancing Data Preprocessing for ML Training With Seneca](https://www.usenix.org/conference/fast26/presentation/desai) | Syracuse 等 | FAST 2026 | 并发训练的缓存划分与采样，SHADE 的后续方向 |
| ☐ | P2 | [Checkmate: Zero Performance Overhead Model Checkpointing via Network Gradient Replication](https://www.usenix.org/conference/nsdi26/presentation/bhardwaj) | — | NSDI 2026 | 网络复制梯度的 checkpoint |
| ☐ | P2 | [GeminiFS: A Companion File System for GPUs](https://www.usenix.org/conference/fast25/presentation/qiu) | 厦门大学等 | FAST 2025 | GPU 直访存储的文件抽象 |
| ☐ | P2 | [Managing Scalable Direct Storage Accesses for GPUs with GoFS](https://doi.org/10.1145/3731569.3764857) | UIUC | SOSP 2025 | 与 GeminiFS 成对阅读 |
| ☐ | P2 | [FINCHFS: Design of Ad-Hoc File System for I/O Heavy HPC Workloads](https://doi.org/10.1109/cluster59578.2024.00045) | 筑波大学 | CLUSTER 2024 | CHFS 团队的后续 ad-hoc 文件系统 |
| ☐ | P2 | [GIFT: A Coupon Based Throttle-and-Reward Mechanism for Fair and Efficient I/O Bandwidth Management on Parallel Storage Systems](https://www.usenix.org/conference/fast20/presentation/patel-gift) | Northeastern / Nutanix | FAST 2020 | 并行存储带宽公平 |
| ☐ | P2 | [Uncovering Access, Reuse, and Sharing Characteristics of I/O-Intensive Files on Large-Scale Production HPC Systems](https://www.usenix.org/conference/fast20/presentation/patel-hpc-systems) | Northeastern / LBNL | FAST 2020 | 超算文件访问特征 |
| ☐ | P2 | [The Role of Storage Target Allocation in Applications’ I/O Performance with BeeGFS](https://doi.org/10.1109/cluster51413.2022.00039) | CNRS / Inria 等 | CLUSTER 2022 | 少有的 BeeGFS 专题实证；清单目前写“BeeGFS 无同行评审论文” |
| ☐ | P2 | [STELLAR: Storage Tuning Engine Leveraging LLM Autonomous Reasoning for High Performance Parallel File Systems](https://doi.org/10.1145/3712285.3759887) | 特拉华大学 / ANL | SC 2025 | 大模型自动调参并行文件系统 |
| ☐ | P2 | [CARAT: Client-Side Adaptive RPC and Cache Co-Tuning for Parallel File Systems](https://doi.org/10.1109/ipdps65963.2026.00110) | 特拉华大学 / PNNL / 爱荷华州立 | IPDPS 2026 | 客户端 RPC 与缓存联合在线调优 |

### 3.5 冗余与纠删码（10 篇）

| 状态 | 优先级 | 论文 | 机构 | 会议 / 年份 | 为什么补 |
|:--:|:--:|------|------|------|------|
| ☐ | P0 | [Morph: Efficient File-Lifetime Redundancy Management for Cluster File Systems](https://doi.org/10.1145/3694715.3695981) | CMU / Google | SOSP 2024 | 文件生命周期内的冗余转码，Tiger 一线的关键后续 |
| ☐ | P0 | [Okapi: Decoupling Data Striping and Redundancy Grouping in Cluster File Systems](https://www.usenix.org/conference/osdi25/presentation/athlur) | CMU / Google | OSDI 2025 | 条带化与冗余分组解耦，与 Morph 成对 |
| ☐ | P1 | [PACEMAKER: Avoiding HeART Attacks in Storage Clusters with Disk-Adaptive Redundancy](https://www.usenix.org/conference/osdi20/presentation/kadekodi) | CMU 等 | OSDI 2020 | Tiger 的直接前作，缺它则演进线断开 |
| ☐ | P1 | [Design Considerations and Analysis of Multi-Level Erasure Coding in Large-Scale Data Centers](https://doi.org/10.1145/3581784.3607072) | 芝加哥大学 / LANL / Seagate 等 | SC 2023 | 多级 EC 的系统性分析 |
| ☐ | P1 | [LESS is More for I/O-Efficient Repairs in Erasure-Coded Storage](https://www.usenix.org/conference/fast26/presentation/cheng) | 香港中文大学等 | FAST 2026 | 同时降低修复读量与寻道的码 |
| ☐ | P1 | [TSUE: A Two-Stage Data Update Method for an Erasure Coded Cluster File System](https://doi.org/10.1145/3731545.3731577) | 中科院计算所 / 特拉华大学 | HPDC 2025 | EC 集群文件系统的更新路径；EC 更新方向目前空白 |
| ☐ | P2 | [DRBoost: Boosting Degraded Read Performance in MSR-Coded Storage Clusters](https://www.usenix.org/conference/fast26/presentation/niu) | 清华 | FAST 2026 | MSR 降级读，ParaRC 的后续方向 |
| ☐ | P2 | [Revisiting Network Coding for Warm Blob Storage](https://www.usenix.org/conference/fast25/presentation/gan) | 华中科大等 | FAST 2025 | 非系统 MSR 码用于温数据 |
| ☐ | P2 | [CoRD: Combining Raid and Delta for Fast Partial Updates in Erasure-Coded Storage Clusters](https://doi.org/10.1109/sc41406.2024.00113) | 华中科大 / 海康威视 | SC 2024 | EC 部分更新，与 TSUE 合读 |
| ☐ | P2 | [A Survey of the Past, Present, and Future of Erasure Coding for Storage Systems](https://doi.org/10.1145/3708994) | 厦门大学 / 香港中文大学 / 华中科大 / 清华 | ACM TOS 2025 | 纠删码综述，适合作为专题入口 |

### 3.6 复制、一致性与新硬件（8 篇）

| 状态 | 优先级 | 论文 | 机构 | 会议 / 年份 | 为什么补 |
|:--:|:--:|------|------|------|------|
| ☐ | P1 | [Pegasus: Tolerating Skewed Workloads in Distributed Storage with In-Network Coherence Directories](https://www.usenix.org/conference/osdi20/presentation/li-jialin) | — | OSDI 2020 | 交换机内一致性目录，SwitchFS 精读已引用 |
| ☐ | P1 | [Exploiting Nil-Externality for Fast Replicated Storage](https://doi.org/10.1145/3477132.3483543) | VMware / 威斯康星大学 | SOSP 2021 | 利用接口语义加速复制写 |
| ☐ | P1 | [Ethane: An Asymmetric File System for Disaggregated Persistent Memory](https://www.usenix.org/conference/atc24/presentation/cai) | 南航 / 河海大学 / 南京大学 | ATC 2024 | 分离式持久内存文件系统，补 Assise / Octopus+ 之后的 PM 路线 |
| ☐ | P2 | [Strong and Efficient Consistency with Consistency-Aware Durability](https://www.usenix.org/conference/fast20/presentation/ganesan) | 威斯康星大学 | FAST 2020 | 持久化与一致性协同（ZooKeeper 改造） |
| ☐ | P2 | [Hydra: A Decentralized File System for Persistent Memory and RDMA Networks](https://doi.org/10.1109/tpds.2022.3180369) | 上交 / 清华 | TPDS 2022 | 去中心化 PM + RDMA 文件系统 |
| ☐ | P2 | [Disaggregated RAID Storage in Modern Datacenters](https://doi.org/10.1145/3582016.3582027) | 北京大学等 | ASPLOS 2023 | 远端块设备上的 RAID |
| ◐ | P2 | [DPC: A Distributed Page Cache over CXL](https://doi.org/10.48550/arxiv.2604.19494) | — | arXiv 2026（预印本） | CXL 分布式页缓存；仓库已有一行简述，待正式出处 |
| ☐ | P2 | [DAXFS: A Lock-Free Shared Filesystem for CXL Disaggregated Memory](https://arxiv.org/abs/2604.01620) | — | arXiv 2026（预印本） | CXL 共享文件系统，Famfs 的对照；待正式出处 |

### 3.7 可靠性、测试与验证（12 篇）

| 状态 | 优先级 | 论文 | 机构 | 会议 / 年份 | 为什么补 |
|:--:|:--:|------|------|------|------|
| ☐ | P0 | [Monarch: A Fuzzing Framework for Distributed File Systems](https://www.usenix.org/conference/atc24/presentation/lyu) | EPFL / 滑铁卢大学等 | ATC 2024 | 面向 DFS 的模糊测试框架；现有收录以单机文件系统测试（Metis）为主 |
| ☐ | P0 | [Themis: Finding Imbalance Failures in Distributed File Systems via a Load Variance Model](https://doi.org/10.1145/3689031.3696082) | 清华 / 哈工大 | EuroSys 2025 | DFS 负载均衡缺陷的系统化测试 |
| ☐ | P1 | [Validating a Production Cloud Object Store with Lightweight Formal Methods](https://doi.org/10.1145/3830418.3843899) | AWS 等 | SOSP 2026 | ShardStore（核心必读 #25）之后 AWS 的又一篇；Crossref 登记题名为 “…a High-Performance Cloud Object Store…”，以正式版为准 |
| ☐ | P1 | [Pinpointing Crash-Consistency Bugs in the HPC I/O Stack: A Cross-Layer Approach（ParaCrash）](https://doi.org/10.1145/3458817.3476144) | UIUC | SC 2021 | 从并行文件系统到 I/O 库的跨层 crash 测试 |
| ☐ | P1 | [Be Aware of Metadata Corruption in Parallel File System: It can be Silent and Catastrophic](https://doi.org/10.1109/ipdps64566.2025.00063) | UNC Charlotte / 爱荷华州立等 | IPDPS 2025 | Lustre 等 PFS 的元数据损坏影响 |
| ☐ | P1 | [FaultyRank: A Graph-based Parallel File System Checker](https://doi.org/10.1109/ipdps54959.2023.00029) | UNC Charlotte / 爱荷华州立 | IPDPS 2023 | 图方法判定并行文件系统 fsck 中哪份元数据可信 |
| ☐ | P1 | [NVMe SSD Failures in the Field: the Fail-Stop and the Fail-Slow](https://www.usenix.org/conference/atc22/presentation/lu) | 上交 / 阿里巴巴等 | ATC 2022 | 百万级 NVMe SSD 现场故障，Perseus 的前置工作 |
| ☐ | P1 | [UpFuzz: Detecting Data Format Incompatibility Bugs during Distributed Storage System Upgrade](https://www.usenix.org/conference/nsdi26/presentation/han) | Purdue 等 | NSDI 2026 | 升级时数据格式不兼容；升级测试方向目前空白 |
| ☐ | P2 | [Understanding and Detecting Fail-Slow Hardware Failure Bugs in Cloud Systems](https://www.usenix.org/conference/atc25/presentation/dong) | 华中科大 / Purdue 等 | ATC 2025 | 慢故障触发的软件缺陷研究 |
| ☐ | P2 | [Advancing Data Integrity in Linux](https://www.usenix.org/conference/fast26/presentation/gupta) | Samsung 等 | FAST 2026 | Linux 端到端数据保护 |
| ☐ | P2 | [Storage Systems are Distributed Systems (So Verify Them That Way!)](https://www.usenix.org/conference/osdi20/presentation/hance) | CMU / ETH / Microsoft Research 等 | OSDI 2020 | 存储系统的验证方法论 |
| ☐ | P2 | [Survey of Distributed File System Design Choices](https://doi.org/10.1145/3465405) | NetApp | ACM TOS 2022 | DFS 设计选择综述，可与各系统 analysis 文档对照 |

### 3.8 2000–2019 早期论文（总清单之外）（61 篇）

GFS、HDFS、Ceph 等本身已在总清单，见第 4 节；这里只列总清单没有的。

| 状态 | 优先级 | 论文 | 机构 | 会议 / 年份 | 为什么补 |
|:--:|:--:|------|------|------|------|
| ☐ | P1 | [Cluster Storage Systems Gotta Have HeART](https://www.usenix.org/conference/fast19/presentation/kadekodi) | CMU 等 | FAST 2019 | PACEMAKER / Tiger 的起点 |
| ☐ | P1 | [Protocol-Aware Recovery for Consensus-Based Storage](https://www.usenix.org/conference/fast18/presentation/alagappan) | 威斯康星大学 | FAST 2018 | 共识存储的局部损坏恢复，承接“Redundancy Does Not Imply Fault Tolerance” |
| ☐ | P1 | [An Analysis of Network-Partitioning Failures in Cloud Systems](https://www.usenix.org/conference/osdi18/presentation/alquraan) | 滑铁卢大学 | OSDI 2018 | 网络分区故障实证，含存储系统 |
| ☐ | P1 | [BatchFS: Scaling the File System Control Plane with Client-Funded Metadata Servers](https://doi.org/10.1109/pdsw.2014.7) | CMU 等 | PDSW 2014 | IndexFS 到 DeltaFS 之间的一环 |
| ☐ | P1 | [URSA: Hybrid Block Storage for Cloud-Scale Virtual Disks](https://doi.org/10.1145/3302424.3303967) | 阿里巴巴 / 国防科大 / 美团等 | EuroSys 2019 | EBS 精读的对照系统之一 |
| ☐ | P1 | [All File Systems Are Not Created Equal](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/pillai) | 威斯康星大学 | OSDI 2014 | 应用级 crash consistency 的奠基工作（ALICE） |
| ☐ | P1 | [Finding Crash-Consistency Bugs with Bounded Black-Box Crash Testing（CrashMonkey / ACE）](https://www.usenix.org/conference/osdi18/presentation/mohan) | UT Austin 等 | OSDI 2018 | 后续并行文件系统 crash 测试的方法来源 |
| ☐ | P1 | [Analysis of HDFS Under HBase: A Facebook Messages Case Study](https://www.usenix.org/conference/fast14/technical-sessions/presentation/harter) | — | FAST 2014 | HDFS 上层负载与多层复制写放大的实证 |
| ☐ | P1 | [A Tale of Two Erasure Codes in HDFS](https://www.usenix.org/conference/fast15/technical-sessions/presentation/xia) | — | FAST 2015 | HDFS 中按冷热切换两种码，Morph 转码方向的早期工作 |
| ☐ | P1 | [Scaling Distributed File Systems in Resource-Harvesting Datacenters](https://www.usenix.org/conference/atc17/technical-sessions/presentation/misra) | — | ATC 2017 | HDFS 联邦与扩展 |
| ☐ | P1 | [TidyFS: A Simple and Small Distributed File System](https://www.usenix.org/conference/usenixatc11/tidyfs-simple-and-small-distributed-file-system) | — | ATC 2011 | GFS 路线的简化变体 |
| ☐ | P1 | [Distributed Directory Service in the Farsite File System](https://www.usenix.org/legacy/event/osdi06/tech/douceur.html) | Microsoft Research | OSDI 2006 | 目录分区与跨分区 rename 的早期方案 |
| ☐ | P1 | [A Transparently-Scalable Metadata Service for the Ursa Minor Storage System](https://www.usenix.org/conference/usenix-atc-10/transparently-scalable-metadata-service-ursa-minor-storage-system) | CMU 等 | ATC 2010 | 跨分区元数据操作，GIGA+ 同期的另一路线 |
| ☐ | P1 | [Adaptive and Scalable Metadata Management to Support a Trillion Files](https://doi.org/10.1145/1654059.1654086) | — | SC 2009 | 大规模目录自适应划分 |
| ☐ | P1 | [Everyone Loves File: File Storage Service (FSS) in Oracle Cloud Infrastructure](https://www.usenix.org/conference/atc19/presentation/kuszmaul) | Oracle | ATC 2019 | 公有云文件服务的设计论文，仓库无同类 |
| ☐ | P1 | [FlexGroup Volumes: A Distributed WAFL File System](https://www.usenix.org/conference/atc19/presentation/kesavan) | NetApp | ATC 2019 | 企业级横向扩展 NAS 的命名空间分布 |
| ☐ | P1 | [From Research to Practice: Experiences Engineering a Production Metadata Database for a Scale Out File System](https://www.usenix.org/conference/fast14/technical-sessions/presentation/johnson) | — | FAST 2014 | 横向扩展文件系统的生产元数据库经验 |
| ☐ | P1 | [DAOS and Friends: A Proposal for an Exascale Storage System](https://doi.org/10.1109/sc.2016.49) | — | SC 2016 | 已有 DAOS 精读的前身 |
| ☐ | P1 | [On the Role of Burst Buffers in Leadership-Class Storage Systems](https://doi.org/10.1109/msst.2012.6232369) | — | MSST 2012 | burst buffer 方向的起点 |
| ☐ | P1 | [Best Practices and Lessons Learned from Deploying and Operating Large-Scale Data-Centric Parallel File Systems](https://doi.org/10.1109/sc.2014.23) | — | SC 2014 | 大规模并行文件系统部署与运维经验 |
| ☐ | P1 | [Dayu: Fast and Low-interference Data Recovery in Very-large Storage Systems](https://www.usenix.org/conference/atc19/presentation/wang-zhufan) | — | ATC 2019 | 大规模恢复调度 |
| ☐ | P1 | [IASO: A Fail-Slow Detection and Mitigation Framework for Distributed Storage Services](https://www.usenix.org/conference/atc19/presentation/panda) | — | ATC 2019 | Fail-Slow at Scale 与 Perseus 之间的一环 |
| ☐ | P1 | [Lessons and Actions: What We Learned from 10K SSD-Related Storage System Failures](https://www.usenix.org/conference/atc19/presentation/xu) | — | ATC 2019 | SSD 相关存储系统故障研究 |
| ☐ | P1 | [Measurement and Analysis of Large-Scale Network File System Workloads](https://www.usenix.org/conference/2008-usenix-annual-technical-conference/measurement-and-analysis-large-scale-network-file) | — | ATC 2008 | 网络文件系统负载刻画 |
| ☐ | P1 | [A Five-Year Study of File-System Metadata](https://www.usenix.org/conference/fast-07/five-year-study-file-system-metadata) | — | FAST 2007 | 文件大小、目录等分布的基础数据 |
| ☐ | P2 | [Ursa Minor: Versatile Cluster-based Storage](https://www.usenix.org/conference/fast-05/ursa-minor-versatile-cluster-based-storage) | CMU | FAST 2005 | 按对象选择冗余方案的早期集群存储 |
| ☐ | P2 | [OceanStore: An Architecture for Global-Scale Persistent Storage](https://doi.org/10.1145/378993.379239) | UC Berkeley | ASPLOS 2000 | 广域持久存储，与 FARSITE 同期 |
| ☐ | P2 | [CORFU: A Shared Log Design for Flash Clusters](https://www.usenix.org/conference/nsdi12/technical-sessions/presentation/balakrishnan) | Microsoft Research 等 | NSDI 2012 | 共享日志路线起点 |
| ☐ | P2 | [Robustness in the Salus Scalable Block Store](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/wang_yang) | UT Austin 等 | NSDI 2013 | 端到端校验的块存储 |
| ☐ | P2 | [Blizzard: Fast, Cloud-scale Block Storage for Cloud-oblivious Applications](https://www.usenix.org/conference/nsdi14/technical-sessions/presentation/mickens) | Microsoft Research 等 | NSDI 2014 | FDS 之上的块存储 |
| ☐ | P2 | [Strata: A Cross Media File System](https://doi.org/10.1145/3132747.3132770) | UT Austin 等 | SOSP 2017 | Assise 的前身思路（操作日志 + 摘要） |
| ☐ | P2 | [SplitFS: Reducing Software Overhead in File Systems for Persistent Memory](https://doi.org/10.1145/3341301.3359631) | UT Austin 等 | SOSP 2019 | 用户态数据路径 + 内核元数据的分工 |
| ☐ | P2 | [Spyglass: Fast, Scalable Metadata Search for Large-Scale Storage Systems](https://www.usenix.org/conference/fast-09/spyglass-fast-scalable-metadata-search-large-scale-storage-systems) | — | FAST 2009 | 元数据检索，GUFI 的先行工作 |
| ☐ | P2 | [Data ONTAP GX: A Scalable Storage Cluster](https://www.usenix.org/legacy/event/fast07/tech/eisler.html) | NetApp | FAST 2007 | FlexGroup 之前的集群化尝试 |
| ☐ | P2 | [Efficient Object Storage Journaling in a Distributed Parallel File System](https://www.usenix.org/legacy/event/fast10/tech/full_papers/oral.pdf) | ORNL 等 | FAST 2010 | Lustre OST 日志优化 |
| ☐ | P2 | [Parallel I/O and the Metadata Wall](https://doi.org/10.1145/2159352.2159356) | — | PDSW 2011 | HPC 元数据瓶颈的问题陈述 |
| ☐ | P2 | [On the Duality of Data-Intensive File System Design: Reconciling HDFS and PVFS](https://doi.org/10.1145/2063384.2063474) | — | SC 2011 | HDFS 与并行文件系统的对照 |
| ☐ | P2 | [Performance and Scalability Evaluation of the Ceph Parallel File System](https://doi.org/10.1145/2538542.2538562) | — | PDSW 2013 | Ceph 早期 HPC 评估 |
| ☐ | P2 | [Atlas: Baidu’s Key-Value Storage System for Cloud Data](https://doi.org/10.1109/msst.2015.7208288) | 百度 | MSST 2015 | 百度云数据存储，Baidu CFS 之前的系统 |
| ☐ | P2 | [BlobSeer: Next-Generation Data Management for Large Scale Infrastructures](https://doi.org/10.1016/j.jpdc.2010.08.004) | — | JPDC 2011 | 版本化 blob 存储 |
| ☐ | P2 | [Walnut: A Unified Cloud Object Store](https://doi.org/10.1145/2213836.2213947) | — | SIGMOD 2012 | 统一对象存储 |
| ☐ | P2 | [The Design and Implementation of the Warp Transactional Filesystem](https://www.usenix.org/conference/nsdi16/technical-sessions/presentation/escriva) | — | NSDI 2016 | 事务性分布式文件系统 |
| ☐ | P2 | [The Freeze-Frame File System](https://doi.org/10.1145/2987550.2987578) | — | SoCC 2016 | 按时间点一致读取的文件系统 |
| ☐ | P2 | [SCFS: A Shared Cloud-backed File System](https://www.usenix.org/conference/atc14/technical-sessions/presentation/bessani) | — | ATC 2014 | 云存储后端文件系统，对照 JuiceFS |
| ☐ | P2 | [Gnothi: Separating Data and Metadata for Efficient and Available Storage Replication](https://www.usenix.org/conference/atc12/technical-sessions/presentation/wang) | — | ATC 2012 | 数据与元数据分离复制 |
| ☐ | P2 | [Janus: Optimal Flash Provisioning for Cloud Storage Workloads](https://www.usenix.org/conference/atc13/technical-sessions/presentation/albrecht) | Google | ATC 2013 | Colossus flash 配置，CacheSack 的前置工作 |
| ☐ | P2 | [Explicit Control in the Batch-Aware Distributed File System](https://www.usenix.org/legacy/event/nsdi04/tech/bent.html) | — | NSDI 2004 | 面向批处理负载的显式控制 |
| ☐ | P2 | [Speculative Execution in a Distributed File System](https://doi.org/10.1145/1095810.1095829) | — | SOSP 2005 | 客户端推测执行掩盖同步延迟 |
| ☐ | P2 | [IRON File Systems](https://doi.org/10.1145/1095810.1095830) | — | SOSP 2005 | 部分磁盘故障下的文件系统行为 |
| ☐ | P2 | [HARDFS: Hardening HDFS with Selective and Lightweight Versioning](https://www.usenix.org/conference/fast13/technical-sessions/presentation/do) | — | FAST 2013 | HDFS 加固 |
| ☐ | P2 | [Simple Testing Can Prevent Most Critical Failures](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan) | — | OSDI 2014 | 分布式系统生产故障分析，含 HDFS |
| ☐ | P2 | [Correlated Crash Vulnerabilities](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/alagappan) | 威斯康星大学 | OSDI 2016 | 相关崩溃下的分布式存储漏洞 |
| ☐ | P2 | [Uncovering Bugs in Distributed Storage Systems during Testing (Not in Production!)](https://www.usenix.org/conference/fast16/technical-sessions/presentation/deligiannis) | Microsoft 等 | FAST 2016 | 分布式存储系统化测试 |
| ☐ | P2 | [Measurement and Analysis of TCP Throughput Collapse in Cluster-based Storage Systems](https://www.usenix.org/legacy/event/fast08/tech/phanishayee.html) | CMU 等 | FAST 2008 | incast 问题；3FS 防拥塞的背景 |
| ☐ | P2 | [Are Disks the Dominant Contributor for Storage Failures?](https://www.usenix.org/legacy/event/fast08/tech/jiang.html) | — | FAST 2008 | 存储子系统故障归因 |
| ☐ | P2 | [Repair Pipelining for Erasure-Coded Storage](https://www.usenix.org/conference/atc17/technical-sessions/presentation/li-runhui) | 香港中文大学等 | ATC 2017 | 单块修复流水线，RepairBoost 的前置 |
| ☐ | P2 | [Parity Logging with Reserved Space](https://www.usenix.org/conference/fast14/technical-sessions/presentation/chan) | 香港中文大学 | FAST 2014 | EC 更新，TSUE 的前置 |
| ☐ | P2 | [PARIX: Speculative Partial Writes in Erasure-Coded Systems](https://www.usenix.org/conference/atc17/technical-sessions/presentation/li-huiba) | — | ATC 2017 | EC 部分写 |
| ☐ | P2 | [OpenEC: Toward Unified and Configurable Erasure Coding Management in Distributed Storage Systems](https://www.usenix.org/conference/fast19/presentation/li) | 香港中文大学等 | FAST 2019 | 可配置 EC 管理框架 |
| ☐ | P2 | [EC-Cache: Load-Balanced, Low-Latency Cluster Caching with Online Erasure Coding](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/rashmi) | — | OSDI 2016 | EC 用于集群缓存 |
| ☐ | P2 | [Boxwood: Abstractions as the Foundation for Storage Infrastructure](https://www.usenix.org/legacy/event/osdi04/tech/maccormick.html) | Microsoft Research | OSDI 2004 | 分布式抽象之上构建文件系统 |

## 4. 已收录但缺单篇精读

### 4.1 2000–2019 经典（72 篇）

这些论文在 [essential-papers-2000-2026.md](essential-papers-2000-2026.md) 中只有一句话定位，主题文档只覆盖 2020 年以后，所以既没有详解也没有精读。同一脉络内按年份排列。

#### GFS、HDFS 与 Colossus 一线（5 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P0 | 2003 | [The Google File System](https://doi.org/10.1145/945445.945450) | SOSP | 整条路线的起点：单 master、大块、租约与记录追加；精读时对照 HDFS、Colossus、Tectonic |
| ◐ | P1 | 2009 | [GFS: Evolution on Fast-Forward（访谈）](https://queue.acm.org/detail.cfm?id=1594206) | ACM Queue | 与 GFS 合并成一篇，衔接已有的 Colossus 精读 |
| ◐ | P0 | 2010 | [The Hadoop Distributed File System](https://doi.org/10.1109/msst.2010.5496972) | MSST | HopsFS、FileScale 的改造起点，多篇元数据论文的对照 |
| ◐ | P1 | 2013 | [The Quantcast File System](https://doi.org/10.14778/2536222.2536234) | VLDB | 默认纠删码的 HDFS 替代 |
| ◐ | P1 | 2017 | [Azure Data Lake Store](https://doi.org/10.1145/3035918.3056100) | SIGMOD | 微服务化元数据与分层存储 |

#### Ceph 一线（6 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P0 | 2004 | [Dynamic Metadata Management for Petabyte-scale File Systems](https://doi.org/10.1109/SC.2004.22) | SC | 动态子树分区，读 Lunule 的前提 |
| ◐ | P0 | 2006 | [Ceph: A Scalable, High-Performance Distributed File System](https://www.usenix.org/conference/osdi-06/ceph-scalable-high-performance-distributed-file-system) | OSDI | CephFS 调研的原始论文 |
| ◐ | P0 | 2006 | [CRUSH](https://doi.org/10.1109/sc.2006.19) | SC | 放置算法，MAPX 的基础 |
| ◐ | P0 | 2007 | [RADOS](https://doi.org/10.1145/1374596.1374606) | PDSW | 对象层复制、故障检测与恢复 |
| ◐ | P1 | 2015 | [Mantle: A Programmable Metadata Load Balancer for the Ceph File System](https://doi.org/10.1145/2807591.2807607) | SC | 可编程均衡策略，与 Lunule 成对 |
| ◐ | P0 | 2019 | [File Systems Unfit as Distributed Storage Backends（BlueStore）](https://doi.org/10.1145/3341301.3359656) | SOSP | SeaStore 的前作 |

#### 并行文件系统与 HPC（9 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P2 | 2000 | [PVFS: A Parallel File System for Linux Clusters](https://www.usenix.org/conference/als-2000/pvfs-parallel-file-system-linux-clusters) | Annual Linux Showcase | 早期开源并行文件系统 |
| ◐ | P1 | 2002 | [GPFS: A Shared-Disk File System for Large Computing Clusters](https://www.usenix.org/conference/fast-02/gpfs-shared-disk-file-system-large-computing-clusters) | FAST | 共享磁盘 + 分布式锁，对照 Lustre LDLM、Lockify |
| ◐ | P1 | 2003 | [Lustre: Building a File System for 1,000-node Clusters](https://www.kernel.org/doc/ols/2003/ols2003-pages-380-386.pdf) | OLS（非同行评审） | Lustre 调研的公开原始说明 |
| ◐ | P1 | 2008 | [Scalable Performance of the Panasas Parallel File System](https://www.usenix.org/conference/fast-08/scalable-performance-panasas-parallel-file-system) | FAST | 对象存储设备 + 客户端 RAID |
| ◐ | P1 | 2009 | [PLFS: A Checkpoint Filesystem for Parallel Applications](https://doi.org/10.1145/1654059.1654081) | SC | N-1 转 N-N 的 checkpoint |
| ◐ | P2 | 2010 | [Panache: A Parallel File System Cache for Global File Access](https://www.usenix.org/conference/fast-10/panache-parallel-file-system-cache-global-file-access) | FAST | GPFS 广域缓存 |
| ◐ | P1 | 2016 | [An Ephemeral Burst-Buffer File System for Scientific Applications（BurstFS）](https://doi.org/10.1109/sc.2016.68) | SC | UnifyFS 前身，建议与 UnifyFS 合读 |
| ◐ | P2 | 2018 | [GekkoFS（会议版）](https://doi.org/10.1109/cluster.2018.00049) | CLUSTER | 与期刊版合并 |
| ◐ | P1 | 2018 | [A Year in the Life of a Parallel File System](https://doi.org/10.1109/sc.2018.00077) | SC | 生产 PFS 性能实测 |

#### 元数据服务（9 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P2 | 2002 | [FARSITE](https://www.usenix.org/conference/osdi-02/farsite-federated-available-and-reliable-storage-incompletely-trusted-environment) | OSDI | 无服务器、部分可信环境；与 2006 目录服务论文合读 |
| ◐ | P1 | 2011 | [Scale and Concurrency of GIGA+](https://www.usenix.org/conference/fast11/scale-and-concurrency-giga-file-system-directories-millions-files) | FAST | 大目录分裂，IndexFS 的前提 |
| ◐ | P1 | 2013 | [TABLEFS](https://www.usenix.org/conference/atc13/technical-sessions/presentation/ren) | ATC | 元数据进 LSM 树 |
| ◐ | P0 | 2014 | [IndexFS](https://doi.org/10.1109/sc.2014.25) | SC | CMU 元数据路线的核心一篇 |
| ◐ | P1 | 2015 | [CalvinFS](https://www.usenix.org/conference/fast15/technical-sessions/presentation/thomson) | FAST | 确定性事务承载元数据，FileScale 同一课题组的前作 |
| ◐ | P1 | 2015 | [ShardFS vs. IndexFS](https://doi.org/10.1145/2806777.2806844) | SoCC | 目录复制与分片的对比 |
| ◐ | P2 | 2015 | [DeltaFS（初始提案）](https://doi.org/10.1145/2834976.2834984) | PDSW | 与 SC 2021 版合并 |
| ◐ | P0 | 2017 | [HopsFS](https://www.usenix.org/conference/fast17/technical-sessions/presentation/niazi) | FAST | λFS 的改造对象与基线 |
| ◐ | P1 | 2017 | [LocoFS](https://doi.org/10.1145/3126908.3126928) | SC | 目录与文件元数据解耦，InfiniFS 的先声 |

#### 对象、小文件与云存储（9 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P0 | 2010 | [Finding a Needle in Haystack](https://www.usenix.org/conference/osdi10/finding-needle-haystack-facebooks-photo-storage) | OSDI | SeaweedFS、FastDFS trunk 的机制来源 |
| ◐ | P0 | 2011 | [Windows Azure Storage](https://doi.org/10.1145/2043556.2043571) | SOSP | 流层 / 分区层分离，盘古、EBS 的对照 |
| ◐ | P1 | 2012 | [Flat Datacenter Storage](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/nightingale) | OSDI | 扁平网络下无数据局部性 |
| ◐ | P1 | 2014 | [f4: Facebook’s Warm BLOB Storage System](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/muralidhar) | OSDI | 温数据纠删码，Tectonic 的前身之一 |
| ◐ | P2 | 2014 | [Pelican](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/balakrishnan) | OSDI | 冷存储，与 TapeOBS 对照 |
| ◐ | P1 | 2014 | [Tachyon](https://doi.org/10.1145/2670979.2670985) | SoCC | Alluxio 前身，对照 JuiceFS |
| ◐ | P1 | 2016 | [Ambry](https://doi.org/10.1145/2882903.2903738) | SIGMOD | 跨地域 blob 存储，与 ACOS 对照 |
| ◐ | P1 | 2018 | [PolarFS](https://doi.org/10.14778/3229863.3229872) | VLDB | 用户态 RDMA/SPDK + ParallelRaft |
| ◐ | P0 | 2019 | [CFS: A Distributed File System for Large Scale Container Platforms（ChubaoFS / CubeFS）](https://doi.org/10.1145/3299869.3314046) | SIGMOD | CubeFS 调研的原始论文 |

#### 复制、共识与基础组件（12 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P2 | 2001 | [Paxos Made Simple](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf) | SIGACT News | 背景材料 |
| ◐ | P1 | 2004 | [Chain Replication](https://www.usenix.org/conference/osdi-04/chain-replication-supporting-high-throughput-and-availability) | OSDI | 与 CRAQ 合读 |
| ◐ | P2 | 2006 | [The Chubby Lock Service](https://www.usenix.org/conference/osdi-06/chubby-lock-service-loosely-coupled-distributed-systems) | OSDI | GFS master 选举依赖 |
| ◐ | P1 | 2006 | [Bigtable](https://www.usenix.org/conference/osdi-06/bigtable-distributed-storage-system-structured-data) | OSDI | GFS 的主要上层，Colossus 元数据宿主 |
| ◐ | P2 | 2007 | [Dynamo](https://doi.org/10.1145/1294261.1294281) | SOSP | 与 GFS 相对的去中心化路线 |
| ◐ | P2 | 2007 | [Sinfonia](https://doi.org/10.1145/1294261.1294278) | SOSP | mini-transaction |
| ◐ | P2 | 2007 | [Paxos Made Live](https://doi.org/10.1145/1281100.1281103) | PODC | 共识工程化 |
| ◐ | P0 | 2009 | [Object Storage on CRAQ](https://www.usenix.org/conference/usenix-09/object-storage-craq-high-throughput-chain-replication-read-mostly-workloads) | ATC | 3FS 数据复制协议的来源 |
| ◐ | P2 | 2010 | [ZooKeeper](https://www.usenix.org/conference/usenix-atc-10/zookeeper-wait-free-coordination-internet-scale-systems) | ATC | HDFS HA 等依赖 |
| ◐ | P2 | 2012 | [Spanner](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/corbett) | OSDI | 全局一致背景 |
| ◐ | P1 | 2013 | [Copysets](https://www.usenix.org/conference/atc13/technical-sessions/presentation/cidon) | ATC | 放置与丢失概率，3FS 链表布局的参照 |
| ◐ | P2 | 2014 | [Raft](https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro) | ATC | 背景材料 |

#### 纠删码（6 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P2 | 2010 | [Network Coding for Distributed Storage Systems](https://doi.org/10.1109/TIT.2010.2054295) | IEEE TIT | 再生码理论 |
| ◐ | P1 | 2012 | [Erasure Coding in Windows Azure Storage](https://www.usenix.org/conference/atc12/technical-sessions/presentation/huang) | ATC | LRC 生产引入，与 WAS 合读 |
| ◐ | P2 | 2013 | [XORing Elephants](https://doi.org/10.14778/2535573.2488339) | VLDB | HDFS 上的 LRC |
| ◐ | P2 | 2014 | [Hitchhiker](https://doi.org/10.1145/2619239.2626325) | SIGCOMM | piggyback 修复 |
| ◐ | P2 | 2017 | [Giza](https://www.usenix.org/conference/atc17/technical-sessions/presentation/chen-yu-lin) | ATC | 跨数据中心 EC，与 ACOS 对照 |
| ◐ | P2 | 2018 | [Clay Codes](https://www.usenix.org/conference/fast18/presentation/vajha) | FAST | 已进入 Ceph 的 MSR 码 |

#### 客户端与新硬件（4 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P1 | 2017 | [To FUSE or Not to FUSE](https://www.usenix.org/conference/fast17/technical-sessions/presentation/vangoor) | FAST | XFUSE / RFUSE 的起点 |
| ◐ | P2 | 2019 | [ExtFUSE](https://www.usenix.org/conference/atc19/presentation/bijlani) | ATC | eBPF 下沉 FUSE 处理 |
| ◐ | P2 | 2017 | [Octopus（会议版）](https://www.usenix.org/conference/atc17/technical-sessions/presentation/lu) | ATC | 已有 Octopus+ 精读覆盖主要内容 |
| ◐ | P2 | 2019 | [Orion](https://www.usenix.org/conference/fast19/presentation/yang) | FAST | 内核态 PM + RDMA 文件系统 |

#### 可靠性与实证（12 篇）

| 状态 | 优先级 | 年份 | 论文 | 会议 | 精读关注点 |
|:--:|:--:|:--:|------|------|------|
| ◐ | P2 | 2007 | [Failure Trends in a Large Disk Drive Population](https://www.usenix.org/legacy/event/fast07/tech/pinheiro.html) | FAST | 磁盘故障实证 |
| ◐ | P2 | 2007 | [Disk Failures in the Real World](https://www.usenix.org/legacy/event/fast07/tech/schroeder.html) | FAST | 磁盘年化故障率 |
| ◐ | P2 | 2008 | [An Analysis of Data Corruption in the Storage Stack](https://www.usenix.org/legacy/event/fast08/tech/bairavasundaram.html) | FAST | 静默损坏 |
| ◐ | P2 | 2008 | [Avoiding the Disk Bottleneck in the Data Domain Deduplication File System](https://www.usenix.org/legacy/event/fast08/tech/zhu.html) | FAST | 去重 |
| ◐ | P1 | 2010 | [Availability in Globally Distributed Storage Systems](https://www.usenix.org/conference/osdi10/availability-globally-distributed-storage-systems) | OSDI | GFS 集群上的可用性实证，与 GFS 合读 |
| ◐ | P2 | 2013 | [The Tail at Scale](https://doi.org/10.1145/2408776.2408794) | CACM | 尾延迟 |
| ◐ | P2 | 2014 | [What Bugs Live in the Cloud?](https://doi.org/10.1145/2670979.2670986) | SoCC | 云系统缺陷研究 |
| ◐ | P2 | 2015 | [A Large-Scale Study of Flash Memory Failures in the Field](https://doi.org/10.1145/2745844.2745848) | SIGMETRICS | SSD 现场故障 |
| ◐ | P2 | 2016 | [Flash Reliability in Production](https://www.usenix.org/conference/fast16/technical-sessions/presentation/schroeder) | FAST | SSD 可靠性 |
| ◐ | P1 | 2017 | [Redundancy Does Not Imply Fault Tolerance](https://www.usenix.org/conference/fast17/technical-sessions/presentation/ganesan) | FAST | 单点损坏击穿冗余 |
| ◐ | P2 | 2017 | [Gray Failure](https://doi.org/10.1145/3102980.3103005) | HotOS | 灰色故障 |
| ◐ | P1 | 2018 | [Fail-Slow at Scale](https://www.usenix.org/conference/fast18/presentation/gunawi) | FAST | Perseus 的前提 |

### 4.2 2020 年以后（28 篇）

下列条目在主题文档中有小节或简述，但没有单篇精读文档。

| 主题文档 | 建议先做 | 其余 |
|----------|----------|------|
| [HPC 与 AI 训练存储](hpc-ai-storage.md) | HadaFS、ByteCheckpoint、DeltaFS、UnifyFS | GekkoFS、CHFS、Quiver、SHADE、SiloD、Fluid、CheckFreq、Check-N-Run、Gemini |
| [客户端与通用技术](client-and-general-techniques.md) | DFUSE、XFUSE、RFUSE、Tiger、Perseus | Concordia、ECWide、Wide LRC、RepairBoost、ParaRC、Failure Recovery and Logging of PFS、Crash-Consistency Bugs in PFS、Metis |
| [新硬件](new-hardware.md) | DPC（ICPP 2024） | Famfs |

## 5. 现有文档中需要顺手修正的地方

本次核对时发现，尚未改动原文：

1. [essential-papers-2000-2026.md](essential-papers-2000-2026.md) 第 0 节与 [README.md](README.md) 第 7 节写“2026 年 7 月的 OSDI / ATC 2026”。ATC 2026 由 ACM SIGOPS 主办，会期是 2026-11（香港），不在 7 月。
2. [README.md](README.md) 开头称“清单中 2020 年后的条目均可在详解文档中找到对应小节”，但 Physalia、ShardStore、FoundationDB、CoorDL 四篇在主题文档中没有小节。
3. [metadata-scalability.md](metadata-scalability.md) 第 3 节：Fletch 现为 IEEE ToN 2026，SwitchDelta 现为 ICDE 2026，“待确认”可以去掉。
4. “Failure Recovery and Logging of High-Performance Parallel File Systems”标为 TOS 2021，Crossref 登记为 TOS 18(2)，2022 年（在线 2022-04）；机构可补爱荷华州立大学等。
5. 第 11 节对应表写 BeeGFS“无同行评审论文”，建议改为“无官方系统论文”，并加上 CLUSTER 2022 的实证研究。

## 6. 检索范围与遗漏风险

| 来源 | 覆盖 | 方式 |
|------|------|------|
| FAST 2020–2026 | 完整 | USENIX 官网 program 逐条看题目 |
| OSDI 2020–2026、ATC 2020–2025、NSDI 2020–2026 | 题目全量抓取 | 按关键词过滤后看题目 |
| SOSP 2025、SOSP 2026、ATC 2026 | 录用列表 | 按关键词过滤后看题目 |
| EuroSys、SoCC、SC、ASPLOS、ICPP、HPDC、HotStorage、SYSTOR、TOS、TPDS、IPDPS、CLUSTER、VLDB、SIGMOD、SOSP 2021–2024（均指 2020 年后） | **不完整** | Crossref 关键词检索，受返回条数限制，必有遗漏 |
| SC 2026、SoCC 2026、MSST | 未覆盖 | 未检索到数据 |
| FAST 2003–2019、OSDI 2004–2018、ATC / USENIX 2003–2019、NSDI 2004–2019 | 大部分 | USENIX 官网 program，按关键词过滤后看题目；2012 年前为旧版页面，FAST 2012 与 ATC 2010、FAST 2009–2010、OSDI 2008、NSDI 2009–2010、USENIX 2003 / 2008–2009 解析不完整 |
| SOSP、EuroSys、SC、MSST、SoCC、SIGMOD、VLDB、PDSW、CLUSTER、TOS、ASPLOS 2000–2019 | **不完整** | Crossref 关键词检索，按引用数看前列 |
| 总清单 2000–2019 条目 | 完整 | 逐条列入第 4.1 节 |

收录时剔除了纯单机文件系统、KV 存储、向量检索、移动端存储、LLM KV cache 等方向，少数与客户端或数据路径直接相关的除外。FAST 2027 Spring 录用列表已看，未见 DFS 主题；可留意 ByteTier（分层块/云存储）和 Kratos（慢盘检测），待 2027 年 2 月正式发表后再评估。

下次更新：补 EuroSys / SoCC / SC 的官方 program 全量扫描；FAST 2027 与 NSDI 2027 发表后复核。
