"""06 · 关键结果：策略评估（§6.1 图 8、表 3）+ 生产效果（§6.2 图 10）"""
from lib import *

P = [header("关键结果：准入策略比 LRU 多吸收 1.51–3.28× IO，生产省 29% 存储功耗",
            "基准评估：6 节点 Shift 集群，三种由生产 trace 缩小的负载；生产评估：PB 级集群 9 小时 trace，以“功耗持平点”为 1",
            6, "评估")]

# ---------- left: benchmark ----------
lx, ly, lw, lh = 60, 180, 780, 660
P.append(rect(lx, ly, lw, lh, "#FFFFFF", LINE, 1.2, 12))
P.append(text(lx + 22, ly + 36, "三种负载平均 IO 吸收（相对 LRU = 1）", 18, weight=700))
bars = [("LRU", 1.00, HDD), ("FIFO", 1.31, HDD), ("Historic", 1.51, HIST), ("Future", 3.28, ORANGE), ("Hybrid", 1.67, BLUE)]
base, sc = ly + 300, 70
for i, (n, v, c) in enumerate(bars):
    x = lx + 60 + i * 96
    h = v * sc
    P.append(rect(x, base - h, 62, h, c, c, 1, 3))
    P.append(ctext(x + 31, base - h - 16, f"{v:.2f}", 16, weight=800))
    P.append(ctext(x + 31, base + 20, n, 13, fill=MUTED, weight=600))
P.append(line(lx + 40, base, lx + 540, base, INK, 1.2))
P.append(text(lx + 560, ly + 84, ["灰 = baseline", "深灰 = 只看历史", "橙 = 只看作业规格", "蓝 = 二者取大"], 13, fill=MUTED, lh=1.7))
# per-workload table
ty = ly + 352
P.append(text(lx + 22, ty, "分负载（相对 LRU）", 14, weight=700, fill=MUTED))
hdr = ["负载", "FIFO", "Historic", "Future", "Hybrid"]
xs = [lx + 22, lx + 230, lx + 330, lx + 450, lx + 570]
cols = [MUTED, MUTED, HIST, ORANGE, BLUE]
for i, h in enumerate(hdr):
    P.append(text(xs[i], ty + 30, h, 13, weight=700, fill=cols[i]))
rows = [("Synchronized：作业同时读同一批分区", ["1.01", "2.01", "2.27", "**2.32**"]),
        ("Pipelined：作业错峰读重叠分区", ["1.86", "0.80", "**5.84**", "0.99"]),
        ("Sequential：作业排队依次读", ["1.06", "1.71", "1.74", "1.69"])]
for r, (name, vals) in enumerate(rows):
    y = ty + 58 + r * 26
    P.append(text(xs[0], y, name.split("：")[0], 13, weight=600))
    for i, v in enumerate(vals):
        P.append(text(xs[i + 1], y, v, 13))
# pipelined explainer
ey = ty + 152
P.append(rect(lx + 22, ey, lw - 44, 136, PANEL, LINE, 1.0, 10))
P.append(text(lx + 40, ey + 28, "为什么 Pipelined 里 Future 5.84、Hybrid 只有 0.99", 14, weight=700))
jobs = [("J1", ["P1", "P2", "P3"]), ("J2", ["P2", "P3"]), ("J3", ["P3"])]
for j, (nm, ps) in enumerate(jobs):
    y = ey + 44 + j * 28
    P.append(text(lx + 40, y + 16, nm, 12, weight=700))
    for k, p_ in enumerate(ps):
        off = 3 - len(ps)
        x = lx + 74 + (k + off) * 50
        P.append(chip(x, y, 44, 22, p_, fill=ORANGE_L if p_ == "P3" else HDD_L, stroke=ORANGE if p_ == "P3" else HDD, size=12))
P.append(text(lx + 250, ey + 60, ["P3 三个作业都要读，最值得缓存。", "Future 从规格里提前知道，首次读就收；",
                                  "Historic 要等 P3 被读过才收；Hybrid 因 P2 历史上很热",
                                  "一直收 P2，把 P3 挤出缓存：取 max 时历史误报压过了未来判断。"], 12, lh=1.5))

# ---------- right: production ----------
rx, rw = 870, 670
P.append(rect(rx, ly, rw, lh, "#FFFFFF", LINE, 1.2, 12))
P.append(text(rx + 22, ly + 36, "生产集群（PB 级，9 小时 trace）", 18, weight=700))
P.append(rect(rx + 22, ly + 56, rw - 44, 96, BLUE_LL, BLUE, 1.6, 10))
P.append(text(rx + 44, ly + 112, "−29%", 44, weight=800, fill=BLUE))
P.append(text(rx + 210, ly + 94, "存储功耗（相对纯 HDD 的 Tectonic）", 15, weight=700))
P.append(text(rx + 210, ly + 122, "Shift Hybrid，最小阈值 3.0，不开重插入", 13, fill=MUTED))
# schematic chart
cx0, cy0, cw, ch = rx + 70, ly + 200, rw - 120, 280
P.append(line(cx0, cy0 + ch, cx0 + cw, cy0 + ch, INK, 1.2))
P.append(line(cx0, cy0, cx0, cy0 + ch, INK, 1.2))
P.append(text(cx0 - 10, cy0 - 10, "IO 吸收", 12, fill=MUTED, anchor="start"))
P.append(text(cx0 + cw, cy0 + ch + 22, "时间（9 小时）→", 12, fill=MUTED, anchor="end"))
y1 = cy0 + ch * 0.55
P.append(line(cx0, y1, cx0 + cw, y1, INK, 1.4, dash="7 5"))
P.append(text(cx0 + cw, y1 - 8, "功耗持平点 = 1", 12, weight=700, anchor="end"))
import math
pts_s = " ".join(f"{cx0 + i * cw / 60:.1f},{y1 - ch * (0.18 + 0.12 * math.sin(i / 4.0) + 0.06 * math.sin(i / 1.7)) :.1f}" for i in range(61))
pts_e = " ".join(f"{cx0 + i * cw / 60:.1f},{y1 + ch * (0.22 + 0.04 * math.sin(i / 3.0)):.1f}" for i in range(61))
pts_a = " ".join(f"{cx0 + i * cw / 60:.1f},{cy0 + ch - 4:.1f}" for i in range(61))
P.append(f'<polyline points="{pts_s}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
P.append(f'<polyline points="{pts_e}" fill="none" stroke="{HDD}" stroke-width="2.4"/>')
P.append(f'<polyline points="{pts_a}" fill="none" stroke="{HDD}" stroke-width="2" stroke-dasharray="4 4"/>')
P.append(text(cx0 + 12, y1 - ch * 0.36, "Shift Hybrid：大部分时间高于持平点", 13, fill=BLUE, weight=700))
P.append(text(cx0 + 12, y1 + ch * 0.22 + 26, "Expert 手调（只放高 IOPS 表）：省不了电", 13, fill=MUTED, weight=600))
P.append(text(cx0 + 12, cy0 + ch - 12, "不加准入（Admit All）：IO 吸收接近 0", 12, fill=MUTED))
P.append(text(rx + 22, ly + 520, "曲线为示意，只表达相对位置；实际曲线见论文图 10", 12, fill=FAINT))
P.append(text(rx + 22, ly + 560, ["高于持平点 = flash 吸收的 IO 足以抵消它自己的功耗；", "手调规则在生产负载下反而得不偿失"], 13, lh=1.55))

P.append(footer(6))
render("06-results", "".join(P))
