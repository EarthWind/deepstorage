"""03 · 机制 A：一次读请求的生命周期（论文 §4.2、图 6 编号路径）"""
from lib import *

P = [header("机制 A：一次读请求怎么走",
            "资格过滤 → Shift get → 命中直接返回；不准入就回“不可缓存 miss”，由客户端自己读 HDD；全部准入才由 SN 回源一次并插入缓存",
            3, "读路径")]

top, bot = 180, 800
lanes = [(60, 360, "Client Library", "#FFFFFF", INK, INK),
         (470, 660, "Shift SN", BLUE_LL, BLUE, BLUE),
         (1180, 360, "Tectonic（HDD）", HDD_L, HDD, INK)]
for x, w, t, fill, stroke, col in lanes:
    P.append(rect(x, top, w, bot - top, fill, stroke, 1.6, 12))
    P.append(text(x + 20, top + 34, t, 18, weight=700, fill=col))


def badge(x, y, s, col):
    w = estimate_width(s, 13) + 18
    return rect(x - w / 2, y - 13, w, 26, "#FFFFFF", col, 1.4, 13) + ctext(x, y, s, 13, fill=col, weight=700)


# ---------- client lane ----------
cx = 250
P.append(box(100, 230, 300, 50, "pread(file, offset, count)", 15))
P.append(arrow(cx, 280, cx, 303))
P.append(box(100, 305, 300, 60, "查 Metadata Layer", 15, sub="文件 → 若干 block 读；ACL 检查", sub_size=12))
P.append(arrow(cx, 365, cx, 393))
dy = 450
P.append(path(f"M{cx},{dy - 55} L{cx + 110},{dy} L{cx},{dy + 55} L{cx - 110},{dy} Z", INK, 1.6, fill="#FFFFFF"))
P.append(ctext(cx, dy, ["缓存资格？", "ML 流量 + 热门表"], 14, weight=600))
P.append(box(100, 700, 300, 84, "收到“不可缓存 miss”", 15, sub=["客户端自己读 HDD", "（SN 不碰 HDD、不写 flash）"], sub_size=12))

# ---------- shift lane ----------
P.append(text(490, 248, "block = 72 MiB，切成 segment = 256 KB 缓存", 13, fill=BLUE, weight=600))
for i in range(25):
    P.append(rect(490 + i * 24.8, 262, 21, 26, "#FFFFFF" if i in (5, 6, 15) else BLUE_L, BLUE, 1, 3))
P.append(text(490, 310, "白格 = 本次请求缺失的 segment", 12, fill=MUTED))
ax = 780
P.append(box(650, 420, 260, 60, "查 CacheLib", 16, stroke=BLUE, color=BLUE, sub="按 segment 查 DRAM / SSD", sub_size=12))
P.append(arrow(ax, 480, ax, 533, BLUE, 2.0))
P.append(text(ax + 10, 512, "有缺失", 12, fill=BLUE, weight=600))
ay = 590
P.append(path(f"M{ax},{ay - 55} L{ax + 130},{ay} L{ax},{ay + 55} L{ax - 130},{ay} Z", BLUE, 1.8, fill="#FFFFFF"))
P.append(ctext(ax, ay, ["缺的 segment", "全部准入吗？"], 15, weight=700, fill=BLUE))
P.append(arrow(ax, 645, ax, 670, BLUE, 2.0))
P.append(box(650, 672, 260, 44, "插入 CacheLib → 触发淘汰", 14, stroke=BLUE, color=BLUE))
P.append(arrow(ax, 716, ax, 738, BLUE, 1.6))
P.append(box(650, 740, 260, 44, "高优先级被淘汰者重插入", 13, stroke=BLUE, color=BLUE, dash="5 4"))

# ---------- tectonic lane ----------
for i in range(4):
    x = 1240 + i * 72
    P.append(rect(x, 400, 56, 100, "#FFFFFF", HDD, 1.4, 6))
    for k in range(3):
        P.append(line(x + 9, 424 + k * 24, x + 47, 424 + k * 24, HDD, 1.4))
P.append(text(1240, 526, "Chunk Store", 15, weight=700))
P.append(rect(1240, 560, 280, 220, "#FFFFFF", BLUE, 1.6, 10))
P.append(text(1258, 592, "关键设计", 15, weight=700, fill=BLUE))
P.append(text(1258, 624, ["准入判断在**读 HDD 之前**：", "只要有一个 segment 不准入，", "整个请求退回客户端，", "HDD 只读一次，flash 不写。", "回源（SN 读 HDD）只在", "全部准入时发生一次。"], 13, lh=1.55))

# ---------- numbered paths ----------
# ①a not eligible: left corner → down the left edge → along the bottom → up into Tectonic
P.append(poly_arrow([(cx - 110, dy), (80, dy), (80, 824), (1205, 824), (1205, 470), (1238, 470)], MUTED, 1.8, dash="6 4"))
P.append(badge(140, 824, "①a", MUTED))
P.append(text(170, 846 - 4, "不合格：客户端直接读 HDD", 13, fill=MUTED, weight=600))
# ①b eligible → get
P.append(arrow(cx + 110, dy, 648, dy, BLUE, 2.6))
P.append(badge(400, dy - 20, "①b", BLUE))
P.append(text(484, dy + 26, ["合格：get(blockId,", "offset, length)", "+ tags{路径, 作业 ID}"], 12, fill=BLUE, weight=600, lh=1.3))
# ②a all hit → back to client
P.append(poly_arrow([(ax, 420), (ax, 380), (422, 380)], BLUE, 2.0))
P.append(badge(560, 380, "②a", BLUE))
P.append(text(590, 370, "全部命中：返回数据", 13, fill=BLUE, weight=600))
# ②b not admitted → uncacheable miss
P.append(poly_arrow([(ax - 130, ay), (445, ay), (445, 742), (402, 742)], BLUE, 2.0))
P.append(badge(560, ay - 18, "②b ✗", BLUE))
P.append(text(484, ay + 30, ["有 segment 不准入：", "返回不可缓存 miss"], 12, fill=BLUE, weight=600))
# ③ all admitted → SN reads HDD
P.append(poly_arrow([(ax + 130, ay), (1160, ay), (1160, 420), (1238, 420)], MUTED, 2.0))
P.append(badge(980, ay - 18, "③ ✓", BLUE))
P.append(text(930, ay + 30, ["全部准入：", "SN 回源读 HDD"], 12, fill=MUTED, weight=600))
# ④ data back → insert
P.append(poly_arrow([(1238, 455), (1182, 455), (1182, 694), (912, 694)], MUTED, 2.0))
P.append(badge(1050, 694, "④", MUTED))
P.append(text(1000, 724, "数据回到 SN 并插入", 12, fill=MUTED))

P.append(footer(3))
render("03-read-path", "".join(P))
