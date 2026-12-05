# -*- coding: utf-8 -*-
"""
05_豆瓣网页短评.py
走网页版短评页抓取，突破移动接口 120 条的匿名上限。

网页版的坑：请求短评页会 302 到 sec.douban.com，返回一个 3KB 的「载入中」页，
里面是一道 sha512 工作量证明（找到 nonce 使 sha512(cha+nonce) 以 0000 开头）。
算出 nonce 后 POST 回 sec.douban.com/c，换到 dbsawcv1 放行 Cookie，再请求就好。
请求太密会 403，所以要退避重试、必要时清 Cookie 重解一次挑战。

用法：  python 05_豆瓣网页短评.py 1000

输出：02_豆瓣短评/{季}/raw/{季}_豆瓣短评_网页.csv（每页追加写，中断也不丢）
"""
import csv
import hashlib
import http.cookiejar
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from lxml import html as lxml_html

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "02_豆瓣短评"
SEASONS = {"S1": "35118256", "S2": "37421775"}
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
STARS = {"allstar50": 5, "allstar40": 4, "allstar30": 3, "allstar20": 2, "allstar10": 1}
COLUMNS = ["季", "序号", "用户", "星级", "时间", "投票数", "筛选", "短评"]
FILTERS = [("h", "new_score"), ("h", "time"), ("m", "new_score"),
           ("m", "time"), ("l", "new_score"), ("l", "time")]

jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def rest():
    """歇一会儿，别把人家打疼。"""
    time.sleep(random.uniform(2.5, 4.5))


def fetch(url, referer=None):
    headers = {"User-Agent": UA, "Accept": "text/html,application/xhtml+xml",
               "Accept-Language": "zh-CN,zh;q=0.9"}
    if referer:
        headers["Referer"] = referer
    with opener.open(urllib.request.Request(url, headers=headers), timeout=25) as r:
        return r.read().decode("utf-8", errors="ignore"), r.geturl()


def solve_challenge(body, post_url, referer):
    doc = lxml_html.fromstring(body)
    tok = doc.xpath('//form[@id="sec"]//input[@name="tok"]/@value')
    cha = doc.xpath('//form[@id="sec"]//input[@name="cha"]/@value')
    red = doc.xpath('//form[@id="sec"]//input[@name="red"]/@value')
    if not (tok and cha):
        return False
    nonce = 0
    while True:
        nonce += 1
        if hashlib.sha512((cha[0] + str(nonce)).encode()).hexdigest().startswith("0000"):
            break
    data = urllib.parse.urlencode({
        "tok": tok[0], "cha": cha[0], "sol": nonce, "red": red[0] if red else referer,
    }).encode()
    target = post_url if post_url.startswith("https://sec.douban.com/c") else "https://sec.douban.com/c"
    try:
        with opener.open(urllib.request.Request(target, data=data, headers={
            "User-Agent": UA, "Content-Type": "application/x-www-form-urlencoded",
            "Referer": post_url, "Origin": "https://sec.douban.com",
        }), timeout=25) as r:
            r.read()
        return True
    except urllib.error.HTTPError as e:
        print(f"    挑战失败 {e.code}")
        return False


def ensure_page(url, referer):
    """取页面；挑战页解掉，403 就清 Cookie 退避重来。"""
    for attempt in range(4):
        try:
            body, final = fetch(url, referer)
        except urllib.error.HTTPError as e:
            if e.code == 403:
                wait = 20 * (attempt + 1) + random.uniform(0, 10)
                print(f"    403，清 Cookie，等 {wait:.0f}s 重试")
                jar.clear()
                time.sleep(wait)
                continue
            raise
        if 'id="sec"' in body and "载入中" in body:
            if not solve_challenge(body, final, url):
                time.sleep(10)
                continue
            rest()
            continue
        return body
    return ""


def parse_comments(body, season):
    doc = lxml_html.fromstring(body)
    out = []
    for item in doc.xpath('//div[contains(@class,"comment-item")]'):
        text = "".join(item.xpath('.//span[contains(@class,"short")]//text()')).strip()
        if not text:
            continue
        star = 0
        for cls in item.xpath('.//span[contains(@class,"allstar")]/@class'):
            for k, v in STARS.items():
                if k in cls:
                    star = v
        user = item.xpath('.//a[contains(@href,"/people/")]/@title')
        t = item.xpath('.//span[contains(@class,"comment-time")]/@title')
        vote = item.xpath('.//span[contains(@class,"votes")]/text()')
        out.append({
            "季": season,
            "用户": user[0] if user else "",
            "星级": star,
            "时间": t[0].strip() if t else "",
            "投票数": vote[0].strip() if vote else "0",
            "短评": " ".join(text.split()),
        })
    return out


def grab(season, sid, limit, out):
    """匿名状态下每种筛选只放前 120 条，所以用「好评/一般/差评 × 最新/时间」
    六种组合扩样，三档星级互不重叠，去重后大约三四百条。"""
    rows, seen = [], set()
    f = out.open("w", encoding="utf-8-sig", newline="")
    writer = csv.DictWriter(f, fieldnames=COLUMNS)
    writer.writeheader()
    try:
        for pt, sort in FILTERS:
            if len(rows) >= limit:
                break
            start, empty_streak = 0, 0
            while len(rows) < limit and start < 120:
                url = (f"https://movie.douban.com/subject/{sid}/comments"
                       f"?start={start}&limit=20&status=P&sort={sort}&percent_type={pt}")
                body = ensure_page(url, f"https://movie.douban.com/subject/{sid}/")
                items = parse_comments(body, season) if body else []
                if not items:
                    empty_streak += 1
                    if empty_streak >= 2:
                        break
                else:
                    empty_streak = 0
                new = 0
                for it in items:
                    key = (it["用户"], it["短评"][:40])
                    if key in seen:
                        continue
                    seen.add(key)
                    it["序号"] = len(rows) + 1
                    it["筛选"] = f"{pt}/{sort}"
                    rows.append(it)
                    writer.writerow(it)
                    new += 1
                if items and new == 0 and start > 0:
                    break
                if new:
                    f.flush()
                start += 20
                rest()
            print(f"  [{season}] {pt}/{sort} 完，累计 {len(rows)} 条")
    finally:
        f.close()
    return rows


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    for season, sid in SEASONS.items():
        out_dir = OUT / season / "raw"
        out_dir.mkdir(parents=True, exist_ok=True)
        out = out_dir / f"{season}_豆瓣短评_网页.csv"
        print(f"[{season}] 条目 {sid}，目标 {limit} 条 → {out.name}")
        rows = grab(season, sid, limit, out)
        rated = [r["星级"] for r in rows if r["星级"]]
        dist = {k: sum(1 for x in rated if x == k) for k in (5, 4, 3, 2, 1)}
        print(f"[{season}] 存 {len(rows)} 条，均 {sum(rated)/max(len(rated),1):.2f} 星，分布 {dist}")


if __name__ == "__main__":
    main()
