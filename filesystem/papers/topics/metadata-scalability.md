# 分布式文件系统元数据扩展性与性能：论文调研（2020 年以后）

> 调研日期：2026-08-15
>
> 范围说明：本文调研 2020 年（含）之后发表于系统领域主要会议（FAST / OSDI / SOSP / ATC / EuroSys / ASPLOS / NSDI / SoCC 等）的、聚焦分布式文件系统（Distributed File System, DFS）元数据（metadata）扩展性与性能的学术论文。所有论文均通过 Web 搜索逐篇核实其真实存在、发表会议与年份；不确定之处显式标注"待确认"。调研目的：为分布式文件系统元数据服务的设计提供参考。

---

## 1. 问题综述：DFS 元数据面临的共性挑战

现代数据中心的 DFS 需要管理百亿甚至千亿级文件。多篇论文（InfiniFS、CFS、Mantle 等）的动机部分指出，元数据操作可占全部文件系统操作的约 50%–80%，元数据服务（Metadata Service, MDS）位于几乎所有请求的关键路径上，是 DFS 整体扩展性的第一瓶颈。共性挑战可归纳为五类：

### 1.1 Namespace 分区（partitioning）

层级目录树天然带有父子依赖，任何分区方式都在两个目标间权衡：

- **局部性（locality）**：子树分区（subtree partitioning，如 CephFS 动态子树）保留目录局部性，`readdir`、同目录操作代价低，但易负载倾斜；
- **负载均衡（load balancing）**：hash 分区（如 Tectonic 按 directory/file ID hash）均衡负载，但破坏局部性，路径解析与 `readdir` 需要跨分片多次交互。

2020 年后的主流思路是**解耦（decoupling）**：把 inode 元数据拆成不同职责的部分（access metadata / content metadata、attributes / namespace hierarchy、目录语义 / 索引结构），对不同部分采用不同的分区与索引策略（InfiniFS、CFS、Mantle、HMFS）。

### 1.2 路径解析（path resolution / lookup）

POSIX 语义要求逐级检查路径上每一级目录的存在性与权限。在分布式分区下，一次 `open("/a/b/c/f")` 可能触发 N 次跨网络 lookup（N 为路径深度）。优化方向：

- 客户端路径/目录项缓存（IndexFS 谱系；一致性维护是代价）；
- 推测式并行解析（InfiniFS 的 speculative path resolution）；
- 服务端解析 + namespace 复制到所有元数据节点（FalconFS 的 lazy namespace replication）；
- 单 RPC lookup 的专用索引节点（Mantle 的 IndexNode）；
- 网内（in-network）缓存/协调（Fletch/FMCache、SwitchFS，见后）。

### 1.3 rename 与跨目录原子性

`rename` 是元数据设计的"试金石"：跨目录 rename 涉及两个（可能位于不同分片的）目录项，且目录 rename 还要防止环（loop，即把祖先目录移入其后代）。分布式事务（2PC）可以解决，但代价高且与热点耦合。各论文的做法差异很大：同目录文件 rename 走单分片快路径、其余交给独立 Renamer（CFS）、把环检测 offload 到集中组件（Mantle 的 IndexNode）、依赖底层事务 KV/DB（Tectonic、FileScale、HopsFS 谱系）、或干脆用单元数据服务器回避分布式事务（SingularFS）。

### 1.4 热点（hotspot）

近根目录（near-root）的目录元数据被几乎所有路径解析访问；训练类负载会对单个目录产生高并发 create/stat。缓解手段：客户端乐观缓存 + 版本失效（InfiniFS）、目录项 delta/out-of-place 更新减少锁冲突（Mantle、CFS 的 delta apply）、层级并发控制与原子指令更新目录时间戳（SingularFS）、异步化目录更新（SwitchFS）。

### 1.5 扩容与弹性（scaling & elasticity）

负载具有潮汐性。静态分区在扩缩容时需要迁移元数据并中断服务；λFS 用 serverless 函数把 MDS 做成按需弹性；FileScale 用三层缓存 + 分布式数据库使小规模时性能接近单机、大规模时线性扩展。此外，元数据持久化的 I/O 效率（一次操作写多少次 SSD/PM）也成为新焦点（MesaFS）。

### 1.6 挑战与论文的对应关系

| 挑战 | 代表性论文（本文覆盖） |
|---|---|
| namespace 分区（局部性 vs 均衡） | Tectonic、InfiniFS、CFS、FalconFS |
| 路径解析延迟 | InfiniFS、Mantle、FalconFS、Fletch/FMCache |
| rename / 跨目录原子性 | CFS、Mantle、Tectonic（取舍）、FileScale |
| 目录热点 / 争用 | InfiniFS、SingularFS、Mantle、SwitchFS |
| 弹性扩缩容 | λFS、FileScale、Tectonic |
| 持久化 I/O 效率 / 存储引擎 | MesaFS、HMFS、SingularFS、FalconFS |

### 1.7 2020 年以来的演进脉络

粗略可分为四条并行路线：

1. **"下沉到事务存储"路线**（Tectonic 2021 → λFS 2023 → FileScale 2023，工业上还有 3FS/FoundationDB）：把持久化、跨分区事务、复制交给成熟的分片 KV / 分布式数据库；元数据服务要么无状态（Tectonic、3FS），要么只持有可丢弃或可重放的缓存（λFS 的读缓存、FileScale 的前缀独占写回缓存）。工程确定性最高，天花板取决于底层数据库。
2. **"精细解耦 + 裁剪临界区"路线**（InfiniFS 2022 → CFS 2023 → Mantle 2025）：不依赖通用分布式事务，通过元数据拆分、布局聚合、集中式轻量索引，把常见操作压成单分片/单 RPC。学术性能最强，复杂度也最高。
3. **"新硬件纵向扩展"路线**（SingularFS 2023 → HMFS 2025 → MesaFS 2026）：用 PM/RDMA/NVMe 把单机 MDS 推到十亿级，回避分布式问题；关注点从"怎么分"转为"单机引擎的每操作 I/O 次数"。
4. **"负载特化与网内协同"路线**（FalconFS 2026、SwitchFS 2026、Fletch）：针对 AI 训练等特定负载重排职责（服务端解析、异步目录更新），或借助可编程交换机做协调/缓存。

---

## 2. 论文详解

### 2.1 Tectonic: Facebook's Tectonic Filesystem: Efficiency from Exascale（FAST 2021）

