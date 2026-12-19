# 面向新硬件的分布式文件系统论文调研（2020 年以后）

> 初次调研于 2026-08-15，近期论文补充于 2026-12-19。本次补充对象存储计算下推及远程 NVMe 访问。
>
> 范围说明：本文调研 2020 年（含）之后发表的、以新硬件（persistent memory / PM、RDMA、NVMe & NVMe-oF、SmartNIC / DPU、CXL）为核心设计目标的**分布式文件系统**论文。所有论文均经过网络检索逐篇核实（会议、年份、作者机构、内容），未经核实的信息标注"待确认"。纯 KV 存储类工作（如 FUSEE、ROLEX、Sherman、Clover 等 disaggregated-memory KV）不属于文件系统，已明确排除。每篇论文附面向分布式文件系统设计者的设计启示。

---

## 1. 硬件趋势综述

### 1.1 Persistent Memory：从主角到"遗产硬件"

- 2019-2021 年 Intel Optane DC Persistent Memory（PMem，DIMM 形态，字节寻址，~300ns 延迟）是学术界分布式文件系统研究的绝对主角：Assise（OSDI'20）、Octopus+（TOS'21）、LineFS（SOSP'21）、SingularFS（ATC'23）全部以 Optane PMem 为目标硬件。
- **2022 年 7 月 Intel 宣布终止 Optane 业务**（Wind down），此后仅消化库存、履行既有合同。这意味着上述论文的目标硬件已无量产渠道，其原型系统在新集群上不可直接复现。
- 但 PM 论文的**软件设计遗产依然有效**：字节粒度日志、操作粒度（而非块粒度）一致性、用户态直写、crash-consistent 数据结构等技术，可迁移到低延迟 NVMe SSD（如 Optane SSD 后继者、三星 Z-NAND、CXL persistent memory 设备）或带电容保护的 DRAM 写缓冲上。
- 业界替代路径：CXL 附加内存（含未来的 CXL persistent memory）、NVDIMM-N、以及"高速 SSD + 电容保护 DRAM"组合。DAOS 的演进（见 §8）是最典型的案例——它 2020 年论文以 PMem 为一等公民，2023 年被迫推出 "Beyond PM" 的纯 NVMe 模式（Metadata-on-SSD）。

### 1.2 RDMA：从可选优化到默认假设

- 100/200/400 Gbps RDMA（InfiniBand / RoCEv2）已是 AI 训练存储集群的默认网络。单边 verbs（READ/WRITE）允许客户端绕过服务端 CPU 直接访问远端内存，把"网络往返"从毫秒级 RPC 变为个位数微秒。
- 对 DFS 设计的影响：
  - **CPU 成为新瓶颈**：网络与介质延迟都进入微秒级后，软件路径（RPC 编解码、内存拷贝、锁）占比反而上升，催生 kernel-bypass、零拷贝、run-to-completion 线程模型。
  - **数据/元数据路径分化**：大 IO 走单边 RDMA 直达存储介质（Octopus+、3FS），小 IO 与元数据走 RPC（双边 verbs），几乎成为标准范式。
  - **一致性协议下沉**：RDMA 允许把复制协议做成"客户端直写多副本 NVM"（Assise 的 chain replication）或由 NIC 代理（LineFS）。

### 1.3 SmartNIC / DPU：把文件系统搬进网卡

- NVIDIA BlueField（ARM 核 + NIC + PCIe switch）、AWS Nitro、阿里 CIPU 等 DPU 已在云厂商大规模部署。两类用法：
  1. **offload 后台任务**：把复制、压缩、CRC、日志 digest 等 CPU 密集工作移到 NIC ARM 核，释放主机 CPU 并降低性能干扰（LineFS）。
  2. **offload 整个客户端**：文件系统客户端整体运行在 DPU 上，主机侧只剩 virtio-fs / virtio-blk 等标准设备接口，实现零主机开销 + 裸金属/VM/容器统一接入 + 租户隔离（DPFS、DPC；Fisc 是部分卸载：网络与安全在 DPU，存储协议在存储侧 proxy，容器内仍保留极薄的 RPC 客户端）。
- 关键工程事实：DPU 上的 ARM 核（wimpy cores）单核性能约为主机 x86 的 30-50%，直接移植软件会**变慢**——LineFS 的核心贡献正是用流水线并行掩盖 wimpy core 劣势。

### 1.4 NVMe / NVMe-oF：介质快到文件系统必须让路

- PCIe 4.0/5.0 NVMe SSD 单盘 7-14 GB/s、百万级 IOPS；NVMe-oF 让远端 SSD 延迟只比本地高 ~10μs。
- 影响：用户态 IO 栈（SPDK）、每盘单线程 shared-nothing 引擎（DAOS）、不依赖读缓存、直接压榨全闪随机读带宽的路线（3FS 以 USRBIO 零拷贝直读 + 全副本读分摊带宽；注意 3FS 论文与设计说明并未明确写出"放弃读缓存"的结论）。
- 商业系统 VAST Data 基于 NVMe-oF 的 DASE（Disaggregated Shared-Everything）架构是该方向的工业代表，但**没有同行评审论文**，只有白皮书（本文按任务要求标注，不设独立章节）。

### 1.5 CXL：下一个周期的"共享存储介质"

- CXL 2.0/3.x 允许多主机通过 switch 共享一个内存池（load/store 直访）。这在物理上重新创造了"多机共享一块字节寻址介质"的场景——恰好是 PM DFS 论文假设的硬件形态，且比 RDMA 更低延迟（亚微秒）。
- 文件系统层面的探索刚起步：famfs（Micron，内核补丁 + FAST'25 poster）提供多主机共享挂载的 fs-dax 文件系统；学术界开始出现基于 CXL 共享内存的分布式 page cache / 元数据协调工作（多为 2025-2026 preprint，见 §10）。真实 CXL switch + 多主机共享内存硬件 2026 年仍未大规模上市，多数工作基于模拟或单机 CXL 扩展卡。

