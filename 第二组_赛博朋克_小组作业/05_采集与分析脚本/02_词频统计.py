# -*- coding: utf-8 -*-
"""
02_词频统计.py
两季高频词对照，按每万字归一化。

用法：  python 02_词频统计.py
输入：  01_动画字幕/S1/clean/S1_全文.txt、S2_全文.txt（先跑 01_字幕清洗.py）
输出：  01_动画字幕/高频词.csv
"""
import csv
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
from collections import Counter
from pathlib import Path

import jieba

jieba.setLogLevel(20)

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "01_动画字幕"
STOP_FILE = Path(__file__).resolve().parent / "停用词.txt"

EXTRA_STOP = set(
    "的 了 是 在 和 与 也 就 都 而 及 其 这 那 有 我 你 他 她 它 们 个 不 没 要 会 说 上 下 里 "
    "一个 什么 怎么 我们 你们 他们 自己 现在 时候 这样 那样 因为 所以 但是 如果 就是 还是 "
    "可以 知道 觉得 已经 不是 这个 那个 这里 那里 啊 吧 呢 哦 嗯 喂 嘿 呀 嘛 咯 啦".split()
)
WORD_OK = re.compile(r"[\u4e00-\u9fffA-Za-z]")


def load_stop():
    stop = set(EXTRA_STOP)
    if STOP_FILE.exists():
        for line in STOP_FILE.read_text(encoding="utf-8-sig").splitlines():
            w = line.strip()
            if w:
                stop.add(w)
    return stop


def load_text(season):
    p = SUB / season / "clean" / f"{season}_全文.txt"
    if not p.exists():
        return None
    return p.read_text(encoding="utf-8")


def count(text, stop):
    c = Counter()
    for w in jieba.cut(text):
        w = w.strip()
        if len(w) < 2 or w in stop or not WORD_OK.search(w):
            continue
        if re.fullmatch(r"\d+", w):
            continue
        c[w] += 1
    return c


def main():
    stop = load_stop()
    texts = {s: load_text(s) for s in ("S1", "S2")}
    if not any(texts.values()):
        sys.exit("没有 S1_全文.txt / S2_全文.txt，先跑 01_字幕清洗.py")

    chars = {s: len(re.findall(r"[\u4e00-\u9fffA-Za-z0-9]", t)) if t else 0 for s, t in texts.items()}
    counts = {s: count(t, stop) if t else Counter() for s, t in texts.items()}
    print("字数：", {s: chars[s] for s in chars})

    vocab = set(counts["S1"]) | set(counts["S2"])
    rows = []
    for w in vocab:
        c1, c2 = counts["S1"][w], counts["S2"][w]
        f1 = c1 / chars["S1"] * 10000 if chars["S1"] else 0
        f2 = c2 / chars["S2"] * 10000 if chars["S2"] else 0
        rows.append({"词": w, "S1次数": c1, "S1每万字": round(f1, 2), "S2次数": c2,
                     "S2每万字": round(f2, 2), "差值": round(f2 - f1, 2)})

    rows.sort(key=lambda r: r["S1每万字"] + r["S2每万字"], reverse=True)
    out = SUB / "高频词.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["词", "S1次数", "S1每万字", "S2次数", "S2每万字", "差值"])
        w.writeheader()
        w.writerows(rows[:200])
    print(f"[输出] {out}（按合计词频取前 200，差值列看两季谁更常被说）")


if __name__ == "__main__":
    main()