- **作者/机构**：Satadru Pan 等，Facebook（现 Meta）
- **会议/年份**：USENIX FAST 2021
- **链接**：https://www.usenix.org/conference/fast21/presentation/pan
- **解决的问题**：Meta 内部多个 EB 级存储租户（blob storage、数据仓库）各自维护专用存储系统导致资源碎片化；需要单一 EB 级文件系统支撑多租户，元数据必须水平扩展。
- **核心设计**：
  - **namespace 划分**：元数据整体架构为"无状态元数据服务 + 事务性分片 KV 存储（ZippyDB）"。元数据分为三层：Name 层（目录→子项映射，按 directory ID hash 分区）、File 层（文件→block，按 file ID hash 分区）、Block 层（block→chunk 位置，按 block ID hash 分区）。**hash 分区**有效避免近根热点。
  - **路径解析**：逐级 lookup；由于 Name 层按目录 ID hash，同一目录的目录项在同一分片，`readdir` 单分片完成。
  - **事务/一致性**：依赖 ZippyDB 分片内事务；**不提供跨分片原子操作**——跨目录 rename 等跨分片操作不保证原子性（论文明确将其列为取舍）。
  - **存储引擎**：ZippyDB（线性一致、容错、分片 KV，底层 RocksDB）。
- **关键实验结果**：生产环境单集群管理 EB 级数据、数十亿文件，支撑 blob 与数仓两类租户的混合负载。
- **局限性**：放弃部分 POSIX 语义（跨分片原子 rename、递归属性）；逐级路径解析延迟随深度增长。
- **设计启示**：分层（name/file/block 三张表）+ 按各自 ID hash 分区是工业界验证过的可扩展底座；"元数据服务无状态、状态全部下沉到事务 KV"的模式使扩容与故障恢复大为简化。若不要求严格 POSIX rename，可采用同款取舍。

### 2.2 InfiniFS: An Efficient Metadata Service for Large-Scale Distributed Filesystems（FAST 2022）

- **作者/机构**：Wenhao Lv、Youyou Lu、Yiming Zhang、Peile Duan、Jiwu Shu，清华大学、厦门大学、阿里巴巴集团
- **会议/年份**：USENIX FAST 2022
- **链接**：https://www.usenix.org/conference/fast22/presentation/lv （PDF: https://www.usenix.org/system/files/fast22-lv.pdf）
- **解决的问题**：百亿～千亿文件规模下，目录树分区的局部性/均衡矛盾、路径解析长链延迟、近根热点三大问题。
- **核心设计**：
  - **namespace 划分**：把目录 inode 拆为 **access metadata**（name、ID、权限，用于路径解析）与 **content metadata**（entry list、timestamps）。access metadata 与父目录同分区（保证解析局部性），content metadata 与子项同分区（保证目录操作局部性）；以目录为粒度 hash 分组，兼顾局部性与均衡。
  - **路径解析**：**speculative path resolution**——利用"目录 ID = hash(出生父目录 ID, name, 名字版本)，rename 后不变"的设计，客户端并行地推测各级目录 ID 并发起并行 lookup，把 O(N) 串行往返压成近似 O(1)，预测失败（仅目录 rename 或哈希冲突导致）时服务器返回真实 ID，客户端从该级继续推测，多一轮 RTT。
  - **热点**：客户端 **optimistic access metadata cache**，用版本机制惰性失效，缓解近根热点。
  - **事务/一致性**：约 90% 操作单服务器本地事务；mkdir/rmdir/statdir 与文件 rename 跨两台服务器用 2PC（较重，是后续 CFS 攻击点）；目录 rename 经中心 rename 协调者做孤儿环检测并广播失效信息，吞吐约 10K ops/s。
  - **存储引擎**：每台元数据服务器用本地 RocksDB 作 KV 后端，Thrift RPC 通信；目录分组按目录 ID 一致性哈希到服务器。
- **关键实验结果**：吞吐较 HopsFS 高 73×、较 CephFS 高 23×；目录树规模达 **1000 亿文件**仍保持稳定性能与近线性扩展。
- **局限性**：推测解析依赖 ID 生成规则，rename/迁移后推测失败率上升；跨分片操作仍需分布式事务；客户端缓存失效协议增加复杂度。
- **逐节精读**：[infinifs-fast2022/deep-read.md](../infinifs-fast2022/deep-read.md)
- **设计启示**：access/content 元数据解耦是元数据服务表结构设计的高价值模式：inode 表可拆为 `dentry(parent_id, name) -> {id, mode, uid...}` 与 `dir_content(id) -> ...` 两类 KV，分别按 parent_id 和自身 id 分区。可预测目录 ID + 客户端并行 lookup 能显著降低深路径 open 延迟。

### 2.3 CFS: Scaling Metadata Service for Distributed File System via Pruned Scope of Critical Sections（EuroSys 2023）

- **作者/机构**：Yiduo Wang、Yufei Wu、Cheng Li、Pengfei Zheng、Biao Cao、Yan Sun、Fei Zhou、Yinlong Xu、Yao Wang、Guangjun Xie，中国科学技术大学 + 百度（中国）有限公司 + 安徽省高性能计算重点实验室（通讯作者 Cheng Li）
- **会议/年份**：ACM EuroSys 2023
- **链接**：https://dl.acm.org/doi/10.1145/3552326.3587443 ；背景文章：https://cloud.baidu.com/article/320331
- **解决的问题**：分布式元数据的锁/临界区与分布式事务开销是扩展瓶颈；目标是千亿文件规模、完整 POSIX 语义。
- **核心设计**：
  - **namespace 划分**：**tiered metadata organization（分层元数据组织）**——文件属性（attributes）与其余 namespace 层级结构分开扩展：namespace 层级存入分布式数据库 **TafDB** 的单张 `inode_table`，主键 `<kID, kStr>`（id 记录为 `<父 id, 名字>`，目录属性记录为 `<自身 id, "/_ATTR">`），按 kID 范围分区，使目录属性与其子项同分片；文件属性下沉到 FileStore（每节点 RocksDB），按 inode id 哈希、与数据同节点。TafDB 与 FileStore 之间不做 2PC：创建类请求最后写 TafDB、删除类请求最先写 TafDB，孤儿属性由基于 WAL 配对分析的后台 GC 清理。另设 Raft 保护的 **Renamer** 处理复杂 rename。
  - **临界区裁剪**：通过数据布局把关联修改聚合到**单个分片**，将跨分片分布式事务简化为**单分片事务**；实现三种参数化单分片原语（`insert_with_update`、`delete_with_update`、`insert_and_delete_with_update`），把"检查 + 读 + 写"合成一条命令；父目录属性的并发修改中，数值字段（children、links、size）用 delta apply、覆盖字段（time、权限）用 last-writer-wins（以 TafDB 时间戳服务器的单调时间戳定序），避免加锁。
  - **rename**：约 99% 的生产 rename 是同目录文件 rename，走单分片快路径（客户端直接对 TafDB 执行原语）；其余由 Renamer 协调者加锁 + 2PC，并锁住源、目标及最近公共祖先做孤儿环检查。
  - **路径解析与去代理**：去掉元数据代理层，ClientLib 缓存 TafDB / FileStore 的分区信息，直接把请求路由到 FileStore、TafDB 或 Renamer（client-side metadata resolving）；路径仍逐级 lookup（单级单分片），论文没有提出路径解析加速或客户端缓存失效协议。
  - **存储引擎**：TafDB（时间戳服务器 + Raft 复制的后端服务器）+ FileStore（对象存储 + 每节点 RocksDB 存文件属性）。