---

## 2. Assise: Performance and Availability via Client-local NVM in a Distributed File System

- **会议**：OSDI 2020（USENIX）
- **作者/机构**：Thomas E. Anderson、Henry N. Schuh（Univ. of Washington）、Marco Canini（KAUST）、Jongyul Kim、Youngjin Kwon（KAIST）、Dejan Kostić、Waleed Reda（KTH；Reda 为主要学生作者，兼 UCLouvain）、Simon Peter、Emmett Witchel（UT Austin），共 9 人
- **链接**：https://www.usenix.org/conference/osdi20/presentation/anderson ；代码 https://github.com/ut-osa/assise
- **目标硬件**：客户端本地 Intel Optane DC PMem + RDMA 网络

### 核心设计

- 颠覆"存储在远端服务器"的传统 DFS 模型：把 PM 放在**客户端本地**，计算与存储 colocate。
- **数据路径**：应用通过用户态库文件系统 LibFS（基于 Strata 演化）直接写 process-local 的 PM 更新日志（无内核、无网络）；pessimistic 模式在 `fsync` 时、optimistic 模式在 `dsync` 或日志驱逐时，经 RDMA write-with-immediate 把日志链式复制到热备副本的 PM；日志满时按 LRU 驱逐到每 socket 一个的 SharedFS 守护进程的共享缓存，再到冷层（SSD）。读依次查进程本地读写缓存 → 本节点 SharedFS → 温副本远端 PM 与冷存储（并行）。
- **缓存/一致性**：核心是 CC-NVM——一个**持久、可线性化、可崩溃恢复**的分布式 coherence 协议，把客户端本地 PM 当作 linearizable cache 管理；一致性粒度是 IO 操作（操作日志）而非固定大小的块，显著降低 false sharing 与协议流量；提供 prefix crash consistency。
- **可用性**：热备节点（failover replica）在其本地 PM 中持有最新日志副本，故障切换时无需从远端重建缓存，实现亚秒级 failover。

### 关键实验结果

- 对比 Ceph/BlueStore、NFS、Octopus：LevelDB 同步写延迟比 Ceph 低 22×；Varmail 吞吐约为 Ceph 的 55×（摘要称 56×）；LevelDB 热备切换 230 ms 对 Ceph 23.7 s（103×）；原子文件操作扩展到 Ceph 的 554×、Orion 仿真的 69×；Postfix 最多为 Ceph 的 5.6×；MinuteSort 比 NFS 快 2.2×。
- **逐节精读**：[assise-osdi2020.md](../assise-osdi2020/deep-read.md)

### 局限

- 强依赖 Optane PMem（已停产）；客户端本地放持久数据改变了运维模型（客户端节点故障=数据副本故障）；副本与子树策略由管理员手工配置；后台发布与复制占用大量客户端 CPU（LineFS 测得 100GbE 下约 5 核）；用户态 LibFS + 每 socket SharedFS 守护进程的架构侵入性强（Strata 中对应组件称 KernFS）。

### 设计启示

- "操作粒度一致性 + 客户端本地持久日志"思路可用于客户端 SDK 的写路径：客户端先写本地持久 WAL（NVMe/电容 DRAM），后台再推给存储节点，可把小写延迟从网络往返降为本地持久化延迟——但需承担客户端故障域的复杂性，与多数 DFS"客户端无状态"的假设冲突，适合作为可选的强化写缓冲模式。
- 分层本地性（process/socket/client-local）对读缓存层次设计有直接参考价值。

---

## 3. Octopus+: An RDMA-Enabled Distributed Persistent Memory File System

- **期刊**：ACM Transactions on Storage, Vol.17 No.3, Article 19, 2021 年 8 月（ATC 2017 Octopus 的扩展期刊版）
- **作者/机构**：Bohong Zhu、Youmin Chen、Qing Wang、Youyou Lu、Jiwu Shu（清华大学存储研究组）
- **链接**：https://doi.org/10.1145/3448418 ；PDF https://storage.cs.tsinghua.edu.cn/papers/tos21octopus.pdf
- **精读**：[octopus-plus-tos2021.md](../octopus-plus-tos2021/deep-read.md)
- **目标硬件**：Intel Optane DCPMM + 100 Gbps EDR InfiniBand（会议版在 DRAM 上用共享内存模拟 PM，56 Gbps FDR）

### 核心设计

- **紧耦合 NVM 与 RDMA**：每台服务器 NVM 的数据区用 `ibv_reg_mr` 注册，合起来构成**共享持久内存池**；不堆叠本地文件系统，一次远程 IO 的拷贝从 GlusterFS 的 7 次降到 4 次。元数据区保持私有，只经 RPC 访问。
- **数据路径**：client-active 模式——客户端先经 RPC 拿到数据地址，再用单边 RDMA READ/WRITE 直接读写服务端 PM，用一次额外往返把数据搬运从服务器 CPU 转给客户端。每文件读写锁由服务器用 CPU CAS 加锁、客户端用 RDMA CAS 解锁。
- **元数据路径**：自识别 RPC——用 `write_with_imm`（单边写 + 消耗一个接收请求产生通知），立即数携带客户端 `node_id` 与接收缓冲区偏移，服务器无需扫描缓冲区；跨服务器操作用 collect-dispatch 事务：协调者收集读写集后只在本地记 redo 日志，再用 RDMA write 分发写集、RDMA CAS 远程解锁，参与者不记日志。
- **目录组织（期刊版新增）**：全部目录集中在一台目录元数据服务器（DMS）上本地解析，文件按 `hash(父目录 ID, 文件名)` 分布到数据服务器；会议版是目录和文件全哈希，N 层路径要 N 次 RPC。每个文件的数据不跨服务器，用 NVM 上的跳表索引。
- **复制与一致性（期刊版新增）**：元数据用操作日志复制（在本地日志阶段同步 RDMA 写到备份，备份异步回放）；数据由客户端写所有副本。DDIO 下 RDMA 写只到远端 LLC，因此每次数据写后追加一次 RPC 让服务器 flush；数据 COW + 元数据事务保证故障原子性。

