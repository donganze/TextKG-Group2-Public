# -*- coding: utf-8 -*-
"""
10_补表.py —— 补出汇报要用的剩余明细表（星级、交叉、弹幕、长评、英文字轨）
口径与 07_初步分析.py 完全一致，跑完与 指标.csv 对得上。
输出（06_分析结果/）：
  星级分布.csv、交叉提及.csv、弹幕统计.csv、弹幕高频词.csv、长评主题词.csv、英文字轨统计.csv
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "03_豆瓣短评"
BILI = ROOT / "04_B站弹幕" / "raw"
SUB = ROOT / "02_字幕原文"
OUT = ROOT / "06_分析结果"
OUT.mkdir(exist_ok=True)

POS = "好 喜欢 爱 感动 神作 震撼 精彩 完美 经典 温柔 治愈 热血 打动 出色 优秀 泪 高分 值得 惊艳 绝了 最佳 动人 深刻 浪漫 真诚 燃 帅 好看 封神".split()
NEG = "烂 差 失望 无聊 崩 平庸 尴尬 敷衍 烂尾 翻车 拉胯 无语 强行 混乱 空洞 割裂 崩坏 糟糕 难看 出戏 水 削弱 争议 差评 不及格 毁 别扭 不行 难看 稀烂".split()
POS_RE = re.compile("|".join(map(re.escape, POS)))
NEG_RE = re.compile("|".join(map(re.escape, NEG)))

# 交叉分析用的角色（两季各自的主角）
CHARS = {"S1": ["大卫", "露西", "曼恩"], "S2": ["塔莉亚", "D", "罗曼", "微克"]}
SAVE = "utf-8-sig"


def read_csv(p):
    with p.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(name, header, rows):
    with (OUT / name).open("w", encoding=SAVE, newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def task_stars():
    rows, summary = [], []
    for s in ("S1", "S2"):
        data = read_csv(DB / s / "raw" / f"{s}_豆瓣短评.csv")
        stars = [int(r["星级"]) for r in data if (r.get("星级") or "").strip().isdigit()]
        cnt = Counter(stars)
        n = len(stars)
        for k in range(5, 0, -1):
            rows.append([s, k, cnt[k], round(cnt[k] / n * 100, 1)])
        summary.append([s, n, round(sum(stars) / n, 2)])
    write_csv("星级分布.csv", ["季", "星级", "条数", "占比%"], rows)
    write_csv("星级分布_汇总.csv", ["季", "短评条数", "均分"], summary)
    return summary


def task_cross():
    rows = []
    for s in ("S1", "S2"):
        data = read_csv(DB / s / "raw" / f"{s}_豆瓣短评.csv")
        pairs = [(int(r["星级"]), (r.get("短评") or "")) for r in data
                 if (r.get("星级") or "").strip().isdigit()]
        for name in CHARS[s]:
            hit = [st for st, t in pairs if name in t]
            miss = [st for st, t in pairs if name not in t]
            if not hit or not miss:
                continue
            a, b = sum(hit) / len(hit), sum(miss) / len(miss)
            rows.append([s, name, len(hit), round(a, 2), len(miss), round(b, 2), round(a - b, 2)])
    write_csv("交叉提及.csv", ["季", "角色", "提及条数", "提及均分", "未提及条数", "未提及均分", "差值"], rows)
    return rows


def task_danmaku():
    stats, tops = [], []
    for s in ("S1", "S2"):
        p = BILI / f"{s}_B站弹幕.csv"
        data = read_csv(p)
        texts = [(r.get("弹幕") or "") for r in data]
        blob = "\n".join(texts)
        pos, neg = len(POS_RE.findall(blob)), len(NEG_RE.findall(blob))
        n = len(texts)
        stats.append([s, n, pos, neg, round(neg / n * 1000, 1)])
        cnt = Counter()
        for t in texts:
            for w in re.findall(r"[\u4e00-\u9fff]{2,6}", t):
                cnt[w] += 1
        for w, c in cnt.most_common(15):
            tops.append([s, w, c])
    write_csv("弹幕统计.csv", ["季", "弹幕条数", "正向词条次", "负向词条次", "负向每千条"], stats)
    write_csv("弹幕高频词.csv", ["季", "词", "次数"], tops)
    return stats


WATCH = ["太痛", "痛", "大卫", "露西", "月球", "重锤", "曼恩", "义体",
         "不是", "就是", "没有", "这个", "为什么", "结局", "刀", "崩", "烂"]


def task_danmaku_keywords():
    rows = []
    for s_ in ("S1", "S2"):
        data = read_csv(BILI / f"{s_}_B站弹幕.csv")
        blob = "\n".join((r.get("弹幕") or "") for r in data)
        for w in WATCH:
            c = blob.count(w)
            if c:
                rows.append([s_, w, c])
    write_csv("弹幕关键词.csv", ["季", "词", "出现次数"], rows)
    return rows


def task_long_reviews():
    rows = []
    for s in ("S1", "S2"):
        data = read_csv(DB / s / "raw" / f"{s}_豆瓣长评.csv")
        blob = "\n".join((r.get("标题") or "") + " " + (r.get("摘要") or "") for r in data)
        cnt = Counter(w for w in re.findall(r"[\u4e00-\u9fff]{2,4}", blob))
        for w, c in cnt.most_common(15):
            rows.append([s, w, c])
    write_csv("长评主题词.csv", ["季", "词", "次数"], rows)
    return rows


def task_english():
    rows = []
    for s in ("S1", "S2"):
        d = SUB / s / "clean_en"
        if not d.exists():
            rows.append([s, 0, 0, 0, 0, ""])
            continue
        full = d / f"{s}_EN_全文.txt"
        files = [full] if full.exists() else sorted(d.glob("第*集.txt"))
        text = "\n".join(p.read_text(encoding="utf-8", errors="ignore") for p in files)
        words = len(re.findall(r"[A-Za-z']+", text))
        def hit(w):
            return len(re.findall(r"(?<![A-Za-z])" + w + r"(?![A-Za-z])", text))
        rows.append([s, words, hit("David"), hit("King"), hit("Capri")])
    write_csv("英文字轨统计.csv", ["季", "英文词数", "David", "King", "Capri"], rows)
    return rows


def main():
    print("星级：", task_stars())
    print("交叉：", task_cross())
    print("弹幕：", task_danmaku())
    print("弹幕关键词：", task_danmaku_keywords()[:6])
    print("长评：", len(task_long_reviews()), "行")
    print("英文：", task_english())
    print("输出：", OUT)


if __name__ == "__main__":
    main()