- **关键实验结果**：50 节点集群上，无竞争时吞吐较 HopsFS 提升 **1.76–75.82×**，较 InfiniFS 提升 **1.22–4.10×**，平均延迟最多分别降低 91.71% 与 54.54%（但 create 因多写一次 FileStore，延迟比 InfiniFS 高 17.41%）；竞争率 ≥50% 时 mkdir 吞吐为 InfiniFS 的 41.52–48.36×；百万文件共享目录下 getattr/setattr 为 InfiniFS 的 20.84–34.19×；3 个生产 trace 端到端吞吐为 InfiniFS 的 1.62–2.55×。pjdfstest 8832 个用例全部通过。论文称已在百度智能云运行 3 年，单个部署承载数千个文件系统实例、数十亿以上文件（"千亿级"目标来自百度官方文章）。
- **局限性**：复杂 rename 走 Renamer 慢路径（加锁 + 2PC）；没有路径解析加速，深路径场景未评估；create 多一次 RPC；架构与 TafDB 的定制原语深度耦合；跨层一致性依赖 GC。
- **逐节精读**：[cfs-eurosys2023/deep-read.md](../cfs-eurosys2023/deep-read.md)
- **设计启示**：元数据服务的第一性原则应是"**让常见元数据操作落在单分片**"：通过布局（按目录聚合 + 属性与 dentry 分离）把 create/unlink/stat 变成单分片事务，只为 rename 保留昂贵路径。这比引入通用分布式事务框架代价小得多。

### 2.4 SingularFS: A Billion-Scale Distributed File System Using a Single Metadata Server（USENIX ATC 2023）

- **作者/机构**：Hao Guo、Youyou Lu、Wenhao Lv、Xiaojian Liao、Shaoxun Zeng、Jiwu Shu，清华大学
- **会议/年份**：USENIX ATC 2023（pp. 915–928）
- **链接**：https://www.usenix.org/conference/atc23/presentation/guo （PDF: https://www.usenix.org/system/files/atc23-guo.pdf）
- **解决的问题**：反向思路——与其分布式扩展，不如用新硬件（持久内存 PM + RDMA）把**单台元数据服务器**的性能推到十亿级文件规模，从根本上回避分布式事务与分区问题。
- **核心设计**：
  - **log-free metadata operations**：不依赖 PM 原子写或 KV 事务，而是利用 KV 后端的单对象原子性 + inode 新增的 btime/dtime 字段与不变式 `父.ctime ≥ max(子.btime, 子.dtime)`：create 先插子 inode 再推进父时间戳，delete 先标记失效、再推进父时间戳、最后物理删除；崩溃后按不变式在访问时惰性修复。dirent 与子 inode 合并为一个 KV 对象（键 `<父 ID + 名字>`），readdir 用前缀匹配。rename 仍用日志 + 严格 2PL（日志 inode 数从 4 降到 2）。
  - **hierarchical concurrency control**：把操作分为写者（每 inode 读写锁的写锁）、更新者（只推进父目录 ctime/mtime，彼此用 16 字节 `cmpxchg16b` 无锁取 max）、读者（以 ctime 为版本号做乐观校验）；更新者与读者只拿读锁，最大化同目录并发 create/delete。
  - **hybrid inode partition**：NUMA 间——目录拆成时间戳元数据与访问元数据，"目录时间戳 + 子文件 inode + 子目录访问元数据"组成元数据组，按一致性哈希放到 NUMA 节点，保证文件操作的 NUMA 局部性（与 InfiniFS 的访问/内容拆分同构）；NUMA 内——按键哈希到 n 个有序索引（实验 n = 8）缓解公共前缀锁竞争，并用 `num_dents` 计数代替 rmdir 的前缀扫描。
  - **存储引擎**：通用非事务 KV（实现用 P-Masstree）跑在 Intel Optane PM 上；RDMA 网络；数据用对象存储，键 `<inode ID + 块号>`。
- **关键实验结果**：单台元数据服务器（2 个 NUMA 节点、8 × 128 GB Optane）create/stat 达 **8.36M / 18.80M ops/s**；私有目录 create/delete 为 InfiniFS 的 22.49×/23.57×（每 NUMA 比较）；共享目录 create/delete 至少高 7.76×/5.61×，整机收敛到约 4M ops/s（单目录受限于一个 NUMA 节点）；每 NUMA 节点容纳 **17.5 亿**文件，create/stat 稳定在约 4.40M/9.10M ops/s；惰性恢复启动时间 0 s（全树扫描 1 亿文件需 32.1 s）。
- **局限性**：容量与吞吐终有单机上限；依赖 Optane PM（已停产，需以 CXL 内存/高速 NVMe 替代验证）；论文**未讨论高可用**（复制、主备切换），也没有支撑"不牺牲多服务器扩展性"的设计或实验；mkdir/rmdir 吞吐低于 NOVA；重启后大目录首次访问要扫描全部子项。
- **逐节精读**：[singularfs-atc2023.md](../singularfs-atc2023/deep-read.md)
- **设计启示**：若目标规模 ≤ 数十亿文件，"单个高性能元数据服务器 + 主备复制"可能比分布式元数据简单一个数量级。log-free + 层级并发控制的思想在 DRAM+NVMe 组合下同样适用：能用原子指令/单点顺序写解决的，不要用锁和 journal。