### 关键实验结果

- 对比对象只有 memGlusterFS（EXT4-DAX + RDMA）和 NVFS（NVM/RDMA 优化的 HDFS）。
- Mkdir 软件延迟 6.3 µs（memGlusterFS 363 µs）；单服务器读/写 11.9 / 5.7 GB/s（NVM 带宽的 59% / 90%）；6 台服务器聚合读约 63.5 GB/s、写约 29.5 GB/s。
- 元数据：6 台服务器时 Stat 约 190 万、Mknod 约 140 万 ops/s，但 Mkdir 只有约 5.5 万 ops/s 且不随服务器数扩展；元数据延迟 42～103 µs，比对手低一个数量级以上。
- 自识别 RPC 在 16 B 时 4.1 Mops/s，高于 eRPC、LITE、DaRPC（均关闭批处理）。
- 论文多处"两个数量级"在图上只有约 30～60 倍，详见精读文档 §8。

### 局限

- 所有目录在单台 DMS 上，目录操作不扩展；单个文件不跨服务器，带宽和容量受限于一台服务器。
- 分发阶段与日志复制的单边写如何远程持久、客户端崩溃后锁如何释放、故障检测与成员管理都没有说明；未评估故障切换。
- 期刊版删去了会议版中的 Crail 对比和 collect-dispatch 对比 2PC 的消融实验。
- Optane 停产影响复现。

### 设计启示

- "大 IO 单边 RDMA 直达、元数据小 RPC"的路径分化可直接借鉴：存储节点的大块追加/读取走 RDMA 单边或 RDMA-based RPC 零拷贝，元数据操作保持小消息 RPC。
- client-active 负载转移思想与"客户端直连存储节点、控制面不在 IO 路径"的分离式架构原则一致，可进一步把 EC 编码、CRC 计算放在客户端。
- 单边写落在 DDIO 的 LLC 里而非持久介质，这个问题在换成 NVMe 或 CXL 内存后依然存在，远程持久性需要显式的 flush 或提交协议。

---

## 4. LineFS: Efficient SmartNIC Offload of a Distributed File System with Pipeline Parallelism

- **会议**：SOSP 2021，**Best Paper Award**
- **作者/机构**：Jongyul Kim（KAIST）、Insu Jang（Univ. of Michigan）、Waleed Reda（KTH / UCLouvain）、Jaeseong Im（KAIST）、Marco Canini（KAUST）、Dejan Kostić（KTH）、Youngjin Kwon（KAIST）、Simon Peter（UT Austin）、Emmett Witchel（UT Austin / Katana Graph）
- **链接**：https://www.cs.utexas.edu/~witchel/pubs/kim21sosp-linefs.pdf ；代码：https://github.com/casys-kaist/LineFS
- **精读**：[linefs-sosp2021.md](../linefs-sosp2021/deep-read.md)
- **目标硬件**：第一代 Mellanox BlueField SmartNIC（MBF1M332A，16 核 ARM A72 @ 800 MHz，2×25GbE）+ 客户端本地 Optane PM（基于 Assise 改造）

### 核心设计

- 动机：Assise 类 client-local PM DFS 的日志发布与建索引、复制、远程请求、一致性协调等后台任务消耗主机 CPU 并与应用争抢（100GbE、8 进程时 Assise 占 5.09 核，Ceph 占 2.11 核），造成性能干扰。
- **offload 划分（先持久后发布）**：主机侧 LibFS 拦截 POSIX 调用，把数据和元数据写进私有 PM 日志即完成持久化，读路径也全在主机；SmartNIC 上的 NICFS 在后台做校验、发布调度、链式复制、租约仲裁和可选压缩。发布的实际拷贝由主机内核工作线程用 I/OAT DMA 完成。主机 OS 崩溃时，作为**副本**的节点可由 NICFS 经 PCIe 继续发布和复制（崩溃主机不能继续当 primary）。
- **流水线并行**是核心技术：直接卸载 Assise 的 SharedFS 吞吐下降超过 30 倍。LineFS 以 4 MB chunk 为单位，发布流水线为取回 → 校验 → 发布 → 确认，复制流水线为取回 → 校验 →（可选压缩）→ 传输 → 确认，两者共享前两级；按日志顺序提交，保证线性一致与前缀崩溃一致。NICFS 用单边 RDMA 经 PCIe 读主机 PM 日志；内核工作线程等 DMA 完成用中断而非轮询（轮询对共存应用干扰更大）。
- 主机与 NIC 分工遵循"数据路径延迟敏感部分留在主机 PM，吞吐型后台移到 NIC"。

### 关键实验结果

- 对比 Assise（3 节点，副本主机被 CPU 密集作业占满时）：写吞吐高 33%，`fsync` 写 99.9 分位延迟低 41 倍，Fileserver 吞吐高 79%；LevelDB 顺序插入"延迟好 80%"（论文口径是 Assise 为 LineFS 的 1.8 倍，即延迟约降 45%）。副本空闲时吞吐只比后台复制版 Assise 高 4%，同步写平均延迟 149 µs，约为 Assise 76 µs 的 2 倍；Varmail 慢 21%。压缩可省 72% 复制带宽。

### 局限

