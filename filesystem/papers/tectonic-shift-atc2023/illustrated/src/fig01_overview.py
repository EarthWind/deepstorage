"""01 · 方法总览：为什么复合（论文表 1）+ 系统架构（论文图 6、§4.1）"""
from lib import *

P = [header("方法总览：为什么复合，系统由什么组成",
            "同样的容量与带宽，HDD + flash 功耗最低；Tectonic 原封不动，前面加一圈 Shift 缓存节点，按作业规格决定准入",
            1, "Tectonic-Shift 架构")]

# ---------------- left: power design space (Table 1) ----------------
lx, ly, lw, lh = 60, 180, 430, 650
P.append(rect(lx, ly, lw, lh, PANEL, LINE, 1.2, 12))
P.append(text(lx + 22, ly + 36, "为什么复合：相对功耗（表 1）", 18, weight=700))
P.append(text(lx + 22, ly + 62, "目标 100 PB 容量 + 10 TB/s 读带宽", 14, fill=MUTED))
P.append(text(lx + 22, ly + 84, "以“HDD 只满足容量”为 1", 14, fill=MUTED))
base = ly + 512
scale = 36
bw = 92
bars = [("纯 HDD", [(9.92, HDD_L, HDD, "9.92")], "为 IO 多配 9.92 倍盘"),
        ("纯 Flash", [(6.53, BLUE_L, BLUE, "6.53")], "容量太贵"),
        ("HDD + Flash", [(1.00, HDD_L, HDD, "HDD 1.00"), (1.69, BLUE_L, BLUE, "Flash 1.69")], "低 3.69 倍")]
for i, (name, stack, note) in enumerate(bars):
    x = lx + 40 + i * 128
    y = base
    for v, fill, stroke, lab in stack:
        h = v * scale
        P.append(rect(x, y - h, bw, h, fill, stroke, 1.6, 4))
        if len(stack) > 1:
            P.append(ctext(x + bw / 2, y - h / 2, lab, 12, fill=INK, weight=600))
        y -= h
    total = sum(v for v, *_ in stack)
    P.append(ctext(x + bw / 2, y - 18, f"{total:.2f}", 20, fill=INK, weight=800))
    P.append(ctext(x + bw / 2, base + 22, name, 15, weight=700))
    P.append(ctext(x + bw / 2, base + 46, note, 12, fill=MUTED if i < 2 else INK, weight=400 if i < 2 else 700))
P.append(line(lx + 28, base, lx + lw - 28, base, INK, 1.4))
P.append(rect(lx + 22, ly + lh - 52, lw - 44, 36, "#FFFFFF", LINE, 1.0, 8))
P.append(ctext(lx + lw / 2, ly + lh - 34, "→ flash 做**无元数据、非持久的透明缓存**，不做分层", 14))

# ---------------- right: architecture ----------------
rx = 530
P.append(text(rx, 206, "系统组成（读路径）", 18, weight=700))

# training job
jx, jy, jw, jh = rx, 236, 250, 330
P.append(rect(jx, jy, jw, jh, "#FFFFFF", INK, 1.6, 12))
P.append(text(jx + 18, jy + 32, "训练作业", 17, weight=700))
P.append(box(jx + 18, jy + 52, 214, 62, "DPP Readers", 16, sub="只读所需特征的字节区间", sub_size=12))
P.append(box(jx + 18, jy + 140, 214, 72, "Client Library", 16, sub=["缓存资格过滤", "（ML 流量、热门表）"], sub_size=12))
P.append(arrow(jx + 125, jy + 114, jx + 125, jy + 138))
P.append(text(jx + 18, jy + 244, ["API 与 Tectonic 完全一致，", "用户代码零改动", "数据在不可变 sealed block 里，", "不需要缓存失效"], 12, fill=MUTED, lh=1.45))