### 2.5 λFS: A Scalable and Elastic Distributed File System Metadata Service using Serverless Functions（ASPLOS 2023）

- **作者/机构**：Benjamin Carver、Jingyuan Zhang（George Mason University）；Runzhou Han、Mai Zheng（Iowa State University）；Yue Cheng（University of Virginia，通讯作者）
- **会议/年份**：ACM ASPLOS '23（Volume 4，2024 年 4 月在 ASPLOS '24 会上报告）
- **链接**：https://dl.acm.org/doi/10.1145/3623278.3624765 ；arXiv: https://arxiv.org/abs/2306.11877 ；代码：https://github.com/ds2-lab/LambdaFS
- **解决的问题**："serverful" MDS 要么不可扩展，要么难以同时兼顾性能、资源利用率与成本；面对潮汐负载无法快速弹性伸缩。
- **核心设计**：
  - 基于 **HopsFS 3.2.0.3**（NameNode 状态外置到 MySQL NDB 的 HDFS 变体）改造：把 NameNode 改写成 **serverless 函数**（OpenWhisk，另支持 Nuclio），函数实例内存以 trie 缓存整条路径的 INode，按负载自动增缩。
  - **RPC**：首次经 FaaS 网关发 HTTP 调用（约 8–20 ms），函数实例随后主动 TCP 连回客户端，之后走 TCP（约 1–2 ms）；每个 TCP 请求以 ≤1% 的概率改走 HTTP，让平台感知负载并扩容。
  - **namespace 划分**：按父目录一致性哈希到固定的 n 个函数 deployment；deployment 内实例数自动伸缩，热点目录靠增加实例分担读。
  - **事务/一致性**：NDB 承担事务与持久化；写操作先经 ZooKeeper 向缓存了相关 INode 的 deployment 发 INV、收齐 ACK，再在 NDB 排他锁下提交；子树操作用一次前缀失效。
  - **存储引擎**：MySQL NDB Cluster（继承自 HopsFS）。
- **关键实验结果**：Spotify 突发负载（基准 25k ops/s）下平均延迟 1.02 ms 对 HopsFS 10.58 ms（−90.40%），5 分钟成本 $0.35 对 $2.50（−85.99%，按 Lambda 单价折算）；512 vCPU 下 read/stat/ls 吞吐是 HopsFS 的 28.91×/8.22×/20.53×；但写延迟比 HopsFS 高 1.5–5.55×，create 吞吐只高 1.49×、mkdir 持平（瓶颈在 NDB）。
- **局限性**：写路径付出一致性协议开销；写吞吐受 NDB 上限约束；依赖改造过的 OpenWhisk（单实例并发度），在商用 Lambda 上 TCP 长连接与按调用计费的模型冲突；工程栈（Java/OpenWhisk）与传统 C++ 存储栈差异大。
- **逐节精读**：[lambdafs-asplos2023.md](../lambdafs-asplos2023/deep-read.md)
- **设计启示**："元数据 = 无状态计算层 + 有状态存储层"的分层让弹性成为配置问题而非架构问题。即使不用 FaaS，也可让元数据服务进程无状态化（缓存 + 路由），把持久状态收敛到复制状态机/KV 层，从而支持元数据节点快速增删。

### 2.6 FileScale: Fast and Elastic Metadata Management for Distributed File Systems（SoCC 2023）

- **作者/机构**：Gang Liao（署名 ByteDance Infrastructure System Lab，工作完成于 UMD 读博期间）、Daniel J. Abadi（University of Maryland）
- **会议/年份**：ACM SoCC 2023（论文集第 459–474 页）
- **链接**：https://dl.acm.org/doi/10.1145/3620678.3624784 ；PDF: http://www.cs.umd.edu/~abadi/papers/filescale.pdf ；代码：https://github.com/umd-dslam/FileScale
- **解决的问题**：用分布式数据库（DDBMS）存元数据可以扩展（HopsFS/CalvinFS 路线），但在小规模部署时比单机内存 NameNode 慢一个数量级——扩展性与小规模性能不可兼得。
- **核心设计**：
  - **三层架构（three-tier）**：在 HDFS 3.3.0 内实现（约 4 万行）——**代理层**用 ZooKeeper 中的挂载表按最长路径前缀路由（proxy 模式或客户端 watch 模式）；**缓存层**每个 NameNode 独占若干前缀，作写回缓存，更新写入远程 WAL 确认后即可见，再异步批量刷入数据库；**数据库层**保存全部元数据。数据放得进缓存时关键路径上没有数据库往返，性能接近原生 NameNode。
  - **数据模型**：14 张表，inodes 以完整路径 (pname, name) 为主键，递归 chmod/delete 用前缀匹配一条 SQL 完成；代价是目录 rename 要改写整棵子树的主键（删除再插入）。
  - **事务/一致性**：单分区请求在所属 NameNode 内串行；跨分区请求（move、高层递归操作）先把相关脏数据写回并逐出缓存，再由 DDBMS 分布式事务执行。
  - **存储引擎**：可插拔，已支持 VoltDB（社区版）和 Apache Ignite；并非 Calvin。
- **关键实验结果**：单节点各操作与 HDFS 相当（16 线程 10 万次 create：HopsFS 479、HDFS 6,803、FileScale 6,865 ops/s）；1→32 个 NameNode、3 个数据库节点时近似线性扩展；但 1% 的跨分区事务就让单分区 chmod 吞吐从 754 降到 238 ops/s，10⁵ 文件全脏的跨分区 move 约 98.6 s。
- **局限性**：跨分区操作代价高且会拖累同数据的单分区请求；路径主键让 rename 为 O(子树)；缓存层无热备，故障接管要重放日志；热点前缀只能迁移不能复制；基于 Java/HDFS 生态。
- **逐节精读**：[filescale-socc2023.md](../filescale-socc2023/deep-read.md)
- **设计启示**：多数新系统从小集群起步——"小规模不为扩展性交税"值得作为元数据服务的显式设计目标：单节点内存快路径 + 可插拔的分布式持久层，规模化时平滑切换，而不是一开始就承担分布式事务开销。

### 2.7 Mantle: Efficient Hierarchical Metadata Management for Cloud Object Storage Services（SOSP 2025）