- 依赖 PM（停产）与客户端本地模型；只在第一代 BlueField、25GbE、3 节点上验证；发布仍需主机内核线程，残余干扰约 23%；SmartNIC 本身是单点（NICFS 故障时本机文件系统不可用，故障切换未实现）；流水线划分是手工设计，chunk 大小等参数无敏感性分析；引言与评估部分数字不一致（详见精读）。

### 设计启示

- 存储节点的后台任务（EC 编码、compaction、修复扫描、CRC、压缩）天然适合 DPU offload；即使不用 DPU，"把后台任务与前台 IO 隔离到不同核组 + 流水线化"也是可落地的软件结构。
- "NIC 侧保留最小服务能力以提升故障期可用性"对优雅降级设计（主机 hang 但盘可读）有参考价值。

---

## 5. DPFS: DPU-Powered File System Virtualization

- **会议**：SYSTOR 2023（ACM International Conference on Systems and Storage）
- **作者/机构**：Peter-Jan Gootzen（IBM Research Zurich / VU Amsterdam）、Jonas Pfefferle、Radu Stoica（IBM Research）、Animesh Trivedi（VU Amsterdam）
- **链接**：https://dl.acm.org/doi/10.1145/3579370.3594769 ；代码 https://github.com/IBM/DPFS ；逐节精读：[dpfs-systor2023.md](../dpfs-systor2023/deep-read.md)
- **目标硬件**：NVIDIA BlueField-2 DPU，virtio-fs 硬件模拟能力

### 核心设计

- 主张云场景下**文件系统客户端与后端实现解耦**：主机（租户）只看到标准 virtio-fs 设备，完整的文件系统客户端运行在 DPU 的 ARM 核上，由云厂商管理与优化。
- **数据路径**：主机 VFS → 轻量 FUSE 层生成 FUSE 请求 → virtio queue 经 PCIe → DPU 上的 DPFS 框架（DPFS-HAL 轮询 + DPFS-FUSE 类 libfuse 异步 API）解析 FUSE 请求 → 可插拔后端（论文实现了 null、NFS（libnfs + XLIO）、RAMCloud KV 三个）访问远端存储。基于 SR-IOV 的多租户在论文中仍是进行中的工作。
- 主机侧零配置、零软件修改（Linux 自带 virtio-fs 驱动即可），裸金属/VM 统一接入；后端可针对 workload/硬件做厂商侧优化。

### 关键实验结果

- 每 IO 的主机内核态 CPU 周期降为 1/4.4（CPU 周期从主机转移到 DPU，DPU 侧未计入）；对比主机内核 NFS 客户端：I/O 深度 ≥4 时吞吐高 12%–32%，深度 ≤3 时低 11%–21%；4 KiB 读延迟 91.5 µs（其中 DPU 框架开销 38.6 µs、DPU 上用户态 NFS 52.9 µs）vs 主机 NFS 71.2 µs。

### 局限

- DPU ARM 核性能有限，元数据密集 workload 受制于 DPU 侧处理能力；依赖 BlueField 的 virtio-fs emulation SDK（闭源组件）；FUSE 协议语义成为能力上限。

### 设计启示

- 对于"原生 SDK 之上封装 FUSE 接入层"的常见客户端路线，DPFS 展示了第二条路：**把客户端 SDK 整体跑在 DPU 上，主机以 virtio-fs 消费**，对不可改造的租户（VM、裸金属）尤其有价值，且客户端缓存/连接池由运营方统一管理。
- 若走此路线，SDK 需为 ARM + 低单核性能环境优化（无锁、批处理、少拷贝），并保持 FUSE 请求粒度与系统内部数据定位模型的高效映射。

---

## 6. Fisc: A Large-scale Cloud-native-oriented File System

- **会议**：FAST 2023
- **作者/机构**：Qiang Li 等，阿里巴巴集团（联合复旦大学、南京大学、厦门大学等）；盘古（Pangu）存储体系之上的云原生文件系统
- **链接**：https://www.usenix.org/conference/fast23/presentation/li-qiang-fisc ；PDF https://www.usenix.org/system/files/fast23-li-qiang.pdf ；逐节精读：[fisc-fast2023.md](../fisc-fast2023/deep-read.md)
- **目标硬件**：神龙（X-Dragon）DPU（含 FPGA，承载 virtio-Fisc 设备）+ Luna/Solar 高性能网络栈 + 盘古 NVMe SSD 存储集群

### 核心设计

- 面向容器化云原生场景：单机可超过 1000 个容器（约为 VM 的 10 倍），传统重客户端（每客户端独占 CPU/内存/网络连接）无法复用资源。
- **轻量客户端**：容器内客户端只剩 RPC 桩（暴露盘古的只追加文件接口，经 JNI 兼容 HDFS，不是 POSIX）；两层资源聚合：网络栈与认证授权聚合到计算服务器 DPU 上的 Fisc agent，存储协议（副本、纠删码、故障处理）聚合到存储节点上的 Fisc proxy。
- **存储感知分布式网关**（storage-aware distributed gateway，SaDGW）：不是独立网关集群，而是由计算侧 DPU 上的 agent、存储节点上的 proxy 和 proxy master 组成，agent 与 proxy 直连；agent 维护文件粒度路由表，据此做重试 / 拉黑 / 重新打开等故障处理、按预测 chunk 位置做就近读（同机共享内存，消除两倍读放大），并按文件粒度做负载均衡。
- **DPU offload**：virtio-Fisc 设备在 DPU 中 offload 网络栈与安全检查（存储协议不在 DPU，而在存储侧 proxy），提供从用户虚拟域（容器）到云厂商物理域文件系统的安全高效直通（passthrough）；FPGA 缓存路由表形成快路径；DPU 资源稀缺，故采用 20 位 IP 压缩（每文件不超过 1 KB，1 GB 内存容纳 100 万文件）、读请求不拆分、位置提示交给客户端保管等设计。

