# -*- coding: utf-8 -*-
"""
08_英文语料.py
把字幕包里的英文字幕轨抽出来，做成英文语料，供"原汁原味"的词频与人物统计。

两季都带英文轨：第一季来自简日英双语包，第二季是 Netflix 官方多语轨。
脚本按季处理，哪一季有英文轨就抽哪一季；两季都有，所以两季都出。
（补全统计见 11_英文轨补全.py：S1 20,529 词、S2 18,110 词）

用法：  python 08_英文语料.py
输入：  01_动画字幕/{季}/原始字幕包.7z（或 raw/ 下已解压的 *eng*.srt）
输出：  01_动画字幕/{季}/clean_en/第NN集.txt、{季}_EN_全文.txt
"""
import csv
import re
import sys
from pathlib import Path

import py7zr

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "01_动画字幕"
TMP = ROOT / "01_动画字幕" / "_tmp_en"

TAG = re.compile(r"\{[^}]*\}")
HTML = re.compile(r"<[^>]+>")


def parse_srt(text):
    out = []
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    for block in re.split(r"\n\s*\n", text):
        lines = [l for l in block.split("\n") if l.strip()]
        if not lines:
            continue
        if "-->" in lines[0]:
            body = lines[1:]
        elif len(lines) >= 2 and "-->" in lines[1]:
            body = lines[2:]
        else:
            body = lines
        if body:
            out.append(" ".join(body))
    return out


def clean(lines):
    out = []
    for l in lines:
        s = TAG.sub("", l)
        s = HTML.sub("", s)
        s = s.replace("\\N", " ").replace("\\n", " ")
        s = " ".join(s.split())
        if not s or s.startswith("[") and s.endswith("]"):
            continue
        if out and s == out[-1]:
            continue
        out.append(s)
    return out


def episode_no(name):
    m = re.search(r"S\d+E0*(\d+)", name)
    return int(m.group(1)) if m else 999


def parse_srt_bilingual(text):
    """中英对照的字幕：一块里同时有中文行和英文行时，只留英文行。"""
    out = []
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    cjk = re.compile(r"[\u4e00-\u9fff]")
    for block in re.split(r"\n\s*\n", text):
        lines = [l.strip() for l in block.split("\n") if l.strip()]
        if not lines:
            continue
        if len(lines) >= 2 and "-->" in lines[1]:
            body = lines[2:]
        elif "-->" in lines[0]:
            body = lines[1:]
        else:
            body = lines
        if not body:
            continue
        en = [l for l in body if not cjk.search(l)]
        zh = [l for l in body if cjk.search(l)]
        if en:
            out.append(" ".join(en))
    return out


def main():
    for season_dir in sorted(SUB.glob("S*")):
        season = season_dir.name
        files = []
        arch = season_dir / "原始字幕包.7z"
        if arch.exists():
            TMP.mkdir(parents=True, exist_ok=True)
            with py7zr.SevenZipFile(arch) as z:
                targets = [n for n in z.getnames() if "[eng]" in n.lower()]
                if targets:
                    z.extract(path=TMP, targets=targets)
                    files = [TMP / n for n in targets]
        manual = season_dir / "raw_en"
        if manual.exists():
            files += [p for p in manual.glob("*.srt")]
        if not files:
            print(f"[跳过] {season}：没有英文轨")
            continue

        clean_dir = season_dir / "clean_en"
        clean_dir.mkdir(exist_ok=True)
        eps = []
        for f in sorted(files, key=lambda p: episode_no(p.name)):
            text = f.read_text(encoding="utf-8-sig", errors="ignore")
            lines = parse_srt_bilingual(text) if "raw_en" in str(f) else parse_srt(text)
            body = "\n".join(clean(lines))
            ep = episode_no(f.name)
            (clean_dir / f"第{ep:02d}集.txt").write_text(body + "\n", encoding="utf-8")
            eps.append((ep, body))
        merged = "\n\n".join(f"【EP{ep:02d}】\n{b}" for ep, b in sorted(eps))
        (clean_dir / f"{season}_EN_全文.txt").write_text(merged + "\n", encoding="utf-8")
        words = re.findall(r"[A-Za-z']+", merged)
        print(f"[完成] {season}：{len(eps)} 集，{len(words)} 个英文词")

        # 英文词频（去停用词），每万词归一化
        from collections import Counter

        stop = set("""a an the and or but if so to of in on at for with from by as is are was were
        be been being i you he she it we they me him her us them my your his its our their this that
        these those there here what who how why when where which not no yes do does did done have has
        had will would can could should just now then than too very really about into out up down off
        over back all any some more most other oh uh um hey yeah okay ok like get got go going know
        think want gonna let s t re ll ve d m""".split())
        freq = Counter(w.lower() for w in words if w.lower() not in stop and len(w) > 1)
        total = sum(freq.values())
        with (clean_dir / f"{season}_英文词频.csv").open("w", encoding="utf-8-sig", newline="") as f:
            wr = csv.writer(f)
            wr.writerow(["词", "次数", "每万词"])
            for w, n in freq.most_common(200):
                wr.writerow([w, n, round(n / total * 10000, 1)])
        print("  高频词：" + "、".join(f"{w}({n})" for w, n in freq.most_common(12)))

        # 英文人名（按词边界，避免 D 命中 David）
        table = ROOT / "05_脚本" / "角色表.csv"
        with table.open(encoding="utf-8-sig") as f:
            for row in csv.DictReader(f):
                eng = [a.strip() for a in (row.get("别名") or "").split("|")
                       if re.fullmatch(r"[A-Za-z]+", a.strip())]
                hits = sum(len(re.findall(r"(?<![A-Za-z])" + re.escape(a) + r"(?![A-Za-z])",
                                          merged)) for a in eng)
                if hits:
                    print(f"  人物 {row['角色']:<4} {hits:>4}（统计词：{'、'.join(eng)}）")

    if TMP.exists():
        import shutil
        shutil.rmtree(TMP, ignore_errors=True)


if __name__ == "__main__":
    main()
