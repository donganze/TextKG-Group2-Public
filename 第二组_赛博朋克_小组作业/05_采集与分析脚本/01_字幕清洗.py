# -*- coding: utf-8 -*-
"""
01_字幕清洗.py
把 01_动画字幕/S1/raw 与 S2/raw 里的 .ass/.ssa/.srt/.vtt 洗成纯台词文本。

用法：  python 01_字幕清洗.py
输出：  S1/clean/第01集.txt …   每季合一个 S1_全文.txt
        01_动画字幕/每集统计.csv

清洗规则：去时间轴、去样式与特效标签、合并连续重复行（片头片尾）、
          归一空白；不删台词内容，人工只做核对。
"""
import csv
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUB = ROOT / "01_动画字幕"
EXTS = {".ass", ".ssa", ".srt", ".vtt"}
SEASONS = ("S1", "S2")

TAG = re.compile(r"\{[^}]*\}")          # {\pos(..)}、{\c&H..&} 之类
HTML = re.compile(r"<[^>]+>")
KEEP = re.compile(r"[\u4e00-\u9fffA-Za-z0-9]")


def read_text(path):
    for enc in ("utf-8-sig", "utf-8", "gb18030", "utf-16"):
        try:
            return path.read_text(encoding=enc)
        except (UnicodeDecodeError, UnicodeError):
            continue
    return path.read_text(encoding="utf-8", errors="ignore")


def parse_ass(text):
    """取 [Events] 段里每条 Dialogue 的 (样式, 文本)。
    日简双语字幕通常按样式分行：Dial-JP 是日语，Dial-CH 是简体中文。
    """
    out, in_events = [], False
    for raw in text.splitlines():
        s = raw.strip()
        if s.startswith("["):
            in_events = s.lower().startswith("[events")
            continue
        if not in_events or not s.lower().startswith("dialogue:"):
            continue
        body = s.split(":", 1)[1]
        parts = body.split(",", 9)      # 前 9 个字段固定，第 10 个才是台词
        if len(parts) >= 10:
            out.append((parts[3].strip(), parts[9]))
    return out


def pick_chinese(pairs):
    """只保留中文轨：优先含 DIAL 且含 CH 的样式，其次任何含 CH 的样式；
    文件里没有任何 CH 样式（比如单语字幕）就原样全留。"""
    styles = {s.upper() for s, _ in pairs}
    dial_ch = {s for s in styles if "CH" in s and "DIAL" in s}
    any_ch = {s for s in styles if "CH" in s}
    keep = dial_ch or any_ch
    if not keep:
        return [t for s, t in pairs if "STAFF" not in s.upper()]
    return [t for s, t in pairs if s.upper() in keep]


def parse_srt(text):
    """按空行切块，跳过序号行和时间行。"""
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
            out.append((None, " ".join(body)))
    return out


def clean_lines(raw_lines):
    out = []
    for line in raw_lines:
        s = TAG.sub("", line)
        s = HTML.sub("", s)
        s = s.replace("\\N", " ").replace("\\n", " ").replace("\\h", " ")
        s = re.sub(r"\s+", " ", s).strip()
        if not s:
            continue
        if out and s == out[-1]:        # 连续重复，多半是重播的片头片尾
            continue
        out.append(s)
    return out


def episode_no(stem):
    m = re.search(r"(?:S\d+E|E|EP|第)\s*0*(\d{1,3})", stem, re.I)
    if m:
        return int(m.group(1))
    nums = re.findall(r"(?<!\d)(\d{1,2})(?!\d)", stem)
    return int(nums[0]) if nums else 999


def main():
    if not SUB.exists():
        sys.exit(f"找不到目录：{SUB}")
    rows = []
    for season in SEASONS:
        raw_dir = SUB / season / "raw"
        clean_dir = SUB / season / "clean"
        clean_dir.mkdir(parents=True, exist_ok=True)
        files = sorted(
            (p for p in raw_dir.glob("*") if p.suffix.lower() in EXTS),
            key=lambda p: (episode_no(p.stem), p.name),
        )
        if not files:
            print(f"[跳过] {season}/raw 里没有字幕文件")
            continue

        episodes, used = [], set()
        for path in files:
            text = read_text(path)
            if path.suffix.lower() in {".ass", ".ssa"}:
                pairs = parse_ass(text)
                lines = clean_lines(pick_chinese(pairs))
            else:
                lines = clean_lines([t for _, t in parse_srt(text)])
            if not lines:
                print(f"[警告] 解析为空，检查格式：{path.name}")
                continue

            ep = episode_no(path.stem)
            while ep in used:                 # 同一集两个版本（简/繁、不同组）不覆盖
                ep += 100
            used.add(ep)

            body = "\n".join(lines)
            out_path = clean_dir / f"第{ep:02d}集.txt"
            out_path.write_text(body + "\n", encoding="utf-8")
            chars = len(KEEP.findall(body))
            episodes.append((ep, body, path.name, len(lines), chars, out_path.name))

        if not episodes:
            continue

        merged = "\n\n".join(f"【第{ep:02d}集】\n{body}" for ep, body, *_ in episodes)
        (clean_dir / f"{season}_全文.txt").write_text(merged + "\n", encoding="utf-8")

        for ep, body, name, n, chars, out_name in episodes:
            rows.append({
                "季": season,
                "集": f"{ep:02d}" if ep < 100 else ep,
                "原始文件": name,
                "台词行数": n,
                "台词字数": chars,
                "平均句长": round(chars / n, 2) if n else 0,
                "输出文件": f"{season}/clean/{out_name}",
            })
        total = sum(r["台词字数"] for r in rows if r["季"] == season)
        print(f"[完成] {season}：{len(episodes)} 集，{total} 字")

    if not rows:
        sys.exit("没有任何可统计的字幕，先把文件放进去。")
    out_csv = SUB / "每集统计.csv"
    with out_csv.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["季", "集", "原始文件", "台词行数", "台词字数", "平均句长", "输出文件"])
        w.writeheader()
        w.writerows(rows)
    print(f"[输出] {out_csv}")


if __name__ == "__main__":
    main()
