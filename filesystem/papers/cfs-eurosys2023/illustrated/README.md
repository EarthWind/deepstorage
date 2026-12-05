# CFS: Scaling Metadata Service for Distributed File System via Pruned Scope of Critical Sections — 图解

## 论文信息

- 论文：Yiduo Wang, Yufei Wu, Cheng Li, Pengfei Zheng, Biao Cao, Yan Sun, Fei Zhou, Yinlong Xu, Yao Wang, Guangjun Xie. *CFS: Scaling Metadata Service for Distributed File System via Pruned Scope of Critical Sections*, EuroSys 2023 — <https://doi.org/10.1145/3552326.3587443>（[PDF](https://dl.acm.org/doi/pdf/10.1145/3552326.3587443)，本地副本：[eurosys23-wang.pdf](../eurosys23-wang.pdf)；开放获取 CC BY）
- 精读文档：[deep-read.md](../deep-read.md)（逐章精读，相关图解已嵌入对应章节）
- 故事版：[storytelling.html](../storytelling.html)
- 风格：paper-figure · 中文 · 16:9 · 用于论文阅读笔记
- 颜色：深蓝 = CFS 的设计与关键路径，橙 = 锁 / 等待 / 2PC / 代价，灰 = 基线系统与数据对象
- 页数：8（封面 + 7 页架构 / 机制 / 结果）
- 生成方式：`prompts/*.json` 为每页作图规格；图片由 Codex CLI 内置 imagegen 生成。图为重新绘制的示意图，非论文原图。

## 封面

![封面](00-cover.png)

**一句话**：元数据服务扩展不动，瓶颈在为保证原子性与隔离性而加的锁。CFS 从三处裁剪临界区：分层元数据组织消除跨分片事务，单分片原子原语与冲突合并缩短事务并去掉伪冲突，客户端解析去掉代理层。50 节点上吞吐是 HopsFS 的 1.76–75.82×、InfiniFS 的 1.22–4.10×。

## 第1页：架构总览

![架构总览](01-architecture.png)

**讲解**：CFS 由四部分组成。TafDB 存除文件属性以外的命名空间层级，按 kID 范围分区，分片用 Raft 复制，时间戳服务器分配单调递增时间戳。FileStore 存文件数据块，每个节点另有一个 RocksDB 存文件属性，按 inode id 哈希。Renamer 是一小组 Raft 保护的服务器，只处理复杂 rename。ClientLib 缓存分区信息，直接走三条路径：文件数据与文件属性到 FileStore，复杂 rename 到 Renamer，其余元数据到 TafDB，没有中间的元数据代理层。

## 第2页：锁是瓶颈

![锁是瓶颈](02-lock-bottleneck.png)

**讲解**：HopsFS 用数据库事务实现 create：读父目录并加写锁，插入文件记录，更新父目录属性，提交并解锁，锁从头握到尾，临界区就是整个事务。论文图 4 实测，锁开销在无竞争时已占处理时间的 52.91%，竞争率 50% 时占 83.18%，100% 时占 93.86%。换分区方式也躲不开：哈希分区让父子记录分居两处，要做跨分片 2PC；保局部性分区把同目录请求聚到一个分片，又在那里排队。

## 第3页：分层元数据组织

![分层元数据组织](03-tiered-metadata.png)

**讲解**：getattr 占元数据操作的 75.25%，只关心单个文件；create、mkdir、unlink 等改的是目录结构。CFS 把两类元数据分到两个存储。目录结构放在 TafDB 的单张 inode_table，主键 `<kID, kStr>`：id 记录的 kID 是父目录 id，目录属性记录的 kID 是自身 id、kStr 是保留名 `/_ATTR`，因此父目录属性与子项落在同一分片。文件属性放进 FileStore，按 inode id 哈希，与数据同节点，大目录的 getattr 由许多节点并行服务。

## 第4页：固定顺序写入与垃圾回收

![固定顺序写入与 GC](04-ordered-writes.png)

**讲解**：一次 create 要写 TafDB 与 FileStore 两层，CFS 不做 2PC，而是固定顺序：创建类最后改 TafDB，删除类最先改 TafDB。中途崩溃只会在 FileStore 留下孤儿属性，索引没有指向它，对外不可见。后台 GC 订阅 TafDB 与 FileStore 的 WAL，做配对分析找出孤儿并清理。

## 第5页：单分片原子原语与冲突合并

![单分片原子原语与冲突合并](05-atomic-primitives.png)

**讲解**：交互式事务的 SELECT、INSERT、UPDATE、COMMIT 各要一次往返，锁在往返之间干等。CFS 在 TafDB 中实现三条参数化原语，把检查、读、写合成一条命令：`insert_with_update`、`delete_with_update`、`insert_and_delete_with_update`。并发修改同一父目录属性多是伪冲突：links、children、size 用 delta apply 按增量合并，time、permission 用 last-writer-wins，以最大时间戳为准。图中 children 从 10 到 12 是示意数值。rmdir 的空目录检查依赖当前值，仍要在原语内判断。

## 第6页：rename 的快路径与常规路径

![rename 快慢路径](06-rename.png)

**讲解**：生产负载中约 99% 的 rename 是同目录两个文件之间的改名，用一条 `insert_and_delete_with_update` 就能在单分片内完成，再删掉 FileStore 中被覆盖文件的属性。其余交给 Renamer 协调者：锁住源、目标与最近公共祖先，检查孤儿环，再做 2PC。90% 快路径的混合负载下，CFS 峰值 151.3K ops/s，InfiniFS 92.3K，HopsFS 42.9K；P99 为 20.75 ms，P999 为 33.29 ms。

## 第7页：关键结果

![关键结果](07-results.png)

**讲解**：因素分析（论文图 13）显示三项设计各管一类请求：分层组织让 getattr 吞吐到 3.19×，对 create、mkdir 无效果；原语让 mkdir 吞吐比 InfiniFS 高 2.70×（图 13a 中约 3.7×），对 getattr 无效果；去代理层让三类请求延迟再降 20.42%、20.38%、32.23%。高竞争与大目录下优势最明显：高竞争 mkdir 是 InfiniFS 的 41.52–48.36×，百万文件大目录的 getattr / setattr 是 20.84–34.19×。代价是 create 轻载延迟比 InfiniFS 高 17.41%。论文引言给的 mkdir 倍数是 54.48×，与 §5.4 正文不一致，这里采用正文区间；3.44M ops/s 是 getattr 的无竞争峰值（§5.2）。

## 总结：3 个核心要点

1. **按访问模式选存储**：文件属性扁平、按 id 哈希；目录结构保层级、按父 id 范围分区，跨分片事务因此变成单分片事务。
2. **只防真冲突**：一条命令完成检查、读、写；可交换的更新用 delta apply / last-writer-wins 合并，不进临界区。
3. **先简化，再去层**：跨层一致性靠固定顺序加 GC，事务简单到只剩路由之后，代理层才能并入客户端库。