- **作者/机构**：Jiahao Li、Biao Cao（共同一作）、Jielong Jian、Cheng Li、Sen Han、Yiduo Wang、Yufei Wu、Kang Chen 等共 19 人；中国科学技术大学、百度、清华大学、合肥综合性国家科学中心人工智能研究院；通讯作者 Cheng Li、Biao Cao
- **会议/年份**：ACM SOSP 2025（论文集第 928–943 页）
- **链接**：https://dl.acm.org/doi/10.1145/3731569.3764824 ；PDF: https://madsys.cs.tsinghua.edu.cn/publication/mantle-efficient-hierarchical-metadata-management-for-cloud-object-storage-services/SOSP25-Li.pdf
- **解决的问题**：对象存储（BOS）上提供层级 namespace（供大数据/AI 以文件系统语义访问对象），要求单 namespace 百亿对象、高并发目录更新、跨目录 rename 防环。
- **核心设计**：
  - **两层架构**：共享的分片数据库 **TafDB**（保存完整元数据，可横向扩展）+ 每 namespace 一组 Raft 复制的 **IndexNode**（仅保存每目录约 80 字节的访问元数据：pid、name、id、permission、lock 位，用于高效 lookup 与跨目录协调）。
  - **路径解析**：IndexNode 内存中完成整条路径解析与权限检查，实现**单 RPC lookup**；TopDirPathCache 只缓存截去最后 k=3 层的路径前缀（内存约为全量缓存的 12%），无锁 Invalidator 处理失效，follower/learner 用 ReadIndex 分担读。
  - **热点/rename**：TafDB 中父目录属性改为插入 **delta 记录**（pid, "/_ATTR", 事务时间戳），异步合并，仅在持续竞争时启用；跨目录 rename 在 IndexNode 上用 lock 位一次 RPC 加锁并本地防环，最终仍以 TafDB 与 IndexNode 之间的 2PC 提交；Raft 日志批量提交减少 fsync。
  - **存储引擎**：TafDB（与 CFS 同源的百度分布式表格系统）。
- **关键实验结果**：单 namespace 支撑 **100 亿对象/目录**；lookup 最高 **1,894.5 Kop/s**（2 follower + 2 learner）；共享目录下 mkdir 58.8K、dirrename 38.0K ops/s；相比 Tectonic/InfiniFS/LocoFS（均为作者复现），延迟降低 6.6%–99.1%，加速 1.07–116×；Spark 分析作业完成时间缩短 63.3–93.3%；部署于百度 BOS（摘要称超过 2 年，引言称超过 1.5 年），3 个集群 19 个内部命名空间。
- **局限性**：IndexNode 是每 namespace 的集中组件（容量受目录数限制，写入受单个 Raft 组限制，当前瓶颈在 CPU）；dirrename 仍需跨 TafDB 与 IndexNode 的 2PC；论文自己的实验显示，客户端可控时加客户端缓存的 InfiniFS 在纯 lookup 负载上可追平 Mantle。
- **逐节精读**：[mantle-sosp2025.md](../mantle-sosp2025/deep-read.md)
- **设计启示**："**大而全的分片存储 + 小而热的集中索引**"是极实用的混合架构：可让一个轻量 index 组件仅缓存目录骨架（id、parent、name、权限），承担路径解析与 rename 防环，元数据分片只处理平坦化的 inode/dentry 读写。目录骨架极小（百亿目录 ≈ 数百 GB，亿级目录 ≈ 数 GB），单机可承载。

### 2.8 HMFS: Accelerating Distributed Filesystem Metadata Service via Decoupling Directory Semantics from Metadata Indexing（SoCC 2025）

- **作者/机构**：Wenhao Lv、Hao Guo、Qing Wang、Youyou Lu、Jiwu Shu（通讯作者），清华大学
- **会议/年份**：ACM SoCC 2025（论文集第 334–347 页）
- **链接**：https://dl.acm.org/doi/10.1145/3772052.3772237
- **解决的问题**：现有元数据服务普遍依赖**有序索引**（如 LSM/B+ 树按 key 排序以支持 readdir 范围扫描），在高速网络 + persistent memory 时代，维护有序性的开销成为性能上限：有序 KV 占 InfiniFS（Pmem-RocksDB）、SingularFS（P-Masstree）create 延迟的 76%、53%，而生产负载中点操作占 95.3%、readdir 只占约 4.7%。
- **核心设计**：
  - **index-decoupled metadata organization**：每台服务器用 PM 哈希表（DASH）索引元数据，O(1) 点查；目录内容元数据的 child_ptr 指向子项链表，子项的 sibling_ptr 指向兄弟，链表即目录；分区沿用 InfiniFS 的按目录方案（访问/内容元数据分离），一个目录的子项都在同一台服务器上。
  - **lightweight crash-consistent updates**：利用"ctime ≥ mtime"与 16 字节原子写，单点操作一次原子写，create/delete 三步有序原子写（以 16 字节 CAS 更新父目录 child_ptr + mtime 为提交点），崩溃后按状态位与时间戳按需恢复；rename/link 用日志 + 2PC。
  - **parallel directory listing**：预取流水线、链表两段并行、DRAM 缓存、LZ4 压缩，100 万文件目录 42 ms。
- **关键实验结果**：单台元数据服务器 stat 吞吐是 CephFS/InfiniFS/SingularFS 的 20.5×/7.5×/1.8×，延迟低 92%/62%/39%；create 对 SingularFS 只快 12%；4 台服务器、120 亿文件时 create 13.4 Mops/s、stat 34.7 Mops/s；崩溃后 65.7 ms 恢复服务。
- **局限性**：依赖字节可寻址持久介质（Optane 已停产，CXL 内存语义 SSD / UPS-DRAM 未实测）；readdir 不保证顺序（POSIX 允许），按序分页需额外设计；共享目录 create/delete 约在 1.2/2.3 Mops/s 饱和；跨目录 rename 留下间接对象，元数据永久留在原服务器。
- **逐节精读**：[hmfs-socc2025.md](../hmfs-socc2025/deep-read.md)
- **设计启示**：元数据存储引擎选型不必默认 RocksDB/LSM："readdir 需要有序性"这一假设可以被打破——hash 索引 + 目录内链表（或分桶）既降低写放大又保留遍历能力。若使用 RocksDB，至少应把"目录扫描"与"点查"分开建模，避免为点查负载支付排序成本。

### 2.9 FalconFS: Distributed File System for Large-Scale Deep Learning Pipeline（NSDI 2026）