### 关键实验结果

- 生产部署三年，服务阿里巴巴 300 万+ CPU 核上的应用；轻客户端 CPU、内存比传统客户端少 69%、20%（1.75 GB/s 固定速率写入）；延迟比网关负载均衡方案低 61%–76%，P999 低 92%；生产在线搜索平均写延迟约 500 µs；故障恢复从秒级降到 100 ms 级。

### 局限

- 深度绑定阿里自研 DPU 与盘古基础设施，学术复现不可行；相比重客户端直连，写路径多了 proxy 一跳（读路径用就近读 + 共享内存消除）；评估未给出 DPU 与 proxy 侧的资源消耗。

### 设计启示

- **"轻客户端 + 存储感知的分布式接入层"是支撑容器高密度接入的现成蓝图**——SDK 保持直连存储节点的高性能路径，同时提供经 agent / proxy 的轻量路径供海量小租户复用连接，并在接入层按文件语义做路由与故障处理。
- virtio 设备抽象 + 物理域/虚拟域分离的安全模型，是支持多租户云环境时数据访问凭证越权防护的自然延伸。

---

## 7. SingularFS: A Billion-Scale Distributed File System Using a Single Metadata Server

- **会议**：USENIX ATC 2023
- **作者/机构**：Hao Guo、Youyou Lu、Wenhao Lv、Xiaojian Liao、Shaoxun Zeng、Jiwu Shu（清华大学）
- **链接**：https://www.usenix.org/conference/atc23/presentation/guo ；逐节精读：[singularfs-atc2023.md](../singularfs-atc2023/deep-read.md)
- **目标硬件**：Intel Optane PMem（元数据持久化）+ RDMA

### 核心设计

- 命题：借助新硬件把**单元数据服务器**的性能推到极致（数百万 ops/s、十亿级文件），从而让绝大多数集群不再需要复杂的分布式元数据。
- 元数据全部存放于单服务器的 PM（NVMM）上；核心技术：
  - **无日志元数据操作**：不依赖 PM 的原子写，而是利用 KV 后端的单对象原子性 + 父目录时间戳与子 inode btime/dtime 的单调不变式，按固定顺序完成 create/delete/mkdir/rmdir，崩溃后在访问时惰性修复；只有 rename 保留日志。
  - **分层并发控制**：写者用每 inode 读写锁；只推进父目录 ctime/mtime 的"更新者"之间用 16 字节 `cmpxchg16b` 无锁取 max；读者以 ctime 为版本号乐观校验，避免共享目录锁竞争。
  - **混合 inode 分区**：按"目录时间戳 + 子项"分组到 NUMA 节点保证局部性，NUMA 内再哈希到多个 P-Masstree 索引缓解锁竞争。
  - RDMA 网络路径压低单次操作延迟。

### 关键实验结果

- 单台元数据服务器 create/stat 达 8.36M/18.80M ops/s；每 NUMA 节点容纳 17.5 亿文件且吞吐稳定；私有目录 create 为 InfiniFS 的 22.49×、file stat 为 CephFS 的 7.54×（每 NUMA 比较）。

### 局限

- 单服务器容量/吞吐终有上限（论文自身定位）；PM 停产后"十亿文件放单机字节寻址介质"的前提削弱；对目标规模远超十亿文件的系统，单 MDS 路线不适用，但其技术可用于加速单个分片。

### 设计启示

- 对采用分片 + 多 Raft 组元数据的系统，SingularFS 的价值在于**把每个分片/每台元数据服务器的单机性能做深**：无日志原子元数据更新、目录热点的原子指令化、层级化并发控制，都可以在 RocksDB/自研引擎之上或之下借鉴，减少分片（Raft 组）数量需求。
- 也提示一个架构问题：若单分片性能足够高，分片分裂阈值可以大幅提高，降低路由表规模与迁移频率。

---

## 8. DAOS：面向 SCM/NVMe 的用户态 scale-out 存储栈（及其"后 PM 时代"演进）

- **论文 1**：Z. Liang, J. Lombardi, M. Chaarawi, M. Hennecke, "DAOS: A Scale-Out High Performance Storage Stack for Storage Class Memory", SCFA 2020（Supercomputing Frontiers Asia），LNCS 12082, pp. 40-54
- **论文 2**：M. Hennecke 等, "DAOS Beyond Persistent Memory: Architecture and Initial Performance Results", ISC High Performance 2023 Workshops（Springer LNCS）
- **机构**：论文 1 作者来自 Intel 与 Lenovo（Hennecke）；项目现由社区主导（Linux Foundation 旗下 DAOS Foundation）
- **链接**：https://doi.org/10.1007/978-3-030-48842-0_3 ；https://link.springer.com/chapter/10.1007/978-3-031-40843-4_26 ；https://docs.daos.io
- **精读**：论文 1 见 [daos-scfa2020.md](../daos-scfa2020/deep-read.md)
- **目标硬件**：Intel Optane PMem（元数据+小 IO）+ NVMe SSD（大 IO）+ libfabric（Omni-Path/InfiniBand，也可用 TCP）；2023 版转向纯 NVMe

### 核心设计

- 完全用户态、绕过内核的对象存储栈（严格说是对象存储 + 其上的 POSIX 文件系统层 libdfs/dfuse，在 HPC 语境下作为并行文件系统使用）。
- **介质分工**：全部内部元数据、key 索引与延迟敏感的小 IO 直接落 PMem（PMDK，字节寻址 load/store，作为一等存储介质而非缓存）；大块 IO 经 SPDK 落 NVMe SSD，SSD 写完成后在 PMem 中建索引。多版本数据模型使小写/不对齐写无需读-改-写。
- 服务端每个请求一个 Argobots 用户级线程，网络（Mercury/libfabric）与 SPDK 都用轮询推进；对象 ID 编码副本/EC 策略、算法放置，客户端直连所有 engine，副本与 EC 写都由各参与者 RDMA 拉客户端缓冲区。（"每个 engine 独占核/盘/网口"的部署方式来自 DAOS 文档，SCFA'20 论文未描述。）
- **"Beyond PM"（2023）**：Optane 停产后推出 Metadata-on-SSD 架构——元数据结构改为 DRAM 常驻 + WAL 落 NVMe + checkpoint，模拟 PM 的低延迟持久化语义。这是"PM 设计如何退化回 SSD"的教科书案例。