# Shift cluster
sx, sy, sw_, sh = 930, 300, 610, 270
P.append(rect(sx, sy, sw_, sh, BLUE_LL, BLUE, 1.8, 12))
P.append(text(sx + 18, sy + 30, "Shift：flash 缓存集群", 16, weight=700, fill=BLUE))
P.append(text(sx + 18, sy + 52, "一致性哈希 hash(blockId) 选节点，完全去中心化", 12, fill=BLUE))
for i in range(4):
    x = sx + 18 + i * 148
    P.append(rect(x, sy + 70, 132, 184, "#FFFFFF", BLUE, 1.5, 10))
    P.append(ctext(x + 66, sy + 92, "Shift SN", 15, fill=BLUE, weight=700))
    P.append(box(x + 8, sy + 110, 116, 64, "Control Plane", 12, stroke=BLUE, color=BLUE, sub=["每 10 s 算", "bucket 优先级"], sub_size=10))
    P.append(box(x + 8, sy + 182, 116, 60, "CacheLib", 13, stroke=BLUE, color=BLUE, sub="DRAM + SSD", sub_size=11))

# GMS (top-right, above Shift)
gx, gy = sx + 330, 180
P.append(rect(gx, gy, 280, 84, ORANGE_LL, ORANGE, 1.6, 12))
P.append(text(gx + 16, gy + 30, "GMS：全局作业规格库", 15, weight=700, fill=ORANGE))
P.append(text(gx + 16, gy + 56, ["每个作业要读的表分区 + 特征，提交时写入"], 11))
P.append(arrow(gx + 140, gy + 84, gx + 140, sy - 2, ORANGE, 2.0, dash="6 4"))
P.append(text(gx + 150, sy - 12, "规格 → Future 信号", 12, fill=ORANGE, weight=700))

# Tectonic
tx, ty, tw, th = 930, 650, 610, 180
P.append(rect(tx, ty, tw, th, HDD_L, HDD, 1.6, 12))
P.append(text(tx + 18, ty + 30, "Tectonic 集群（不变）", 16, weight=700))
P.append(box(tx + 18, ty + 48, 210, 112, "Metadata Layer", 15, stroke=HDD, sub=["ZippyDB", "文件 → block、ACL"], sub_size=12))
P.append(rect(tx + 246, ty + 48, 346, 112, "#FFFFFF", HDD, 1.4, 10))
P.append(text(tx + 262, ty + 74, "Chunk Store（HDD）", 15, weight=700))
for i in range(7):
    x = tx + 262 + i * 46
    P.append(rect(x, ty + 90, 34, 54, HDD_L, HDD, 1.2, 4))

# ① eligible → Shift
cl_y = jy + 176
P.append(poly_arrow([(jx + jw, cl_y), (870, cl_y), (870, sy + 160), (sx - 2, sy + 160)], BLUE, 2.6))
P.append(text(jx + jw + 10, cl_y - 62, ["① 合格：", "get(blockId,", "offset, length)", "+ tags"], 12, fill=BLUE, weight=700, lh=1.3))
# ② metadata
P.append(poly_arrow([(jx + 150, jy + jh), (jx + 150, ty + 70), (tx - 2, ty + 70)], MUTED, 1.8))
P.append(text(jx + 162, ty + 58, "② 查元数据：文件 → block、ACL 检查", 12, fill=MUTED, weight=600))
# ③ not eligible / not admitted
P.append(poly_arrow([(jx + 60, jy + jh), (jx + 60, ty + 140), (tx - 2, ty + 140)], MUTED, 1.8, dash="6 4"))
P.append(text(jx + 72, ty + 128, "③ 不合格 / 不准入：客户端直接读 HDD", 12, fill=MUTED, weight=600))
# admitted: SN fills once
P.append(arrow(sx + sw_ - 120, sy + sh, sx + sw_ - 120, ty + 46, MUTED, 1.8))
P.append(text(sx + sw_ - 132, sy + sh + 40, "④ 准入：SN 回源一次并插入", 12, fill=MUTED, weight=600, anchor="end"))

P.append(footer(1))
render("01-overview", "".join(P))
