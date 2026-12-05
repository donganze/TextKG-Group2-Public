# -*- coding: utf-8 -*-
"""
04_豆瓣短评采集.py
抓《边缘行者》两季的豆瓣短评（带星级），存成 csv。

用法：  python 04_豆瓣短评采集.py            # 每季尽量抓满
        python 04_豆瓣短评采集.py 120        # 每季每个排序只抓前 120 条

走豆瓣移动端公开接口 rexxar（不需要登录）：
  https://m.douban.com/rexxar/api/v2/tv/{条目ID}/interests?count=20&start=0&order_by=hot&status=P
必须带 Referer。匿名访问有硬上限：start 到 120 之后返回空列表，
所以只能换排序方式扩样（hot / time 各取 120 条，去重后约 200 条/季）。
每页间隔 2.5~4 秒，别把人家打疼了。

输出：02_豆瓣短评/{季}/raw/{季}_豆瓣短评.csv
"""
import csv
import json
import random
import sys
import time
import urllib.request
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "02_豆瓣短评"
SEASONS = {"S1": "35118256", "S2": "37421775"}
ORDERS = ("hot", "time")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0 Safari/537.36")
PAGE = 20
ANON_CAP = 120
COLUMNS = ["季", "序号", "用户", "星级", "时间", "IP属地", "有用数", "排序来源", "短评"]


def fetch(season_id, start, order_by):
    url = (f"https://m.douban.com/rexxar/api/v2/tv/{season_id}/interests"
           f"?count={PAGE}&start={start}&order_by={order_by}&status=P&ck=&for_mobile=1")
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Referer": f"https://m.douban.com/tv/subject/{season_id}/",
        "Accept": "application/json",
    })
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def grab(season, season_id, cap):
    rows, seen, total = [], set(), 0
    for order_by in ORDERS:
        start, fails = 0, 0
        while start < min(cap, ANON_CAP):
            try:
                data = fetch(season_id, start, order_by)
            except Exception as e:
                fails += 1
                print(f"  [{season}/{order_by}] start={start} 失败：{e}（{fails}/3）")
                if fails >= 3:
                    break
                time.sleep(8)
                continue
            fails = 0
            total = data.get("total") or total
            items = data.get("interests") or []
            if not items:
                print(f"  [{season}/{order_by}] start={start} 起返回空，换排序")
                break
            for it in items:
                uid = it.get("id")
                if uid in seen:
                    continue
                text = (it.get("comment") or "").strip().replace("\r", " ").replace("\n", " ")
                text = " ".join(text.split())
                if not text:
                    continue
                seen.add(uid)
                rows.append({
                    "季": season,
                    "序号": len(rows) + 1,
                    "用户": (it.get("user") or {}).get("name", ""),
                    "星级": (it.get("rating") or {}).get("value") or 0,
                    "时间": it.get("create_time", ""),
                    "IP属地": it.get("ip_location", "") or "",
                    "有用数": it.get("vote_count", 0),
                    "排序来源": order_by,
                    "短评": text,
                })
            start += PAGE
            time.sleep(random.uniform(2.5, 4.0))
    return rows, total


def fetch_reviews(season_id, start):
    url = (f"https://m.douban.com/rexxar/api/v2/tv/{season_id}/reviews"
           f"?count={PAGE}&start={start}&order_by=hot")
    req = urllib.request.Request(url, headers={
        "User-Agent": UA,
        "Referer": f"https://m.douban.com/tv/subject/{season_id}/",
        "Accept": "application/json",
    })
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def grab_reviews(season, season_id, cap):
    """长评同样被匿名上限卡在 120 条，摘要（abstract）就够做情感与主题分析。"""
    rows, seen, start, fails = [], set(), 0, 0
    while start < min(cap, ANON_CAP):
        try:
            data = fetch_reviews(season_id, start)
        except Exception as e:
            fails += 1
            print(f"  [{season}/长评] start={start} 失败：{e}（{fails}/3）")
            if fails >= 3:
                break
            time.sleep(8)
            continue
        fails = 0
        items = data.get("reviews") or []
        if not items:
            break
        for it in items:
            uid = it.get("id")
            if uid in seen:
                continue
            seen.add(uid)
            rows.append({
                "季": season,
                "序号": len(rows) + 1,
                "用户": (it.get("user") or {}).get("name", ""),
                "星级": (it.get("rating") or {}).get("value") or 0,
                "时间": it.get("create_time", ""),
                "有用数": it.get("useful_count", 0),
                "标题": (it.get("title") or "").strip(),
                "摘要": " ".join((it.get("abstract") or "").split()),
            })
        start += PAGE
        time.sleep(random.uniform(2.5, 4.0))
    return rows


def main():
    cap = int(sys.argv[1]) if len(sys.argv) > 1 else ANON_CAP
    for season, sid in SEASONS.items():
        print(f"[{season}] 条目 {sid}")
        rows, total = grab(season, sid, cap)
        if not rows:
            print(f"[{season}] 一条也没抓到，可能被限流了")
            continue
        out_dir = OUT / season / "raw"
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / f"{season}_豆瓣短评.csv"
        with out.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            w.writerows(rows)
        rated = [r["星级"] for r in rows if r["星级"]]
        dist = {k: sum(1 for x in rated if x == k) for k in (5, 4, 3, 2, 1)}
        avg = sum(rated) / len(rated) if rated else 0
        print(f"[{season}] {len(rows)} 条（条目共 {total} 条评价），均 {avg:.2f} 星，分布 {dist}")
        print(f"[{season}] → {out}")

        reviews = grab_reviews(season, sid, cap)
        if reviews:
            rout = out_dir / f"{season}_豆瓣长评.csv"
            with rout.open("w", encoding="utf-8-sig", newline="") as f:
                w = csv.DictWriter(f, fieldnames=["季", "序号", "用户", "星级", "时间", "有用数", "标题", "摘要"])
                w.writeheader()
                w.writerows(reviews)
            print(f"[{season}] 长评 {len(reviews)} 条 → {rout}")


if __name__ == "__main__":
    main()