- **作者/机构**：Jingwei Xu、Junbin Kang、Mingkai Dong、…、Haibo Chen 等 13 人，上海交通大学 IPADS + 华为；通讯作者 Mingkai Dong（上交）与 Junbin Kang（华为）
- **会议/年份**：USENIX NSDI 2026（arXiv 2025 预印）
- **链接**：https://www.usenix.org/conference/nsdi26/presentation/xu ；arXiv: https://arxiv.org/abs/2507.10367 （已开源）
- **逐节精读**：[falconfs-nsdi2026.md](../falconfs-nsdi2026/deep-read.md)
- **解决的问题**：深度学习流水线以海量小文件 + 巨量客户端为特征，客户端元数据缓存既低效（工作集太大、命中率低）又浪费训练节点内存。
- **核心设计**：
  - **stateless client**：客户端不做元数据缓存，路径解析全部在服务端完成。
  - **hybrid metadata indexing**：文件 inode 按**文件名** hash 分区到元数据节点（客户端无需知道父目录即可一跳直达，同目录文件被打散）；热点文件名改用 `(pid, name)` hash（路径遍历重定向，多一跳），哈希方差用覆盖重定向指派节点；例外表最多 O(n log n) 项。
  - **lazy namespace replication**：目录 dentry 复制到所有元数据节点，使每个 MNode 都能本地完成路径解析；mkdir 不广播、缺失时向属主按需拉取；rmdir/chmod 经协调者并广播失效（代替两阶段加锁），rename 由协调者做 2PL + 2PC。
  - **concurrent request merging**：合并并发请求提升服务端吞吐；VFS shortcut 简化部署。
  - **存储引擎**：MNode = 定制扩展的 **PostgreSQL**（复用其表/事务/B-link 树/WAL/主备复制）。
- **关键实验结果**：对比 CephFS/Lustre，小文件读写吞吐最高 **5.72×**，模型训练吞吐最高 **12.81×**；在华为自动驾驶生产环境（**10,000 NPU**）稳定运行一年。
- **局限性**：面向"目录数远小于文件数"的 AI 负载假设；不维护目录 atime/mtime、不支持符号链接；rmdir 需广播到全部 MNode，吞吐随节点数增加而下降；readdir 需查询全部节点；扩缩容迁移期间停服。
- **设计启示**：若目标场景含 AI 训练（海量小文件、超多客户端），"服务端解析 + 目录树全复制 + 文件按名 hash"是经生产验证的组合；且"用成熟单机数据库（PostgreSQL/RocksDB）当分片引擎"能省去自研存储引擎的大量工程量。

### 2.10 MesaFS: An I/O-Efficient Metadata Service for Distributed File Systems（EuroSys 2026）

- **作者/机构**：Hao Guo、Jiwu Shu、Youyou Lu（通讯作者），清华大学 / BNRist
- **会议/年份**：ACM EuroSys 2026（论文集第 160–175 页）
- **链接**：https://dl.acm.org/doi/10.1145/3767295.3803573
- **解决的问题**：元数据服务的持久化 I/O 效率——客户端缓存解决路径解析后，瓶颈转到元数据存储：一次更新被拆成多次 KV 写并需日志保证崩溃一致（拆分更新），为支持 ls 还要维护全序（布局有序）。作者仿真的 InfiniFS 在 3 台服务器上只达到裸 SSD 性能的 8.4%–37.2%。
- **核心设计**：
  - **invariant-aware ordered updates**：基于"父目录 ctime/mtime 等于子项 create/delete 时间最大值、nlink 等于 2 加子目录数"和"元数据 ID 唯一"两条不变式，先同步写子项、父目录更新缓冲在内存合并写，崩溃后全盘扫描重算；rename 先写同 ID 的新元数据（带临时 backpointer）再标记旧的失效，不用 2PC。create/delete 只需 1 次同步 KV 写，rename 2 次。
  - **semi-ordered metadata layout（MesaKV）**：目录间哈希表（存目录内容元数据）+ 每个目录一棵 WO-HTree（按名字哈希排序，叶满时把叶子替换成内部节点，O(1) 分裂）；一页即一次原子写（依赖 NVMe AWUPF），80% 更新 1 次写、平均 1.4 次。
- **关键实验结果**：达到裸 SSD 性能的 **62.0%–95.1%**（InfiniFS 仿真仅 8.4%–37.2%）；单服务器 create/delete 至少 1.75×/1.93×；3 台服务器 mkdir/rmdir/rename 至少 3.90×/4.67×/3.58×；分项分析中 create 吞吐从约 15k（RocksDB + 事务）提升到约 335k ops/s；崩溃恢复 518 万文件/s。
- **局限性**：崩溃后需全盘扫描修复不变式（1 亿文件约 19 秒）；单页原子写依赖 SSD 的 AWUPF；分区沿用 InfiniFS，目录 rename 集中到服务器 0；只测到 3 台服务器、零长度文件；多个基线不同步落盘，持久性弱于 MesaFS。
- **逐节精读**：[mesafs-eurosys2026.md](../mesafs-eurosys2026/deep-read.md)
- **设计启示**：元数据落盘路径的写放大值得量化：如果使用 RocksDB，一次 create 实际写了 WAL + memtable flush + compaction 多份。可借鉴"以不变式而非全量原子性为目标"的思路设计精简 journal，或按 MesaFS 方式定制半有序布局。

### 2.11 SwitchFS: Asynchronous Metadata Updates for Distributed Filesystems with In-Network Coordination（EuroSys 2026）

- **作者/机构**：Jingwei Xu、Mingkai Dong（通讯作者）、Qiulin Tian、Ziyi Tian、Tong Xin、Haibo Chen，上海交通大学 IPADS（早期 arXiv 版本名为 AsyncFS；第一作者同为 FalconFS 一作）
- **会议/年份**：ACM EuroSys 2026
- **链接**：https://dl.acm.org/doi/10.1145/3767295.3769349 ；arXiv: https://arxiv.org/abs/2410.08618
- **解决的问题**：同步元数据更新（如 create 需同步更新父目录）带来两难：P/C 聚合（InfiniFS）有目录热点，P/C 分离（CFS）每次 create 要跨服务器协调；且同一目录的并发更新在父目录上串行。盘古负载中目录更新 30.76%、目录读仅 4.19%，至少约 86% 的目录更新之后不会被立刻读。
- **核心设计**：
  - **异步元数据更新**：按 (pid, name) 哈希打散所有元数据；create/delete/mkdir/rmdir 只在目标所在服务器执行，父目录修改记入本机 change-log 后即返回（1 RTT）；statdir/readdir 遇到散乱目录时从所有服务器聚合；聚合前按可交换性合并（增量任意序、时间戳取最大、同名项 FIFO），满 MTU 或空闲时主动推送。rename 仍走分布式事务 + 集中协调者。
  - **可编程交换机协调**：Tofino 上的网内脏集合记录散乱目录的 49 位指纹，组相联 10 级 × 2^17 个 32 位寄存器（131 万指纹，5 MiB）；插入成功后由交换机多播回包，溢出时回退为同步更新；附录论证可串行化与实时顺序。
