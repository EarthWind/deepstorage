"""05 · 机制 C：阈值调节与 flash 寿命（论文 §5.1、§6.1 图 9）"""
from lib import *

P = [header("机制 C：阈值调节与 flash 寿命",
            "PID 反馈环按 flash 写入速率自动抬降准入阈值；判断发生在读 HDD 之前，所以被拒的数据既不写 flash，也不白读 HDD",
            5, "写入控制")]

# ---------- left: PID loop ----------
lx, ly, lw, lh = 60, 180, 640, 660
P.append(rect(lx, ly, lw, lh, "#FFFFFF", LINE, 1.2, 12))
P.append(text(lx + 22, ly + 36, "反馈环：把 flash 写入压在耐久上限以下", 18, weight=700))
cx, cy, R = lx + 320, ly + 300, 205
P.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{BLUE_L}" stroke-width="22"/>')
nodes = [(-90, "观测 flash 写入速率", "准入 + 重插入"),
         (0, "与耐久上限比较", "如每节点 100 MB/s"),
         (90, "PID 控制器", "误差 → 阈值调整量"),
         (180, "更新准入阈值", "max(最小阈值, PID 输出)")]
import math
pts = []
for ang, a, b in nodes:
    rad = math.radians(ang)
    x, y = cx + R * math.cos(rad), cy + R * math.sin(rad)
    pts.append((x, y))
    P.append(rect(x - 100, y - 34, 200, 68, "#FFFFFF", BLUE, 1.6, 10))
    P.append(ctext(x, y - 10, a, 15, fill=BLUE, weight=700))
    P.append(ctext(x, y + 14, b, 12, fill=MUTED))
for k in range(4):
    a0 = math.radians(-90 + k * 90 + 24)
    a1 = math.radians(-90 + (k + 1) * 90 - 24)
    x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
    x1, y1 = cx + R * math.cos(a1), cy + R * math.sin(a1)
    P.append(path(f"M{x0:.1f},{y0:.1f} A{R},{R} 0 0 1 {x1:.1f},{y1:.1f}", BLUE, 2.4, arrow=True))
P.append(ctext(cx, cy - 14, ["写多了", "→ 抬高阈值"], 16, weight=700))
P.append(ctext(cx, cy + 40, "写少了 → 降低", 13, fill=MUTED, weight=600))
P.append(rect(lx + 22, ly + lh - 104, lw - 44, 84, PANEL, LINE, 1.0, 10))
P.append(text(lx + 40, ly + lh - 74, ["**最小阈值 > 1**：预计至少还会被再读一次的数据才进来（生产用 3.0）",
                                      "只调 AdmitThreshold；ReinsertThreshold 固定比它高 1，优先保准入"], 13, lh=1.6))

# ---------- right top: where the rejection happens ----------
rx, rw = 740, 800
P.append(rect(rx, 180, rw, 380, "#FFFFFF", LINE, 1.2, 12))
P.append(text(rx + 22, 216, "拒绝发生在哪一步：读 HDD 之前还是之后", 18, weight=700))


def dia(x, y, w, t, col):
    return path(f"M{x},{y} L{x + w / 2},{y - 30} L{x + w},{y} L{x + w / 2},{y + 30} Z", col, 1.6, fill="#FFFFFF") + ctext(x + w / 2, y, t, 13, weight=600)


def chain(y, items, col, fill):
    s, x = [], rx + 22
    for i, t in enumerate(items):
        w = estimate_width(t, 14) + 30
        s.append(rect(x, y - 24, w, 48, fill, col, 1.4, 8) + ctext(x + w / 2, y, t, 14, weight=600))
        s.append(arrow(x + w + 2, y, x + w + 24, y, col, 1.6))
        x += w + 26
    return "".join(s), x


# Dynamic
y1 = 300
P.append(text(rx + 22, 258, "CacheLib Dynamic（baseline）", 15, weight=700))
c, x = chain(y1, ["miss", "读 HDD", "进 DRAM"], HDD, HDD_L)
P.append(c)
P.append(dia(x, y1, 190, "随机拒写 flash？", HDD))
P.append(arrow(x + 190, y1, x + 222, y1, INK, 1.6))
P.append(chip(x + 224, y1 - 18, 110, 36, "✗ 丢掉", fill="#FFFFFF", stroke=INK, size=14, weight=700))
P.append(text(rx + 22, 362, "被拒的数据已经从 HDD 读过一次：这次 HDD 读白做了", 13, fill=MUTED))
P.append(line(rx + 22, 392, rx + rw - 22, 392, LINE, 1.2, dash="6 5"))
# Shift
y2 = 470
P.append(text(rx + 22, 428, "Shift 准入", 15, weight=700, fill=BLUE))
c, x = chain(y2, ["miss"], BLUE, BLUE_LL)
P.append(c)
P.append(dia(x, y2, 240, "bucket 优先级 ≥ 阈值？", BLUE))
xe = x + 240
P.append(poly_arrow([(xe, y2), (xe + 24, y2), (xe + 24, y2 - 24), (xe + 44, y2 - 24)], INK, 1.6))
P.append(poly_arrow([(xe, y2), (xe + 24, y2), (xe + 24, y2 + 24), (xe + 44, y2 + 24)], INK, 1.6))
P.append(chip(xe + 46, y2 - 40, 250, 32, "✗ 回不可缓存 miss（不读 HDD）", fill="#FFFFFF", stroke=INK, size=13, weight=700))
P.append(chip(xe + 46, y2 + 8, 250, 32, "✓ SN 读 HDD → 进缓存", fill="#FFFFFF", stroke=INK, size=13, weight=700))
P.append(text(rx + 22, 536, "不准入就直接回 miss：SN 不读 HDD、不写 flash，由客户端读一次", 13, fill=MUTED))

# ---------- right bottom: Figure 9 numbers ----------
by = 590
P.append(rect(rx, by, rw, 250, "#FFFFFF", LINE, 1.2, 12))
P.append(text(rx + 22, by + 34, "同样 100 MB/s 写入上限（Synchronized 负载，相对 Dynamic = 1）", 15, weight=700))
bars = [("Dynamic", 1.00, HDD, "1.00"), ("Reject First", 1.51, HDD, "1.51"), ("Admit All*", 2.66, HDD, "2.66"),
        ("Historic", 2.14, HIST, "2.14"), ("Future", 3.07, ORANGE, "3.07"), ("Hybrid", 2.99, BLUE, "2.99")]
base, sc = by + 200, 40
for i, (n, v, c, lab) in enumerate(bars):
    x = rx + 40 + i * 78
    h = v * sc
    P.append(rect(x, base - h, 50, h, c, c, 1, 3))
    P.append(ctext(x + 25, base - h - 14, lab, 13, weight=700))
    P.append(ctext(x + 25, base + 18, n, 11, fill=MUTED))
P.append(line(rx + 30, base, rx + 510, base, INK, 1.2))
P.append(text(rx + 40, by + 62, "IO 吸收", 12, fill=MUTED, weight=600))
P.append(rect(rx + 540, by + 58, 236, 172, PANEL, LINE, 1.0, 10))
P.append(text(rx + 556, by + 96, "−96%", 30, weight=800, fill=BLUE))
P.append(text(rx + 556, by + 122, "cache fill（HDD 回源读）", 13, weight=600))
P.append(text(rx + 556, by + 156, ["Shift 各策略写入量", "与 Dynamic 持平（±5%）", "*Admit All 写入是 10.38×，超限"], 12, fill=MUTED, lh=1.45))

P.append(footer(5))
render("05-threshold-endurance", "".join(P))
