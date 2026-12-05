"""02 · 训练负载为什么难缓存（论文 §3.2，图 3–5）"""
from lib import *

P = [header("训练负载为什么难缓存",
            "复用只发生在不同的单 epoch 作业之间：行上热度幂律且多峰，列上只读热门特征的字节区间，时间上作业异步、各读一遍",
            2, "负载特征")]

cols = [(60, "行：表与分区"), (560, "列：特征"), (1060, "时间：作业")]
cw, top, ch = 480, 180, 430
for x, t in cols:
    P.append(rect(x, top, cw, ch, "#FFFFFF", LINE, 1.2, 12))
    P.append(text(x + 22, top + 36, t, 18, weight=700))

# ---- col 1: power law + multi-peak partitions ----
x0 = 60
P.append(text(x0 + 22, top + 64, "85 张表的 IO 带宽需求：幂律长尾", 14, fill=MUTED))
ax, ay, aw, ah = x0 + 40, top + 90, 400, 130
P.append(line(ax, ay + ah, ax + aw, ay + ah, INK, 1.2))
P.append(line(ax, ay, ax, ay + ah, INK, 1.2))
for i in range(28):
    v = 1 / (1 + i * 0.55) ** 1.3
    h = v * (ah - 8)
    P.append(rect(ax + 6 + i * 14, ay + ah - h, 10, h, INK if i < 3 else HDD, "none", 0, 1))
P.append(text(ax + 70, ay + 24, "少数表承担大部分 IO", 13, fill=INK, weight=600))
P.append(text(x0 + 22, top + 268, "某张热门表的日期分区：热度多峰", 14, fill=MUTED))
heat = [0.1, 0.15, 0.7, 0.8, 0.75, 0.2, 0.15, 0.6, 0.65, 0.2, 0.1, 0.3, 1.0, 0.95]
for i, v in enumerate(heat):
    P.append(rect(x0 + 40 + i * 29, top + 284, 25, 46, mix("#F3F4F6", INK, v * 0.85), "none", 0, 3))
P.append(text(x0 + 40, top + 350, "← 旧分区", 12, fill=MUTED))
P.append(text(x0 + 440, top + 350, "最新分区 →", 12, fill=MUTED, anchor="end"))
P.append(text(x0 + 22, top + 392, ["大部分 IO 来自读 ≥ 20 个分区的作业；", "几组日期区间被多个大作业共同使用"], 13, lh=1.45))

# ---- col 2: features within a file ----
x0 = 560
P.append(text(x0 + 22, top + 64, "一个 DWRF 列存文件（按特征分列）", 14, fill=MUTED))
fx, fy, fw, fh = x0 + 40, top + 84, 400, 150
P.append(rect(fx, fy, fw, fh, "#FFFFFF", INK, 1.4, 6))
hot = {0, 1, 3, 4, 6, 9, 12, 13}
n = 16
for i in range(n):
    P.append(rect(fx + 6 + i * 24.25, fy + 8, 20, fh - 16, INK if i in hot else HDD_L, "none", 0, 2))
P.append(text(fx, fy + fh + 26, "■ 热门特征（深色）≈ 一半字节，几乎承担全部 IO", 13, fill=INK, weight=600))
P.append(text(fx, fy + fh + 50, "■ 冷门特征（浅色）几乎没人读", 13, fill=MUTED))
P.append(rect(x0 + 22, top + 320, cw - 44, 86, PANEL, LINE, 1.0, 10))
P.append(text(x0 + 40, top + 352, ["→ 缓存要按**文件内的字节区间**做，", "不能整文件放进 flash（否则一半容量浪费）"], 14, lh=1.5))

# ---- col 3: job timelines ----
x0 = 1060
P.append(text(x0 + 22, top + 64, "642 个作业，一周内异步启动", 14, fill=MUTED))
import random
random.seed(7)
for i in range(11):
    s = random.uniform(0, 260)
    L = random.uniform(70, 180)
    y = top + 90 + i * 20
    P.append(rect(x0 + 40 + s, y, L, 12, HDD if i % 3 else INK, "none", 0, 3))
P.append(line(x0 + 40, top + 320, x0 + 440, top + 320, INK, 1.2))
P.append(text(x0 + 440, top + 342, "时间（一周）→", 12, fill=MUTED, anchor="end"))
P.append(text(x0 + 22, top + 380, ["每个作业跑数小时到数天，", "**每个作业只读一遍数据（单 epoch）**"], 13, lh=1.5))

# ---- bottom: consequences ----
by = 640
P.append(rect(60, by, 480, 190, "#FFFFFF", LINE, 1.2, 12))
P.append(text(82, by + 36, "scan：一次扫描冲掉缓存", 17, weight=700))
for i in range(10):
    P.append(rect(90 + i * 40, by + 60, 32, 32, HDD_L if i < 7 else INK, HDD, 1, 4))
P.append(text(510, by + 82, "缓存", 12, fill=MUTED, anchor="end"))
P.append(poly_arrow([(82, by + 116), (500, by + 116)], MUTED, 2.0))
P.append(text(82, by + 108, "深色 = 热数据；浅色 = 扫描进来的一次性数据", 11, fill=MUTED))
P.append(text(82, by + 150, ["冷门作业 PB 级顺序读，每个 block 只读一次，", "LRU 照单全收，把热数据全部挤走"], 13, lh=1.45))

P.append(rect(1060, by, 480, 190, "#FFFFFF", LINE, 1.2, 12))
P.append(text(1082, by + 36, "churn：热数据反复进出", 17, weight=700))
for i in range(6):
    P.append(rect(1090 + i * 44, by + 60, 34, 34, INK if i in (1, 4) else HDD_L, HDD, 1, 4))
P.append(path(f"M{1380},{by + 92} C{1440},{by + 92} {1440},{by + 52} {1380},{by + 56}", MUTED, 2, arrow=True))
P.append(text(1090, by + 116, "深色 = 热块，刚被淘汰又要被读", 11, fill=MUTED))
P.append(text(1082, by + 150, ["工作集 PB 级 ≫ 缓存，热块被淘汰后", "下一个作业来读时又得重新插入"], 13, lh=1.45))

P.append(rect(560, by, 480, 190, PANEL, INK, 1.6, 12))
P.append(ctext(800, by + 34, "结论", 15, fill=MUTED, weight=700))
P.append(ctext(800, by + 112, ["复用只发生在**不同的**单 epoch 作业之间", "→ 只看“最近被读过”的 LRU 会被骗",
                              "→ 要靠**准入**挡住不会被复用的数据"], 16, lh=1.6))

P.append(footer(2))
render("02-workload", "".join(P))