### 关键实验结果

- SCFA'20 论文只有 IO500 SC19 结果（DAOS 0.6，8 台存储节点、每台 12 条 Optane DCPMM，未提 NVMe）：10 节点挑战榜总排名第 1、带宽分第 1（easy 带宽低于 Lustre/SuperPOD，优势来自 hard 负载），元数据分约为第二名 3 倍；全榜第 2，仅 26 个客户端节点。论文没有不同 IO 尺寸扫描、延迟或故障实验。
- 论文之外：此后 IO500 多期位居前列；Aurora 超算（Exascale）的存储底座。

### 局限

- 架构为 Optane 设计，Metadata-on-SSD 属"移植适配"，WAL+checkpoint 引入了 PM 时代不存在的写放大与恢复复杂度；POSIX 层是对象模型上的适配层，语义/兼容性弱于原生内核文件系统；部署复杂。

### 设计启示

- **按 IO 尺寸/类型分介质**是通用原则：元数据服务的复制日志与热点元数据可走"电容 DRAM/低延迟 SSD WAL + checkpoint"（正是 DAOS Beyond-PM 的结构）；存储节点大块追加写走普通 NVMe 的顺序带宽。
- 用户态 IO 栈（SPDK）+ 用户级线程轮询的 shared-nothing 引擎是存储节点达成 TB/s 级聚合带宽的成熟路线；SCFA'20 论文本身只在 8 台存储节点上验证，大规模可运维性来自 Aurora 等后续生产部署。

---

## 9. Famfs：面向 CXL 分列共享内存的 fs-dax 文件系统

- **发表形态**：Linux 内核 RFC 补丁系列（2024 年 2 月起，LWN 多次报道）+ **FAST 2025 poster/演讲** + LSFMM 2024/2025、SNIA SDC、MSST 2025 等报告；**无长篇同行评审论文**（此点为其现状，非缺陷标注）
- **作者/机构**：John Groves 等（Micron）
- **链接**：https://lwn.net/Articles/963406/ ；https://github.com/cxl-micron-reskit/famfs ；FAST'25 页面 https://www.usenix.org/conference/fast25
- **目标硬件**：CXL 2.0+ 共享 fabric-attached memory（多主机经 CXL switch 共享同一内存池）；设计上不绑定 CXL，任何可多主机映射的共享内存均可

### 核心设计

- 场景：多台主机对同一个 TB 级共享内存池做零拷贝数据共享（如特征表、KV cache、列式数据集），应用无需修改，用 mmap/read 直访。
- **数据路径**：fs-dax 接口——文件即共享内存中的 extent 列表，open/mmap 后 load/store 直访，**完全没有网络与 IO 栈**；这是所有 DFS 中数据路径最短的形态。
- **元数据路径**：刻意极简——由单一 Master 节点创建/分配文件（append-only 的元数据日志写在共享内存里），其他主机以只读方式挂载并重放元数据日志；不支持一般性的多写者 POSIX 语义（回避了 CXL 上尚无成熟跨主机缓存一致性协议的难题）。
- 2025 年起转向 FUSE 实现（fuse/famfs 融合，配合内核 dax iomap 支持）以求合入主线。

### 关键实验结果

- 公开材料以功能演示与微基准为主（多主机共享挂载、对比 NFS 的数量级带宽优势属预期结论）；缺少同行评审的系统性评测（待确认：正式论文是否在撰写中）。

### 局限

- 多主机共享 CXL 内存硬件（CXL switch + MHSLD）2026 年仍处早期，多数验证在模拟/单机环境；单 Master、只读从节点的模型远弱于通用 DFS；跨主机缓存一致性依赖软件约定（写者 flush、读者失效）。

### 设计启示

- 短期非竞品，长期是信号：**当 CXL 共享内存池成熟，"热数据层"可能不再经过网络**。冷热分层设计可预留"CXL 共享内存"介质类型的抽象位。
- famfs 的"append-only 元数据日志 + 从节点重放"与追加写存储的理念同构，是极小信任面下做共享的一个可借鉴模式。

---

## 10. 3FS（Fire-Flyer File System）：AI 时代的 RDMA + NVMe 分布式文件系统

- **发表形态**：DeepSeek 2025 年 2 月开源（github.com/deepseek-ai/3FS）+ 设计文档/技术报告；其集群背景见 arXiv:2408.14158 "Fire-Flyer AI-HPC"。本节依据早期开源材料，纠删码和推理缓存的后续设计见[3FS 独立系统论文精读](../3fs-fast2027/deep-read.md)。
- **机构**：DeepSeek（深度求索）
- **链接**：https://github.com/deepseek-ai/3FS ；逐节精读：[3fs-fireflyer-sc2024.md](../3fs-fireflyer-sc2024/deep-read.md)
- **目标硬件**：大规模 NVMe SSD 池（180 存储节点、数千 SSD）+ 200/400G InfiniBand RDMA

### 核心设计

