# -*- coding: utf-8 -*-
"""
11_英文轨补全.py —— 两季英文字幕轨都纳入统计
说明：08_英文语料.py 原先只处理第二季（第一季的包当时判成没有英文轨），
      实际上第一季双语包里也带 eng 轨，这里两季一起算。
输出（06_分析结果/）：
  英文轨统计.csv、英文角色提及.csv、英文高频词.csv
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
SUB = ROOT / "02_字幕原文"
OUT = ROOT / "06_分析结果"
NAME_TABLE = Path(__file__).resolve().parent / "角色表.csv"

WORD = re.compile(r"[A-Za-z']+")
STOP = set("""a an the and or but if so of to in on at for with from by as is are was were be been being
it its this that these those i you he she we they me him her us them my your his their our
do does did not no yes what who how why when where there here then than just about into over
out up down off all any some more most can could would should will shall may might must have has had
we're i'm it's don't can't you're that's there's what's let's ain't gonna wanna gotta
""".split())

EN_ALIAS = {
    "大卫": ["David", "Martinez"],
    "露西": ["Lucy"],
    "曼恩": ["Maine"],
    "多莉欧": ["Dorio"],
    "琦薇": ["Kiwi"],
    "皮拉": ["Pilar"],
    "丽贝卡": ["Rebecca"],
    "法尔科": ["Falco"],
    "法拉第": ["Faraday"],
    "葛洛丽亚": ["Gloria"],
    "D": ["D"],
    "罗曼": ["Roman"],
    "塔莉亚": ["Talia"],
    "微克": ["Kingsley", "King"],
    "卡普里": ["Capri"],
}
SAVE = "utf-8-sig"


def lines(season):
    p = SUB / season / "clean_en" / f"{season}_EN_全文.txt"
    return [l.strip() for l in p.read_text(encoding="utf-8", errors="ignore").splitlines() if l.strip()]


def write_csv(name, header, rows):
    with (OUT / name).open("w", encoding=SAVE, newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def hit(text, name):
    n = 0
    for a in EN_ALIAS[name]:
        n += len(re.findall(r"(?<![A-Za-z])" + re.escape(a) + r"(?![A-Za-z'])", text))
    return n


def main():
    data = {}
    for s in ("S1", "S2"):
        ls = lines(s)
        text = "\n".join(ls)
        words = WORD.findall(text)
        eps = Counter(re.findall(r"【EP(\d+)】", text))
        per_ep = []
        for ep in sorted(eps):
            seg = text.split(f"【EP{ep}】")[1] if f"【EP{ep}】" in text else ""
            seg = seg.split("【EP")[0]
            per_ep.append(len(WORD.findall(seg)))
        cv = round(statistics.pstdev(per_ep) / (sum(per_ep) / len(per_ep)), 2) if len(per_ep) > 1 else 0
        data[s] = {"lines": ls, "text": text, "words": len(words), "eps": per_ep, "cv": cv}

        # 英文词频
        cnt = Counter(w.lower() for w in words if w.lower() not in STOP and len(w) > 1)
        data[s]["freq"] = cnt

    # 1. 体量
    rows = []
    for s in ("S1", "S2"):
        d = data[s]
        rows.append([s, d["words"], len(d["eps"]), round(d["words"] / len(d["eps"])), d["cv"], len(d["lines"])])
    write_csv("英文轨统计.csv", ["季", "英文词数", "集数", "集均词数", "集间CV", "行数"], rows)

    # 2. 英文角色提及
    rows = []
    for name in EN_ALIAS:
        a = hit(data["S1"]["text"], name)
        b = hit(data["S2"]["text"], name)
        a1 = round(a / data["S1"]["words"] * 10000, 1)
        b1 = round(b / data["S2"]["words"] * 10000, 1)
        rows.append([name, a, a1, b, b1, round(b1 - a1, 1)])
    rows.sort(key=lambda r: -(r[2] + r[4]))
    write_csv("英文角色提及.csv", ["角色", "S1次数", "S1每万词", "S2次数", "S2每万词", "差值"], rows)

    # 3. 英文高频词
    words = set(data["S1"]["freq"]) | set(data["S2"]["freq"])
    rows = []
    for w in words:
        a = round(data["S1"]["freq"].get(w, 0) / data["S1"]["words"] * 10000, 2)
        b = round(data["S2"]["freq"].get(w, 0) / data["S2"]["words"] * 10000, 2)
        rows.append([w, data["S1"]["freq"].get(w, 0), a, data["S2"]["freq"].get(w, 0), b, round(b - a, 2)])
    rows.sort(key=lambda r: -abs(r[5]))
    write_csv("英文高频词.csv", ["词", "S1次数", "S1每万词", "S2次数", "S2每万词", "差值"], rows[:60])

    print("英文轨：", rows[:0] or [(r[0], r[1], r[2], r[3], r[4], r[5]) for r in []])
    print("体量：", [r for r in [[s, data[s]['words'], data[s]['cv']] for s in ('S1', 'S2')]])
    print("角色 Top5：", rows_len := sorted(
        [[n, hit(data['S1']['text'], n), hit(data['S2']['text'], n)] for n in EN_ALIAS],
        key=lambda x: -(x[1] + x[2]))[:5])
    print("输出：", OUT)


if __name__ == "__main__":
    main()
