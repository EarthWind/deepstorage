"""04 · 机制 B：bucket 与优先级（论文 §5.1、图 7、表 2）"""
from lib import *

P = [header("机制 B：bucket 与优先级",
            "segment 按分区目录归成 bucket；历史信号与作业规格信号取大者得到优先级，控制面每 10 秒下发“准入 / 重插入”二元策略，数据面只查表",
            4, "准入策略")]

top, ph = 180, 500


def step(x, w, n, title):
    return rect(x, top, w, ph, "#FFFFFF", LINE, 1.2, 12) + step_badge(x + 30, top + 32, n) + text(x + 54, top + 39, title, 17, weight=700)


# ---------- 1: segment → bucket ----------
x = 60
P.append(step(x, 300, 1, "segment → bucket"))
for r in range(3):
    for c in range(8):
        P.append(rect(x + 24 + c * 32, top + 70 + r * 30, 24, 22, BLUE_L, BLUE, 1, 3))
P.append(text(x + 24, top + 180, "各个 segment（256 KB）", 12, fill=MUTED))
P.append(arrow(x + 150, top + 192, x + 150, top + 236))
P.append(text(x + 160, top + 210, ["MapSegment(s)", "取所在目录"], 12, fill=MUTED, lh=1.35))
for i, nm in enumerate(["表 A / 2023-05-01", "表 A / 2023-05-02", "表 B / 2023-05-02"]):
    yy = top + 246 + i * 62
    P.append(rect(x + 24, yy, 252, 50, "#FFFFFF", INK, 1.3, 8))
    P.append(text(x + 40, yy + 22, f"bucket {i + 1}", 13, weight=700))
    P.append(text(x + 40, yy + 41, nm, 12, fill=MUTED))
P.append(text(x + 24, top + 450, ["bucket = 表分区目录：决策单元", "从海量 segment 压到少量目录"], 12, lh=1.45))

# ---------- 2: two signals ----------
x = 390
P.append(step(x, 420, 2, "两个信号：过去 vs 未来"))
# history
P.append(rect(x + 20, top + 64, 380, 190, HIST_L, HIST, 1.5, 10))
P.append(text(x + 36, top + 92, "RHW 请求历史窗口（默认 6 小时）", 15, weight=700, fill=HIST))
for i in range(12):
    P.append(rect(x + 40 + i * 28, top + 110, 22, 30, "#FFFFFF" if i % 4 else HIST, HIST, 1, 3))
P.append(text(x + 36, top + 168, "Historic = 总读取字节 / 唯一字节", 14, weight=700))
P.append(text(x + 36, top + 194, ["≈ 过去这段时间每个字节被读了几遍", "需要先被读过，才能有分数"], 12, fill=MUTED, lh=1.45))
# future
P.append(rect(x + 20, top + 270, 380, 210, ORANGE_LL, ORANGE, 1.5, 10))
P.append(text(x + 36, top + 298, "GMS 作业规格库", 15, weight=700, fill=ORANGE))
jobs = [("J1", "规格含该分区，未读到", "✓"), ("J2", "规格含该分区，正在读", "✓"), ("J3", "已读完该分区", "✗")]
for i, (j, d, m) in enumerate(jobs):
    yy = top + 314 + i * 40
    P.append(rect(x + 36, yy, 348, 32, "#FFFFFF", ORANGE, 1.1, 6))
    P.append(text(x + 50, yy + 21, j, 13, weight=700, fill=ORANGE))
    P.append(text(x + 84, yy + 21, d, 13, fill=INK if m == "✓" else MUTED))
    P.append(text(x + 364, yy + 22, m, 16, weight=700, anchor="end"))
P.append(text(x + 36, top + 462, "Future = 还会读它的活跃作业数（此例 = 2）", 14, weight=700))

# ---------- 3: hybrid ----------
x = 840
P.append(step(x, 260, 3, "Shift 控制面"))
P.append(rect(x + 20, top + 160, 220, 170, BLUE_LL, BLUE, 1.8, 12))
P.append(ctext(x + 130, top + 200, "Hybrid", 20, weight=800, fill=BLUE))
P.append(ctext(x + 130, top + 244, "= max(Historic,", 16, weight=600))
P.append(ctext(x + 130, top + 272, "Future)", 16, weight=600))
P.append(ctext(x + 130, top + 306, "预计每个 segment 还会被读几次", 11, fill=MUTED))
P.append(poly_arrow([(x - 30, top + 160), (x + 4, top + 160), (x + 4, top + 210), (x + 18, top + 210)], HIST, 2.0))
P.append(poly_arrow([(x - 30, top + 380), (x + 4, top + 380), (x + 4, top + 290), (x + 18, top + 290)], ORANGE, 2.0))
P.append(text(x + 20, top + 380, ["也可单独用 Historic 或", "Future 作为优先级"], 12, fill=MUTED, lh=1.45))
P.append(text(x + 20, top + 440, ["每 10 秒为所有 bucket", "重算一次，下发二元策略"], 12, fill=INK, weight=600, lh=1.45))