- 面向 AI 训练/推理 IO 特征（海量并发随机读、checkpoint 大写、KVCache）：
  - **分离式架构**：cluster manager + 元数据服务（无状态，元数据存 FoundationDB 事务型 KV）+ 存储服务（chunk 引擎）+ 客户端（FUSE 及原生 API）。
  - **数据路径**：RDMA 优先、零拷贝、kernel bypass；链式复制 CRAQ（Chain Replication with Apportioned Queries）提供强一致读写分流——写走链头到链尾，读可打到任意副本。
  - **不依赖读缓存**：README 称支持跨计算节点随机访问训练样本，免去预取或打乱数据集；数据路径以 USRBIO 零拷贝直读和全副本读分摊带宽为主（"放弃读缓存"并非论文或设计说明的原话）。
- FUSE 之外提供绕过 FUSE 瓶颈的原生客户端 API（USRBIO）。

### 关键实验结果（官方报告）

- 180 节点集群聚合读吞吐 6.6 TiB/s（带训练背景流量；SC'24 论文另称实测 8 TB/s，条件未说明）；GraySort 110.5 TiB / 30 分钟（3.66 TiB/min）；KVCache 读峰值 40+ GiB/s。

### 局限

- 非同行评审，数字为厂商自报；元数据依赖 FoundationDB 的事务吞吐上限；CRAQ 在写热点下链尾延迟放大；POSIX 语义裁剪（面向 AI 场景取舍）。

### 设计启示

- 3FS 是分离式架构最直接的开源对标物。一个值得研究的分岔：用"通用事务 KV（FoundationDB）承载元数据"换开发速度，还是用"自研分片 multi-raft 元数据"换极限规模与可控性——3FS 的实践检验了前者在数千客户端下的可行性边界。
- CRAQ 的"任意副本可读"与追加写、密封后只读的数据布局互补：密封后的数据天然任意副本可读，仍在写入中的数据可借鉴 CRAQ 读分流。
- 3FS 不靠缓存、而靠全副本读与 RDMA 直读拿带宽，提醒设计者：缓存策略应按 workload 画像可配置，而非固定设计。

---

## 11. 其他相关工作（简述）

- **DPC: DPU-accelerated High-Performance File System Client**（ICPP 2024，Best Paper 提名；Kan Zhong 等，重庆大学/相关团队与厂商合作）：把分布式文件系统客户端卸载到 DPU，主机经共享内存环与 DPU 协作，兼顾吞吐与主机 CPU 释放。DPFS 路线的延续，验证了国产化场景下 DPU 客户端 offload 的可行性。链接：https://dl.acm.org/doi/10.1145/3673038.3673123
- **SwitchFS: Asynchronous Metadata Updates for Distributed Filesystems with In-Network Coordination**（EuroSys 2026；Jingwei Xu、Mingkai Dong、Haibo Chen 等，上海交大 IPADS）：用可编程交换机（属广义"新硬件"）在网内跟踪目录状态，实现异步元数据更新——操作提前返回、目录更新推迟到读取时结算，同时隐藏延迟并摊薄开销。对元数据服务的目录热点（大目录并发 create）是一条激进但有启发的思路。链接：https://dl.acm.org/doi/10.1145/3767295.3769349 ；arXiv:2410.08618（前身名 AsyncFS）
- **HiDPU**（FAST 2025）：面向分列式（disaggregated）存储的 DPU 侧混合索引方案，非完整文件系统，但代表 DPU 内存受限环境下索引结构的设计功力（细节待确认）。
- **DPC: A Distributed Page Cache over CXL**（arXiv 2026，preprint，待确认录用情况）：基于 CXL 共享内存构建跨主机分布式 page cache，对比 VirtioFS/NFS/JuiceFS——CXL 与文件访问栈结合的早期学术信号。
- **TeRM: Extending RDMA-Attached Memory with SSD**（FAST 2024，清华）：非文件系统，但其"RDMA 可注册内存扩展到 SSD"的机制对 RDMA DFS 的内存管理有支撑意义。
- **VAST Data**：NVMe-oF + SCM 写缓冲的 DASE 商业架构，**无同行评审论文**（仅白皮书），按任务要求在此标注。
- **排除说明**：FUSEE（FAST'23）、ROLEX（FAST'23）、Sherman（SIGMOD'22）等为 disaggregated-memory **KV 存储**而非文件系统，不在本调研范围。

### 11.1 OASIS

