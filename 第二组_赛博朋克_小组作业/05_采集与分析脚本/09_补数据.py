# -*- coding: utf-8 -*-
"""
09_补数据.py —— 补出汇报要用的三张明细表与一张图
输出（都在 06_分析结果/ 下）：
  - 每集字数.csv      S1/S2 每集字数、集均、集间变异系数
  - 角色提及.csv      每季每角色的提及次数、每万字频次、集中度
  - 高频词.csv        两季每万字词频与差值（Top 60）
  - fig_每集字数.png  每集字数折线
"""
import csv
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import jieba

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "02_字幕原文"
OUT = ROOT / "06_分析结果"
NAME_TABLE = Path(__file__).resolve().parent / "角色表.csv"
STOP = Path(__file__).resolve().parent / "停用词.txt"

font_manager.fontManager.addfont("C:/Windows/Fonts/msyh.ttc")
CN = font_manager.FontProperties(fname="C:/Windows/Fonts/msyh.ttc").get_name()
plt.rcParams["font.family"] = [CN]
plt.rcParams["axes.unicode_minus"] = False

CHARS = re.compile(r"[^\u4e00-\u9fffA-Za-z0-9]")  # 去掉空白与标点后的有效字符


def count_len(text):
    """有效字数：去掉空白与标点，保留汉字、字母、数字。"""
    return len(CHARS.sub("", text))
SAVE = "utf-8-sig"


def load_episodes(season):
    d = SUB / season / "clean"
    eps = sorted(p for p in d.glob("第*集.txt"))
    return [p.read_text(encoding="utf-8") for p in eps]


def write_csv(path, header, rows):
    with path.open("w", encoding=SAVE, newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def task_episode_length():
    rows, summary = [], []
    for season in ("S1", "S2"):
        texts = load_episodes(season)
        counts = [count_len(t) for t in texts]
        mean = sum(counts) / len(counts)
        cv = statistics.pstdev(counts) / mean
        for i, c in enumerate(counts, 1):
            rows.append([season, i, c])
        summary.append([season, sum(counts), len(counts), round(mean), round(cv, 2)])
    write_csv(OUT / "每集字数.csv", ["季", "集", "字数"], rows)
    write_csv(OUT / "每集字数_汇总.csv", ["季", "总字数", "集数", "集均", "集间CV"], summary)
    return rows, summary


def load_names():
    with NAME_TABLE.open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            name = (row.get("角色") or "").strip()
            if not name or name.startswith("#"):
                continue
            alias = (row.get("别名") or "").strip()
            keys = list(dict.fromkeys([name] + [a.strip() for a in alias.split("|") if a.strip()]))
            yield name, keys


def count_mentions(text, keys):
    n = 0
    for k in keys:
        if re.fullmatch(r"[A-Za-z]+", k):
            n += len(re.findall(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", text))
        else:
            n += text.count(k)
    return n


def task_character_mentions():
    names = list(load_names())
    rows, summary = [], []
    for season in ("S1", "S2"):
        text = (SUB / season / "clean" / f"{season}_全文.txt").read_text(encoding="utf-8")
        total = count_len(text)
        per10k = []
        for name, keys in names:
            n = count_mentions(text, keys)
            v = round(n / total * 10000, 2) if total else 0
            per10k.append(v)
            rows.append([season, name, n, total, round(n / total * 10000, 2)])
        used = [v for v in per10k if v > 0]
        cv = statistics.pstdev(used) / (sum(used) / len(used)) if len(used) > 1 else 0
        summary.append([season, len(used), round(cv, 2)])
        # 每万字降到 0 也写进明细，方便看“谁消失了”
    write_csv(OUT / "角色提及.csv", ["季", "角色", "提及次数", "全季字数", "每万字"], rows)
    write_csv(OUT / "角色提及_汇总.csv", ["季", "有提及角色数", "集中度CV"], summary)
    return rows, summary


def task_top_words():
    stop = set()
    if STOP.exists():
        stop = {w.strip() for w in STOP.read_text(encoding="utf-8").splitlines() if w.strip()}
    freq = {}
    totals = {}
    for season in ("S1", "S2"):
        text = (SUB / season / "clean" / f"{season}_全文.txt").read_text(encoding="utf-8")
        totals[season] = count_len(text)
        c = Counter()
        for w in jieba.cut(text):
            w = w.strip()
            if len(w) < 2 or w in stop:
                continue
            if not re.fullmatch(r"[\u4e00-\u9fff]{2,}", w):
                continue
            c[w] += 1
        freq[season] = c

    words = set(freq["S1"]) | set(freq["S2"])
    rows = []
    for w in words:
        a = round(freq["S1"].get(w, 0) / totals["S1"] * 10000, 2)
        b = round(freq["S2"].get(w, 0) / totals["S2"] * 10000, 2)
        rows.append([w, freq["S1"].get(w, 0), a, freq["S2"].get(w, 0), b, round(b - a, 2)])
    header = ["词", "S1次数", "S1每万字", "S2次数", "S2每万字", "差值"]
    by_diff = sorted(rows, key=lambda r: -abs(r[5]))[:60]
    write_csv(OUT / "高频词.csv", header, by_diff)
    by_freq = sorted(rows, key=lambda r: -(r[2] + r[4]))[:60]
    write_csv(OUT / "高频词_按频次.csv", header, by_freq)
    return by_diff


def plot_episodes(rows):
    fig, ax = plt.subplots(figsize=(10, 5.4), dpi=160)
    for season, color in (("S1", "#5B8FF9"), ("S2", "#E8684A")):
        xs = [r[1] for r in rows if r[0] == season]
        ys = [r[2] for r in rows if r[0] == season]
        ax.plot(xs, ys, marker="o", lw=2, color=color, label=f"{season}（集均 {round(sum(ys)/len(ys))} 字）")
    ax.set_xticks(range(1, 11))
    ax.set_xlabel("集")
    ax.set_ylabel("字数")
    ax.set_title("两季每集字数：S2 起伏更大（CV 0.11 → 0.20）")
    ax.grid(alpha=0.25, ls="--")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "fig_每集字数.png")
    plt.close(fig)


def main():
    ep_rows, ep_sum = task_episode_length()
    ch_rows, ch_sum = task_character_mentions()
    w_rows = task_top_words()
    plot_episodes(ep_rows)
    print("每集字数：", ep_sum)
    print("角色集中度：", ch_sum)
    print("高频词 Top60 写入，最大差值样例：", w_rows[:3])
    print("输出目录：", OUT)


if __name__ == "__main__":
    main()
