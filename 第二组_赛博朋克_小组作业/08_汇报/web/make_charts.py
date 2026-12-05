# -*- coding: utf-8 -*-
"""make_charts.py —— 为网页版汇报出 4 张图（matplotlib）"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

BASE = Path(r"C:\Users\donganze\Desktop\第二组_赛博朋克_小组作业")
ANA = BASE / "06_分析结果"
OUT = BASE / "08_汇报" / "web" / "images"
OUT.mkdir(parents=True, exist_ok=True)

font_manager.fontManager.addfont("C:/Windows/Fonts/msyh.ttc")
CN = font_manager.FontProperties(fname="C:/Windows/Fonts/msyh.ttc").get_name()
plt.rcParams["font.family"] = [CN]
plt.rcParams["axes.unicode_minus"] = False
BLUE, RED, GRAY = "#3D6AE0", "#E05A3C", "#8A94A6"


def read(name):
    with (ANA / name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / name, dpi=170, facecolor="white")
    plt.close(fig)
    print("出图", name)


# 1 每集字数
ep = read("每集字数.csv")
fig, ax = plt.subplots(figsize=(9, 5))
for season, color in (("S1", BLUE), ("S2", RED)):
    xs = [int(r["集"]) for r in ep if r["季"] == season]
    ys = [int(r["字数"]) for r in ep if r["季"] == season]
    ax.plot(xs, ys, marker="o", lw=2.2, color=color,
            label=f"{season} 集均 {round(sum(ys)/len(ys))} 字")
ax.set_xticks(range(1, 11))
ax.set_xlabel("集")
ax.set_ylabel("字数")
ax.grid(alpha=0.25, ls="--")
ax.legend(frameon=False)
ax.set_title("每集字数：S2 起伏更大（CV 0.11 → 0.20）", fontsize=13)
save(fig, "chart-episodes.png")

# 2 高频词两季对比
WANT = ["大卫", "塔莉亚", "露西", "曼恩", "芯片", "军用", "维达", "罗曼", "精神病"]
freq = {r["词"]: r for r in read("高频词.csv")}
picked = [w for w in WANT if w in freq]
fig, ax = plt.subplots(figsize=(9, 5))
idx = range(len(picked))
ax.bar([i - 0.2 for i in idx], [float(freq[w]["S1每万字"]) for w in picked], 0.4, color=BLUE, label="S1 每万字")
ax.bar([i + 0.2 for i in idx], [float(freq[w]["S2每万字"]) for w in picked], 0.4, color=RED, label="S2 每万字")
ax.set_xticks(list(idx))
ax.set_xticklabels(picked)
ax.grid(axis="y", alpha=0.25, ls="--")
ax.legend(frameon=False)
ax.set_title("高频词：人的名字在退，零件和厂牌在进", fontsize=13)
save(fig, "chart-words.png")

# 3 星级分布
stars = read("星级分布.csv")
fig, ax = plt.subplots(figsize=(9, 5))
cats = [5, 4, 3, 2, 1]
w = 0.38
for k, (season, color) in enumerate((("S1", BLUE), ("S2", RED))):
    vals = [int(next(r["条数"] for r in stars if r["季"] == season and int(r["星级"]) == c)) for c in cats]
    ax.bar([i + (k - 0.5) * w for i in range(len(cats))], vals, w, color=color, label=season)
ax.set_xticks(range(len(cats)))
ax.set_xticklabels([f"{c} 星" for c in cats])
ax.grid(axis="y", alpha=0.25, ls="--")
ax.legend(frameon=False)
ax.set_title("豆瓣短评星级：五星 48 → 6，均分 3.76 → 2.78", fontsize=13)
save(fig, "chart-stars.png")

# 4 交叉提及
cross = read("交叉提及.csv")
fig, ax = plt.subplots(figsize=(9, 5))
labels = [f'{r["季"]}·{r["角色"]}' for r in cross]
hit = [float(r["提及均分"]) for r in cross]
miss = [float(r["未提及均分"]) for r in cross]
idx = range(len(labels))
ax.bar([i - 0.2 for i in idx], hit, 0.4, color=BLUE, label="提到该角色")
ax.bar([i + 0.2 for i in idx], miss, 0.4, color=GRAY, label="没提到")
ax.set_xticks(list(idx))
ax.set_xticklabels([f'{r["季"]}\n{r["角色"]}' for r in cross], fontsize=9)
ax.set_ylim(2, 5)
ax.grid(axis="y", alpha=0.25, ls="--")
ax.legend(frameon=False)
ax.set_title("提到谁，均分就不一样（S1 加分，S2 提 D 反而更低）", fontsize=13)
save(fig, "chart-cross.png")


# 5 弹幕负向
import csv as _csv
dan = list(_csv.DictReader((BASE / "06_分析结果" / "弹幕统计.csv").open(encoding="utf-8-sig")))
fig, ax = plt.subplots(figsize=(8, 4.2))
labels = [r["季"] for r in dan]
vals = [float(r["负向每千条"]) for r in dan]
bars = ax.bar(labels, vals, 0.45, color=[BLUE, RED])
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.6, f"{v}", ha="center", fontsize=13)
ax.set_ylim(0, 30)
ax.set_ylabel("负向词 / 千条")
ax.grid(axis="y", alpha=0.25, ls="--")
ax.set_title("弹幕负向词密度：13.2 → 25.1", fontsize=13)
save(fig, "chart-danmaku.png")

# 6 长评主题词（Top10 两季对比）
lr = list(_csv.DictReader((BASE / "06_分析结果" / "长评主题词.csv").open(encoding="utf-8-sig")))
from collections import OrderedDict
top_words = []
for r in lr:
    if r["季"] == "S1" and r["词"] not in top_words:
        top_words.append(r["词"])
    if len(top_words) >= 10:
        break
m1 = {r["词"]: int(r["次数"]) for r in lr if r["季"] == "S1"}
m2 = {r["词"]: int(r["次数"]) for r in lr if r["季"] == "S2"}
fig, ax = plt.subplots(figsize=(8.4, 4.6))
idx = range(len(top_words))
ax.bar([i - 0.2 for i in idx], [m1.get(w, 0) for w in top_words], 0.4, color=BLUE, label="S1 长评")
ax.bar([i + 0.2 for i in idx], [m2.get(w, 0) for w in top_words], 0.4, color=RED, label="S2 长评")
ax.set_xticks(list(idx)); ax.set_xticklabels(top_words, fontsize=9)
ax.grid(axis="y", alpha=0.25, ls="--"); ax.legend(frameon=False)
ax.set_title("长评主题词（S1 前 10 词在两季的次数）", fontsize=12)
save(fig, "chart-longreviews.png")
