# -*- coding: utf-8 -*-
"""
07_初步分析.py
把四份数据拉到一张表上，出两季对照的初步指标。

用法：  python 07_初步分析.py
输出：  07_分析/初步分析.md（人看）、07_分析/指标.csv（表）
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

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "01_动画字幕"
DB = ROOT / "02_豆瓣短评"
BILI = ROOT / "06_B站评论" / "raw"
OUT = ROOT / "07_分析"
SEASONS = ("S1", "S2")

POS = "好 喜欢 爱 感动 神作 震撼 精彩 完美 经典 温柔 治愈 热血 打动 出色 优秀 泪 高分 值得 惊艳 绝了 最佳 动人 深刻 浪漫 真诚 燃 帅 好看 封神".split()
NEG = "烂 差 失望 无聊 崩 平庸 尴尬 敷衍 烂尾 翻车 拉胯 无语 强行 混乱 空洞 割裂 崩坏 糟糕 难看 出戏 水 削弱 争议 差评 不及格 毁 别扭 不行 难看 稀烂".split()
POS_RE = re.compile("|".join(map(re.escape, POS)))
NEG_RE = re.compile("|".join(map(re.escape, NEG)))


def read_csv(p):
    with p.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def text(season):
    p = SUB / season / "clean" / f"{season}_全文.txt"
    return p.read_text(encoding="utf-8") if p.exists() else ""


def polarity(s):
    return len(POS_RE.findall(s)), len(NEG_RE.findall(s))


def main():
    OUT.mkdir(exist_ok=True)
    L = []
    w = L.append
    metrics = []

    w("# 初步分析：两季对照\n")
    w(f"数据：字幕两季各 10 集、豆瓣短评 120×2、豆瓣长评 40×2、B 站弹幕 2129/1836（2026-11-27 采集）\n")

    # ---------- 1. 结构面 ----------
    w("## 一、文本结构：戏份与人物\n")
    ep = read_csv(SUB / "每集统计.csv")
    for s in SEASONS:
        rows = [r for r in ep if r["季"] == s]
        chars = [int(r["台词字数"]) for r in rows]
        w(f"- {s}：{len(rows)} 集，共 {sum(chars)} 字，集均 {statistics.mean(chars):.0f} 字，"
          f"集间波动 {statistics.pstdev(chars)/statistics.mean(chars):.2f}（变异系数）")
        metrics.append(("集均字数", s, round(statistics.mean(chars))))

    mentions = read_csv(SUB / "角色提及.csv")
    for s in SEASONS:
        key = f"{s}次数"
        rows = sorted([r for r in mentions if int(r[key]) > 0],
                      key=lambda r: int(r[key]), reverse=True)
        vals = [int(r[key]) for r in rows]
        cv = statistics.pstdev(vals) / statistics.mean(vals) if len(vals) > 1 else 0
        w(f"\n**{s} 人物提及**（{len(rows)} 人，集中度系数 {cv:.2f}）\n")
        w("| 角色 | 次数 | 每万字 |")
        w("| --- | --- | --- |")
        for r in rows[:6]:
            w(f"| {r['角色']} | {r[key]} | {r[s + '每万字']} |")
            metrics.append((f"提及-{r['角色']}", s, int(r[key])))

    # ---------- 2. 评价面 ----------
    w("\n## 二、评价面：星级与情感\n")
    for s in SEASONS:
        rows = read_csv(DB / s / "raw" / f"{s}_豆瓣短评.csv")
        rated = [int(r["星级"]) for r in rows if r["星级"]]
        dist = {k: sum(1 for x in rated if x == k) for k in (5, 4, 3, 2, 1)}
        avg = statistics.mean(rated)
        pos = neg = 0
        for r in rows:
            p, n = polarity(r["短评"])
            pos += p
            neg += n
        w(f"- {s} 短评 {len(rows)} 条，均 {avg:.2f} 星，分布 {dist}；"
          f"情感词 正 {pos} / 负 {neg}，每百条负向 {neg/len(rows)*100:.0f}")
        metrics.append(("豆瓣均分", s, round(avg, 2)))
        metrics.append(("负向词每百条", s, round(neg / len(rows) * 100, 1)))

    # 角色 × 评分
    w("\n**评论里提到谁，打分如何**\n")
    w("| 季 | 角色 | 提及评论数 | 提及者均分 | 未提及者均分 |")
    w("| --- | --- | --- | --- | --- |")
    names = {"S1": ["大卫", "露西", "曼恩"], "S2": ["塔莉亚", "D", "罗曼", "微克"]}
    for s in SEASONS:
        rows = read_csv(DB / s / "raw" / f"{s}_豆瓣短评.csv")
        rated = [r for r in rows if r["星级"]]
        for nm in names[s]:
            hit = [int(r["星级"]) for r in rated if nm in r["短评"]]
            miss = [int(r["星级"]) for r in rated if nm not in r["短评"]]
            if not hit:
                continue
            w(f"| {s} | {nm} | {len(hit)} | {statistics.mean(hit):.2f} | "
              f"{statistics.mean(miss):.2f} |")
            metrics.append((f"提及{nm}均分", s, round(statistics.mean(hit), 2)))

    # 长评标题/摘要关键词
    w("\n**长评高频词（标题＋摘要，各 40 条）**\n")
    for s in SEASONS:
        rows = read_csv(DB / s / "raw" / f"{s}_豆瓣长评.csv")
        blob = " ".join(r["标题"] + " " + r["摘要"] for r in rows)
        import jieba
        jieba.setLogLevel(20)
        c = Counter(x for x in jieba.cut(blob) if len(x) > 1)
        w(f"- {s}：" + "、".join(f"{k}({v})" for k, v in c.most_common(12)))

    # ---------- 3. 弹幕 ----------
    w("\n## 三、B 站弹幕：观众即时反应\n")
    for s in SEASONS:
        p = BILI / f"{s}_B站弹幕.csv"
        if not p.exists():
            continue
        rows = read_csv(p)
        blob = " ".join(r["弹幕"] for r in rows)
        pos = len(POS_RE.findall(blob))
        neg = len(NEG_RE.findall(blob))
        import jieba
        jieba.setLogLevel(20)
        c = Counter(x for x in jieba.cut(blob) if len(x) > 1)
        w(f"- {s}：{len(rows)} 条，正 {pos} / 负 {neg} 每千条，"
          f"高频：" + "、".join(f"{k}({v})" for k, v in c.most_common(10)))
        metrics.append(("弹幕负向每千条", s, round(neg / len(rows) * 1000, 1)))

    md = OUT / "初步分析.md"
    md.write_text("\n".join(L) + "\n", encoding="utf-8")
    with (OUT / "指标.csv").open("w", encoding="utf-8-sig", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["指标", "季", "值"])
        wr.writerows(metrics)
    print("\n".join(L))
    print(f"\n[输出] {md}")


if __name__ == "__main__":
    main()
