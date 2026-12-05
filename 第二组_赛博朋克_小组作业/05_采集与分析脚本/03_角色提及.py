# -*- coding: utf-8 -*-
"""
03_角色提及.py
统计每个角色在两季里被提及的次数（归一化），并给出"提及集中度"——戏份是否被摊薄。

用法：  python 03_角色提及.py
输入：  05_脚本/角色表.csv、01_动画字幕/S1|S2/clean/*_全文.txt
输出：  01_动画字幕/角色提及.csv
"""
import csv
import re
import statistics
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "01_动画字幕"
NAME_TABLE = Path(__file__).resolve().parent / "角色表.csv"
CHARS = re.compile(r"[\u4e00-\u9fffA-Za-z0-9]")


def load_text(season):
    p = SUB / season / "clean" / f"{season}_全文.txt"
    return p.read_text(encoding="utf-8") if p.exists() else None


def load_names():
    with NAME_TABLE.open(encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            name = (row.get("角色") or "").strip()
            if not name or name.startswith("#"):
                continue
            alias = (row.get("别名") or "").strip()
            keys = list(dict.fromkeys([name] + [a.strip() for a in alias.split("|") if a.strip()]))
            yield name, keys, (row.get("备注") or "").strip()


def count_mentions(text, keys):
    """英文名要加词边界，否则 D 会把 David/Dorio 里的大写 D 也数进去。"""
    n = 0
    for k in keys:
        if re.fullmatch(r"[A-Za-z]+", k):
            n += len(re.findall(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", text))
        else:
            n += text.count(k)
    return n


def main():
    texts = {s: load_text(s) for s in ("S1", "S2")}
    if not any(texts.values()):
        sys.exit("没有清洗后的全文，先跑 01_字幕清洗.py")
    chars = {s: len(CHARS.findall(t)) if t else 0 for s, t in texts.items()}

    rows, per_season = [], {"S1": [], "S2": []}
    for name, keys, note in load_names():
        r = {"角色": name, "备注": note}
        for s in ("S1", "S2"):
            n = count_mentions(texts[s], keys) if texts[s] else 0
            r[f"{s}次数"] = n
            r[f"{s}每万字"] = round(n / chars[s] * 10000, 1) if chars[s] else 0
            if n:
                per_season[s].append(n)
        rows.append(r)

    out = SUB / "角色提及.csv"
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["角色", "备注", "S1次数", "S1每万字", "S2次数", "S2每万字"])
        w.writeheader()
        w.writerows(rows)
    print(f"[输出] {out}")

    # 提及集中度：各角色提及次数的变异系数（标准差/均值），越大越"单核"
    for s in ("S1", "S2"):
        vals = per_season[s]
        if len(vals) >= 2:
            cv = statistics.pstdev(vals) / statistics.mean(vals)
            print(f"{s} 提及集中度 CV = {cv:.2f}（角色 {len(vals)} 个；越小说明戏份越分散）")
        else:
            print(f"{s} 角色提及数据不足，先填 角色表.csv")


if __name__ == "__main__":
    main()