- **关键实验结果**：单大目录中 create/delete/mkdir/rmdir 随服务器线性扩展（基线不扩展）；吞吐最高为 E-InfiniFS 的 13.34×，延迟比 E-CFS 低 57.3%；change-log 合并让 create P99 从 173 µs 降到 22 µs；突发负载下基线吞吐降 47%–72%，SwitchFS 稳定；真实负载端到端吞吐比 CephFS/E-InfiniFS/E-CFS 提升 21.1×/1.1×/0.3×（"提升幅度"口径）。
- **局限性**：依赖 Tofino 交换机（占 5 MiB 寄存器）且交换机是单点故障，故障与重配置需全局停服聚合；大量写入后首次 statdir 最多约 500 µs，平时 statdir 也慢 28.6%；只测到 16 台服务器、单交换机。协议本身可退化为所属服务器跟踪（延迟上升 23%–107%，吞吐降约 10%）。
- **逐节精读**：[switchfs-eurosys2026.md](../switchfs-eurosys2026/deep-read.md)
- **设计启示**：硬件不必照搬，但"**目录统计/时间戳等派生元数据延迟到读时物化**"的思想可直接借鉴：create/unlink 只写 delta 记录，`stat`/`readdir` 时合并——把写热点转化为读时少量额外工作。

---

## 3. 其他相关工作与候选核实说明

- **Metis（FAST 2024）**：核实结果为 *Metis: File System Model Checking via Versatile Input and State Exploration*（Stony Brook 等），是**文件系统模型检测/测试**工作，与元数据扩展性无关。任务候选中的"Metis / 元数据 KV 化"应指别的工作——2020 年后未检索到以 Metis 命名的元数据 KV 化论文（待确认）；元数据 KV 化的代表性谱系是 2020 年前的 TableFS/IndexFS/LocoFS，此处不展开。
- **TafDB**：并非独立论文，而是百度自研分布式表格系统，作为 CFS（EuroSys 2023）与 Mantle（SOSP 2025）的 namespace 存储层出现，已在上文两节覆盖。
- **DPFS: DPU-Powered File System Virtualization（SYSTOR 2023，IBM Research 等）**：将 virtio-fs/NFS 客户端 offload 到 DPU 的文件系统虚拟化工作，主要贡献在数据面与客户端卸载，元数据扩展性不是其核心主题，故不单列（venue 与定位已核实）。
- **3FS（DeepSeek，2025 开源）**：工业系统而非同行评审论文——元数据服务无状态、持久化于 FoundationDB（事务 KV），链式复制 CRAQ 做数据面。与 Tectonic/λFS 同属"元数据下沉到事务 KV"路线，可与 [industry-production-systems.md](industry-production-systems.md) 中的 3FS 小节互参。
- **Fletch / FMCache: File-System Metadata Caching in Programmable Switches（arXiv 2510.08351，2025）**：网内元数据缓存，处理路径依赖的在交换机内缓存失效问题；截至调研日未确认正式会议收录（待确认）。
- **Xfast: Extreme File Attribute Stat Acceleration for Lustre（SC 2023）**：面向 Lustre 的 stat 加速，HPC 场景元数据读优化（https://dl.acm.org/doi/10.1145/3581784.3607080）。
- **SwitchDelta（arXiv 2511.19978）**：SwitchFS 同一路线的后续/关联工作，网内数据可见性驱动的异步元数据更新（待确认 venue）。

---

## 4. 横向对比