# ---------- 4: decisions ----------
x = 1140
P.append(step(x, 400, 4, "数据面只查表"))
P.append(arrow(x - 38, top + 245, x - 2, top + 245, BLUE, 2.4))
# miss path
P.append(text(x + 22, top + 82, "miss 时：准不准入？", 14, weight=700))
P.append(path(f"M{x + 130},{top + 100} L{x + 230},{top + 150} L{x + 130},{top + 200} L{x + 30},{top + 150} Z", BLUE, 1.6, fill="#FFFFFF"))
P.append(ctext(x + 130, top + 150, ["优先级 ≥", "AdmitThreshold？"], 13, weight=600))
P.append(poly_arrow([(x + 230, top + 150), (x + 262, top + 150), (x + 262, top + 118), (x + 278, top + 118)], INK, 1.6))
P.append(poly_arrow([(x + 230, top + 150), (x + 262, top + 150), (x + 262, top + 182), (x + 278, top + 182)], INK, 1.6))
P.append(chip(x + 280, top + 100, 100, 36, "✓ 准入", fill="#FFFFFF", stroke=INK, size=14, weight=700))
P.append(chip(x + 280, top + 164, 100, 36, "✗ 拒绝", fill="#FFFFFF", stroke=INK, size=14, weight=700))
P.append(line(x + 20, top + 245, x + 380, top + 245, LINE, 1.4, dash="6 5"))
# eviction path
P.append(text(x + 22, top + 282, "淘汰时：要不要重插入？", 14, weight=700))
P.append(box(x + 22, top + 300, 86, 50, "segment", 12, sub="被淘汰", sub_size=12))
P.append(arrow(x + 108, top + 325, x + 128, top + 325))
P.append(path(f"M{x + 200},{top + 285} L{x + 270},{top + 325} L{x + 200},{top + 365} L{x + 130},{top + 325} Z", BLUE, 1.6, fill="#FFFFFF"))
P.append(ctext(x + 200, top + 325, ["≥ Reinsert", "Threshold？"], 12, weight=600))
P.append(poly_arrow([(x + 270, top + 325), (x + 290, top + 325), (x + 290, top + 300), (x + 298, top + 300)], INK, 1.6))
P.append(poly_arrow([(x + 270, top + 325), (x + 290, top + 325), (x + 290, top + 352), (x + 298, top + 352)], INK, 1.6))
P.append(chip(x + 300, top + 284, 84, 32, "✓ 重插入", fill="#FFFFFF", stroke=INK, size=13, weight=700))
P.append(chip(x + 300, top + 336, 84, 32, "✗ 丢弃", fill="#FFFFFF", stroke=INK, size=13, weight=700))
P.append(text(x + 22, top + 410, ["ReinsertThreshold = AdmitThreshold + 1", "（重插入门槛更高，被拒的数据不会被重插入）"], 12, fill=MUTED, lh=1.5))

# ---------- bottom: worked example ----------
ey = 700
P.append(rect(60, ey, W - 120, 140, PANEL, LINE, 1.2, 12))
P.append(text(82, ey + 32, "示例（数值为示意）：AdmitThreshold = 2，ReinsertThreshold = 3", 15, weight=700))
cols = ["bucket", "Historic", "Future", "Hybrid", "miss 时", "淘汰时"]
rows = [["表 A / 05-01（新分区，还没人读）", "0", "3", "3", "✓ 准入", "✓ 重插入"],
        ["表 A / 05-02（读过一遍，后续作业还要读）", "1.6", "2", "2", "✓ 准入", "✗ 丢弃"],
        ["表 B / 05-02（冷门作业扫描）", "1.0", "0", "1.0", "✗ 拒绝", "—"]]
cx_ = [82, 520, 640, 760, 900, 1060]
for i, c in enumerate(cols):
    col = HIST if c == "Historic" else ORANGE if c == "Future" else BLUE if c == "Hybrid" else MUTED
    P.append(text(cx_[i], ey + 60, c, 13, fill=col, weight=700))
for r, row in enumerate(rows):
    for i, v in enumerate(row):
        P.append(text(cx_[i], ey + 86 + r * 22, v, 13, weight=700 if i == 3 else 400))
P.append(text(1220, ey + 72, ["第 1 行：只有 Future 能在第一次", "读之前就把它收进来；", "第 3 行：scan 被准入挡在门外"], 12, fill=INK, lh=1.5))

P.append(footer(4))
render("04-bucket-priority", "".join(P))
