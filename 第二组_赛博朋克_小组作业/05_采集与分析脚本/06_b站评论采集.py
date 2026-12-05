# -*- coding: utf-8 -*-
"""
06_b站评论采集.py
补采 B 站的受众声音。评论接口现在要登录态（返回 12002/-403），
改用弹幕接口 dm/list.so —— 免登录、量大，适合做情感与关键词对照。

流程：wbi 签名搜视频 → 挑播放量最高的几个 → 取 cid → 拉弹幕。

用法：  python 06_b站评论采集.py

输出：06_B站评论/raw/{季}_B站弹幕.csv
"""
import csv
import hashlib
import json
import random
import re
import sys
import time
import urllib.parse
import urllib.request
import zlib
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "06_B站评论" / "raw"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
MIXIN = [46, 47, 18, 2, 53, 8, 23, 32, 15, 50, 10, 31, 58, 3, 45, 35, 27, 43, 5, 49,
         33, 9, 42, 19, 29, 28, 14, 39, 12, 38, 41, 13, 37, 48, 7, 16, 24, 55, 40, 61,
         26, 17, 0, 1, 60, 51, 30, 4, 22, 25, 54, 21, 56, 59, 6, 63, 57, 62, 11, 36,
         20, 34, 44, 52]
QUERIES = {"S1": ["赛博朋克 边缘行者 第一季", "边缘行者 一口气看完"],
           "S2": ["边缘行者 第二季", "赛博朋克 边缘行者 第二季 解析"]}
VIDEOS_PER_SEASON = 6
PER_VIDEO = 400          # 每个视频最多留多少条弹幕
COLUMNS = ["季", "视频标题", "视频BV", "弹幕"]


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.bilibili.com"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8", errors="ignore"))


def wbi_mixin():
    d = get_json("https://api.bilibili.com/x/web-interface/nav")["data"]["wbi_img"]
    raw = (d["img_url"].rsplit("/", 1)[1].split(".")[0]
           + d["sub_url"].rsplit("/", 1)[1].split(".")[0])
    return "".join(raw[i] for i in MIXIN)[:32]


def search(keyword, mixin, page=1):
    p = {"search_type": "video", "keyword": keyword, "page": page, "wts": int(time.time())}
    q = urllib.parse.quote(urllib.parse.urlencode(sorted(p.items())), safe="")
    p["w_rid"] = hashlib.md5((q + mixin).encode()).hexdigest()
    url = "https://api.bilibili.com/x/web-interface/wbi/search/type?" + urllib.parse.urlencode(sorted(p.items()))
    return (get_json(url).get("data") or {}).get("result") or []


def clean_title(t):
    return " ".join(t.replace('<em class="keyword">', "").replace("</em>", "").split())


def video_info(bvid):
    d = (get_json(f"https://api.bilibili.com/x/web-interface/view?bvid={bvid}").get("data") or {})
    return d.get("cid")


def danmaku(cid):
    url = f"https://api.bilibili.com/x/v1/dm/list.so?oid={cid}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.bilibili.com"})
    with urllib.request.urlopen(req, timeout=25) as r:
        raw = r.read()
    for fn in (lambda b: zlib.decompress(b, -15), zlib.decompress, lambda b: b):
        try:
            text = fn(raw).decode("utf-8", errors="ignore")
            return [" ".join(re.sub(r"\[[^\]]*\]", "", d).split())
                    for d in re.findall(r'<d p="[^"]*">(.*?)</d>', text)]
        except Exception:
            continue
    return []


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    mixin = wbi_mixin()
    for season, queries in QUERIES.items():
        videos, seen = [], set()
        for kw in queries:
            try:
                res = search(kw, mixin, 1)
            except Exception as e:
                print(f"  搜索失败 {kw}: {e}")
                continue
            for r in res:
                bv = r.get("bvid")
                if not bv or bv in seen:
                    continue
                seen.add(bv)
                videos.append({"bvid": bv, "title": clean_title(r.get("title", "")),
                               "play": r.get("play") or 0,
                               "pubdate": r.get("pubdate") or 0})
            time.sleep(1.5)
        if season == "S1":
            videos = [v for v in videos if time.strftime("%Y", time.localtime(v["pubdate"])) != "2026"]
        videos.sort(key=lambda v: v["play"], reverse=True)
        picked = videos[:VIDEOS_PER_SEASON]
        print(f"[{season}] 选中 {len(picked)} 个视频")

        rows = []
        for v in picked:
            cid = video_info(v["bvid"])
            if not cid:
                continue
            ds = [d for d in danmaku(cid) if d]
            ds = ds[:PER_VIDEO]
            for d in ds:
                rows.append({"季": season, "视频标题": v["title"], "视频BV": v["bvid"], "弹幕": d})
            print(f"  {v['bvid']} 播放 {v['play']:>8} 弹幕 {len(ds):>4} 累计 {len(rows)}  {v['title'][:28]}")
            time.sleep(random.uniform(1.0, 2.0))

        if not rows:
            print(f"[{season}] 没抓到")
            continue
        out = OUT / f"{season}_B站弹幕.csv"
        with out.open("w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS)
            w.writeheader()
            w.writerows(rows)
        print(f"[{season}] 存 {len(rows)} 条 → {out}")


if __name__ == "__main__":
    main()
