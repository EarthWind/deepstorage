"""00 · 封面：一句话贡献 + HDD/flash 两层视觉锚点"""
from lib import *

P = []
# ---------------- left: title block ----------------
P.append(text(60, 92, "论文方法图解 · 共 7 张", 17, fill=MUTED, weight=700))
P.append(text(60, 160, "Tectonic-Shift", 54, weight=800))
P.append(text(60, 208, "面向大规模 ML 训练的复合存储：HDD 管容量，flash 管 IO", 25, weight=600))
P.append(text(60, 242, "Zhao, Pan, Agarwal, …, Wu, Kozyrakis · Stanford & Meta · USENIX ATC 2023", 14, fill=MUTED))

P.append(rect(60, 272, 640, 150, PANEL, LINE, 1.2, 12))
P.append(text(84, 306, "一句话", 15, weight=700, fill=MUTED))
P.append(text(84, 342, ["在 HDD 版 Tectonic 前面透明地加一层 flash 缓存 Shift；",
                        "命中率的关键是**准入**：Shift 读训练作业的数据集规格，",
                        "只让“将来还会被几个作业读”的数据进 flash。"], 17, lh=1.55))

P.append(text(60, 460, "三个角色", 15, weight=700, fill=MUTED))
roles = [("Shift（flash）", "透明缓存层，管 IO", BLUE, BLUE_L),
         ("作业规格", "提前声明要读哪些分区", ORANGE, ORANGE_L),
         ("Tectonic（HDD）", "不改一行，管容量", MUTED, HDD_L)]
for i, (a, b_, col, fill) in enumerate(roles):
    x = 60 + i * 216
    P.append(rect(x, 474, 204, 72, fill, col, 1.5, 10))
    P.append(ctext(x + 102, 498, a, 16, fill=col if col != MUTED else INK, weight=700))
    P.append(ctext(x + 102, 526, b_, 13, fill=INK))

P.append(text(60, 584, "目录", 15, weight=700, fill=MUTED))
toc = ["01 方法总览：为什么复合 + 架构", "02 训练负载为什么难缓存",
       "03 机制 A：一次读请求怎么走", "04 机制 B：bucket 与优先级",
       "05 机制 C：阈值调节与 flash 寿命", "06 关键结果"]
for i, t in enumerate(toc):
    col, row = i % 2, i // 2
    P.append(text(60 + col * 330, 610 + row * 25, t, 14, fill=INK))

# ---------------- right: two layers ----------------
rx, rw = 760, 780
P.append(rect(rx, 60, rw, 620, "#FFFFFF", LINE, 1.2, 12))
P.append(text(rx + 24, 96, "复合存储：同一份数据，两种介质各管一维", 18, weight=700))

# trainers
P.append(text(rx + 24, 140, "训练作业（DPP Readers → GPU Trainers）", 14, fill=MUTED, weight=600))
for i in range(6):
    x = rx + 30 + i * 62
    P.append(rect(x, 152, 50, 34, "#FFFFFF", INK, 1.3, 6))
    P.append(ctext(x + 25, 169, "GPU", 12, fill=INK, weight=600))

# spec card
P.append(rect(rx + 440, 132, 310, 84, ORANGE_LL, ORANGE, 1.6, 10))
P.append(text(rx + 458, 158, "作业数据集规格", 15, weight=700, fill=ORANGE))
P.append(text(rx + 458, 184, ["表分区列表 + 特征 ID 列表", "启动时就确定：知道读什么"], 13, lh=1.45))

# Shift layer
sy = 262
P.append(rect(rx + 30, sy, rw - 60, 150, BLUE_LL, BLUE, 1.8, 12))
P.append(text(rx + 50, sy + 32, "Shift：flash 缓存层（只读、非持久、无元数据）", 16, weight=700, fill=BLUE))
for i in range(6):
    x = rx + 54 + i * 116
    P.append(rect(x, sy + 52, 100, 70, "#FFFFFF", BLUE, 1.5, 8))
    P.append(ctext(x + 50, sy + 76, "Shift SN", 13, fill=BLUE, weight=700))
    P.append(ctext(x + 50, sy + 100, "DRAM + SSD", 11, fill=MUTED))
P.append(path(f"M{rx + 595},{216} C{rx + 595},{240} {rx + 560},{240} {rx + 560},{sy - 2}", ORANGE, 2, arrow=True, dash="6 4"))
P.append(text(rx + 605, 246, "规格决定准入", 13, fill=ORANGE, weight=700))
P.append(arrow(rx + 200, 190, rx + 200, sy - 2, BLUE, 2.6))
P.append(text(rx + 210, 238, "大部分 IO 由 flash 吸收", 13, fill=BLUE, weight=700))

# Tectonic layer
ty = 462
P.append(rect(rx + 30, ty, rw - 60, 186, HDD_L, HDD, 1.6, 12))
P.append(text(rx + 50, ty + 32, "Tectonic：HDD 文件系统（API、元数据、数据布局都不变）", 16, weight=700, fill=INK))
for i in range(10):
    x = rx + 54 + i * 69
    P.append(rect(x, ty + 52, 56, 100, "#FFFFFF", HDD, 1.4, 6))
    for k in range(3):
        P.append(line(x + 10, ty + 72 + k * 22, x + 46, ty + 72 + k * 22, HDD, 1.4))
P.append(text(rx + 50, ty + 174, "EB 级容量，按容量而不是按 IO 配盘", 13, fill=MUTED))
P.append(path(f"M{rx + 690},{sy + 150} L{rx + 690},{ty - 2}", HDD, 1.8, arrow=True, dash="5 4"))
P.append(text(rx + 600, ty - 14, "miss 时回源", 12, fill=MUTED, anchor="middle"))

# ---------------- bottom stat cards ----------------
cy = 712
stats = [("1.51–3.28×", "IO 吸收 · 相对 LRU flash 缓存", "三种基准负载平均", BLUE),
         ("−29%", "存储功耗 · PB 级生产集群", "相对纯 HDD 的 Tectonic", BLUE),
         ("−96%", "cache fill · 相对 CacheLib Dynamic", "不准入就不读 HDD", BLUE),
         ("2.69 vs 9.92", "相对功耗 · HDD+Flash vs 纯 HDD", "100 PB + 10 TB/s 的理想配置", INK)]
cw = (W - 120 - 3 * 20) / 4
for i, (big, lab, sub, col) in enumerate(stats):
    x = 60 + i * (cw + 20)
    P.append(rect(x, cy, cw, 128, "#FFFFFF", LINE, 1.2, 12))
    P.append(text(x + 22, cy + 52, big, 32, weight=800, fill=col))
    P.append(text(x + 22, cy + 84, lab, 15, weight=600))
    P.append(text(x + 22, cy + 110, sub, 13, fill=MUTED))

P.append(text(60, H - 22, CITE, 13, fill=FAINT))
P.append(text(W - 60, H - 22, f"00 / {TOTAL_PAGES:02d}", 15, fill=MUTED, weight=600, anchor="end"))
render("00-cover", "".join(P))