[OASIS: Object-Based Analytics Storage for Multi-Layer SQL Offloading in Scientific Tabular Workloads](https://sc26.supercomputing.org/proceedings/papers/paper_pages/pap806.html)，Soon Hwang 等，SC 2026。

过滤等操作能尽早缩小数据量，跨分区的计算则需要汇总多处结果。OASIS 的 SODA 算法为查询选择分割点，并接入 Spark。评估对象存储的计算下推时，除了统计客户端收到的字节数，还要测量存储内部各层交换的中间结果。

### 11.2 DNoF

[DNoF: Rearchitecting the Collaborative I/O Processing Stack Between CPU and DPU for NVMe Over Fabrics](https://sc26.supercomputing.org/proceedings/papers/paper_pages/pap182.html)，Wenhao Gu 等，SC 2026。

只由 DPU 处理远程 NVMe 请求时，计算能力和链路带宽可能无法同时用足。DNoF 探索两侧协作处理 I/O。对比实验应保留纯 DPU 路径，并在相同负载下记录主机 CPU 消耗，才能判断吞吐增益需要多少额外算力。

### 11.3 SuperSSD

[SuperSSD: Rethinking JBOF to Break the Cost-Performance Trade-Off in All-Flash Storage](https://sc26.supercomputing.org/proceedings/papers/paper_pages/pap447.html)，Wenhua Wang 等，SC 2026。

SuperSSD 把部分原本由每块 SSD 各自承担的优化和可靠性工作集中到盘柜，用 FPGA 实现网络与存储共用的数据路径。比较方案时，成本核算要覆盖盘柜控制器和盘内硬件，可靠性评估也要考虑共享控制器的故障影响。

### 11.4 CONVA

[SmartNIC-Accelerated Object Access for Distributed NVMe Storage](https://arxiv.org/abs/2612.14951)，Nehal Baganal Krishna 等，2026 年 12 月 9 日公开于 arXiv（预印本）。

CONVA 在 FPGA SmartNIC 上分别实现对象管理、请求调度和 NVMe 命令执行。请求可由本地 SSD 服务，也可转发到目标节点。与 DNoF 合读时，先区分请求的粒度。DNoF 讨论远程块 I/O 的处理分工，CONVA 还把对象到设备操作的映射移到了网卡。

---

## 12. 汇总表

| 论文 | 会议/年份 | 目标硬件 | 核心思路 | 现实可用性 |
|---|---|---|---|---|
| Assise | OSDI 2020 | 客户端本地 PM + RDMA | 客户端 PM 作线性一致可恢复缓存，操作粒度一致性，链式复制，亚秒 failover | Optane 停产，思想可迁移至低延迟 SSD/电容 DRAM；代码开源 |
| Octopus+ | ACM TOS 2021 | PM + RDMA | FS 镜像即共享持久内存池，服务端零软件拷贝；client-active 单边 RDMA 数据 IO，自识别 RPC + collect-dispatch 事务，目录集中到 DMS | Optane 停产；RDMA 路径设计仍是范式级参考 |
| LineFS | SOSP 2021（Best Paper） | BlueField SmartNIC + PM | DFS 分解为 stage，流水线并行 offload 后台任务到 wimpy ARM 核，消除主机干扰 | BlueField 可得，PM 依赖是障碍；流水线 offload 方法论通用 |
| DPFS | SYSTOR 2023 | BlueField-2 DPU | virtio-fs 把 FS 客户端整体虚拟化到 DPU，主机零修改，后端可插拔 | 硬件在售、代码开源（IBM/DPFS），工程可复现性最好之一 |
| Fisc | FAST 2023 | 自研 DPU + RDMA | 轻客户端（DPU agent + 存储侧 proxy 两层聚合）+ 存储感知分布式网关 + virtio-Fisc DPU 直通，云原生高密度接入 | 深度绑定阿里基础设施，不可复现；架构模式可借鉴 |
| SingularFS | ATC 2023 | PM + RDMA | 单元数据服务器极限优化：无日志原子元数据操作、分层并发控制 | Optane 停产削弱前提；单机元数据优化技术可移植 |
| DAOS | SCFA 2020 / ISC 2023 Workshop | PM + NVMe（后转纯 NVMe）+ RDMA | 用户态 shared-nothing 栈，按 IO 尺寸分介质；后 PM 时代 Metadata-on-SSD | 开源、生产级（Aurora/IO500），社区活跃，可用性最高 |
| Famfs | 内核补丁 + FAST 2025 poster | CXL 共享内存 | 多主机共享挂载的 fs-dax FS，单 Master + append-only 元数据日志 | 硬件（CXL switch 共享内存）未普及；代码开源，属前瞻布局 |
| 3FS | 开源技术报告 2025（非评审） | NVMe 池 + RDMA | FoundationDB 元数据 + CRAQ 链复制 + USRBIO 零拷贝直读，AI workload 特化 | 开源可部署，工业验证充分；数字为自报 |
| DPC（客户端） | ICPP 2024 | DPU | DFS 客户端卸载至 DPU | 论文级原型 |
| SwitchFS | EuroSys 2026 | 可编程交换机 | 网内协调的异步元数据更新（精读：[switchfs-eurosys2026.md](../switchfs-eurosys2026/deep-read.md)） | 依赖 P4 交换机，交换机单点故障，原型阶段 |
| VAST Data | 无论文（白皮书） | NVMe-oF + SCM | DASE 分列共享架构 | 商业闭源，标注：无同行评审论文 |
| OASIS | SC 2026 | 对象存储 | 在对象存储的多个处理层间选择 SQL 执行边界，减少中间数据搬运 | Spark 集成 |
| DNoF | SC 2026 | DPU / NVMe-oF | 在 CPU 和 DPU 之间分配远程 NVMe-oF 请求处理工作 | 实验系统 |
| SuperSSD | SC 2026 | FPGA / JBOF | 在全闪存盘柜中统一网络协议转换和存储处理，减少重复搬运 | FPGA 原型 |
| CONVA | arXiv 2026（预印本） | SmartNIC / NVMe | SmartNIC 将对象请求直接转换成 NVMe 命令，并支持跨节点转发 | FPGA 原型 |

---

## 13. 总体结论

1. **PM 一代论文（Assise/Octopus+/LineFS/SingularFS）的硬件已死、软件遗产仍活**：操作粒度一致性、无日志原子元数据更新、客户端持久写缓冲，应以"低延迟 NVMe + 电容 DRAM"为替身吸收进元数据服务与 SDK 设计，不应直接押注 PM。
2. **RDMA 是当下确定性最高的投入**：大 IO 单边直达存储节点、小消息 RPC 元数据路径、客户端承担编码计算（client-active），三者与"客户端直连存储节点、控制面不在 IO 路径"的分离式架构零冲突，收益已被 Octopus+/DAOS/3FS 反复验证。
3. **DPU 有两条渐进路线**：先做 LineFS 式后台任务隔离（纯软件即可开工），再评估 DPFS/Fisc 式 virtio-fs 客户端 offload（面向多租户云形态）。
4. **CXL 关注但不押注**：为存储介质层预留"共享内存介质"抽象；跟踪 famfs 与 CXL 3.x 硬件进展即可。
5. **3FS 是最值得逐行对读的开源系统**：其 FoundationDB 元数据与 CRAQ 复制的取舍，恰好是"自研 multi-raft 元数据 + 追加写数据布局"路线的对照实验。