| 论文 | 元数据分区策略 | 路径解析 | rename 处理 | 底层存储 | 规模数据 |
|---|---|---|---|---|---|
| Tectonic (FAST'21) | 三层（name/file/block）各按 ID hash 分区 | 逐级 lookup，目录项同分片 | 跨分片不保证原子（语义取舍） | ZippyDB（分片事务 KV / RocksDB） | EB 级数据，数十亿文件，生产 |
| InfiniFS (FAST'22) | access/content 元数据解耦，按目录 hash 分组 | speculative 并行解析 + 客户端乐观缓存 | 文件 rename 2PC；目录 rename 经中心协调者防环 + 广播失效 | RocksDB（每台元数据服务器） | 1000 亿文件；73× vs HopsFS |
| CFS (EuroSys'23) | 属性与 namespace 分层：TafDB（按父 id 范围分区）+ FileStore（按 id 哈希） | 客户端逐级 lookup，单级单分片 | 同目录文件 rename 单分片快路径；其余 Renamer 加锁 + 2PC | TafDB + FileStore（RocksDB） | 生产 3 年；50 节点 1.22–4.10× vs InfiniFS |
| SingularFS (ATC'23) | 不分区（单 MDS，机内 hybrid inode partition：NUMA 间按目录组、NUMA 内按键哈希） | 逐级 lookup + 客户端目录元数据缓存 | 日志（2 个 inode）+ 严格 2PL，无分布式协调 | P-Masstree on Optane PM + RDMA | 每 NUMA 17.5 亿文件；单机 create 8.36M ops/s |
| λFS (ASPLOS'23) | 按父目录一致性 hash 到固定 deployment + 函数内缓存 | 函数内缓存解析，未命中查 DB | NDB 事务 + INV/ACK 缓存失效 | MySQL NDB Cluster | 弹性伸缩；读吞吐 8–31× HopsFS，写更慢 |
| FileScale (SoCC'23) | 三层：挂载表前缀路由 + 前缀独占写回缓存 + DDBMS | 缓存内按各级前缀并行哈希查找 | 单分区本地串行；跨分区刷脏后交 DDBMS 事务 | VoltDB / Apache Ignite | 小规模≈单机 HDFS；线性扩展 |
| Mantle (SOSP'25) | TafDB 分片（全量）+ 每 namespace 单机 IndexNode（目录骨架） | IndexNode 单 RPC lookup | 环检测 offload 至 IndexNode；delta 更新 | TafDB | 100 亿对象/namespace；1.89M lookup/s；生产 1.5–2 年 |
| HMFS (SoCC'25) | 按目录分区（同 InfiniFS）；PM 哈希索引 + 目录内链表 | 客户端缓存 + hash 点查 | 8/16 字节原子写 + 有序写，按需恢复；rename 日志 + 2PC | PM 哈希表（DASH） | stat 为 SingularFS 1.8×；120 亿文件 13.4/34.7 Mops/s |
| FalconFS (NSDI'26) | 文件按名 hash 分区；目录 namespace 惰性全复制 | 服务端本地解析（stateless client） | 协调者 2PL + 2PC，广播失效 dentry 副本 | 定制 PostgreSQL（每 MNode） | 万卡 NPU 生产 1 年；训练吞吐至 12.81× |
| MesaFS (EuroSys'26) | 按目录分区（同 InfiniFS）；目录间哈希 + 目录内 WO-HTree | 客户端缓存 + 版本号惰性失效 | 有序写 + 父目录延迟持久化 + 临时 backpointer；目录 rename 集中到服务器 0 | MesaKV（SSD，单页原子写） | 62.0–95.1% 裸 SSD 性能 |
| SwitchFS (EuroSys'26) | 按 (pid, name) 哈希打散（P/C 分离）+ 交换机跟踪散乱目录 | 客户端目录缓存 + 失效列表 | 父目录修改记入本地 change-log，读时聚合合并；rename 分布式事务 | RocksDB（异步写）+ WAL | 单大目录线性扩展；端到端提升 0.3–21.1× |

---

## 5. 元数据服务设计的总体启示

面向新的分布式文件系统元数据服务设计，归纳为六条原则与一个演进路径。

### 5.1 设计原则

1. **规模先行判断**：若目标 ≤ 数十亿文件，SingularFS/Mantle-IndexNode 路线表明"单个强元数据服务器（或集中目录骨架）+ 分片平坦数据"就足够，不要过早引入分布式事务。
2. **解耦是共识**：dentry（解析用）与 inode 属性（stat 用）分表、分区键分别取 parent_id 与 self_id，是 InfiniFS/CFS/Mantle 反复验证的模式。
3. **rename 单独设计**：常见操作单分片化（CFS），rename 走集中防环组件（Mantle）或独立服务；不要让 1% 的 rename 决定 99% 操作的架构。
4. **热点用 delta 化解**：目录时间戳/统计等派生元数据延迟物化（SwitchFS、Mantle），create 风暴下不更新父目录本体。
5. **存储引擎务实选型**：事务 KV（RocksDB/ZippyDB 路线）或嵌入成熟数据库（FalconFS 的 PostgreSQL）皆可；同时量化落盘写放大（MesaFS 视角），必要时定制精简 journal。
6. **弹性靠无状态化**：元数据服务进程无状态 + 状态收敛到复制存储层（λFS/Tectonic/3FS），扩缩容即改路由。

### 5.2 建议的表结构（借鉴 InfiniFS/CFS/Tectonic 分层）

```
dentry 表：  key = (parent_inode_id, name)      -> {inode_id, type}         # 按 parent_id 分区
inode 表：   key = inode_id                     -> {mode, uid, gid, times…} # 按 inode_id 分区
dir_stat 表：key = inode_id                     -> {entry_count_delta…}     # delta 记录，读时合并
extent 表：  key = (inode_id, block_index)      -> {数据块位置…}          # 按 inode_id 分区
```

- 同目录 create/unlink/readdir 落在 dentry 表单分片；stat 点查 inode 表单分片；
- 跨目录 rename 涉及两个 dentry 分片 + 防环检查，由集中式索引组件（或独立 rename 路径）裁决（Mantle 模式）；
- 目录 mtime/nlink 等写入 dir_stat delta，`stat`/`readdir` 时合并物化（SwitchFS 模式）。

### 5.3 演进路径

- **阶段一（单元数据服务器）**：内存目录树 + RocksDB 持久化，实现 SingularFS 式层级并发控制；控制面只管租约、心跳与故障切换（主备）。
- **阶段二（目录骨架集中 + inode 分片）**：目录骨架（约百字节/目录）留在主元数据服务器或集中索引组件内存中做单 RPC 路径解析与 rename 防环；inode/dentry 数据按上表 hash 分片到多个元数据节点（Mantle 模式）。
- **阶段三（可选，全分布式）**：仅当目录骨架本身超出单机（约对应 >10^10 目录）时，才考虑 InfiniFS 式推测解析 + 客户端乐观缓存，或将骨架也分片。

多数论文的经验表明：阶段二足以覆盖百亿文件规模，阶段三在生产中极少真正需要。

---

## 6. 参考链接汇总

| 论文 | 主要链接 |
|---|---|
| Tectonic (FAST'21) | https://www.usenix.org/conference/fast21/presentation/pan |
| InfiniFS (FAST'22) | https://www.usenix.org/conference/fast22/presentation/lv |
| CFS (EuroSys'23) | https://dl.acm.org/doi/10.1145/3552326.3587443 |
| SingularFS (ATC'23) | https://www.usenix.org/conference/atc23/presentation/guo |
| λFS (ASPLOS'23) | https://dl.acm.org/doi/10.1145/3623278.3624765 · https://github.com/ds2-lab/LambdaFS |
| FileScale (SoCC'23) | https://dl.acm.org/doi/10.1145/3620678.3624784 · https://github.com/umd-dslam/FileScale |
| Mantle (SOSP'25) | https://dl.acm.org/doi/10.1145/3731569.3764824 |
| HMFS (SoCC'25) | https://dl.acm.org/doi/10.1145/3772052.3772237 |
| FalconFS (NSDI'26) | https://www.usenix.org/conference/nsdi26/presentation/xu · https://arxiv.org/abs/2507.10367 |
| MesaFS (EuroSys'26) | https://dl.acm.org/doi/10.1145/3767295.3803573 |
| SwitchFS (EuroSys'26) | https://dl.acm.org/doi/10.1145/3767295.3769349 · https://arxiv.org/abs/2410.08618 |
| Fletch/FMCache (arXiv) | https://arxiv.org/abs/2510.08351 |
| Xfast (SC'23) | https://dl.acm.org/doi/10.1145/3581784.3607080 |

---

*本文所有结论基于 2026-08-15 检索到的公开资料；标注"待确认"处需进一步阅读论文原文核实。*
