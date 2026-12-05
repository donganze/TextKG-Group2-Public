# -*- coding: utf-8 -*-
"""生成小组案例的网页版汇报（guizang-ppt-skill · 风格 A）"""
import json
import re
import shutil
from pathlib import Path

SK = Path(r"D:\工作区1\dsh-browser-install\pnpm-store\v11\projects\f0376bbf900ca7cd0a51ec3d3d8f3cdf\node_modules\dsh-guizang-design\skills\guizang-ppt-skill")
BASE = Path(r"C:\Users\donganze\Desktop\第二组_赛博朋克_小组作业")
OUT = BASE / "08_汇报" / "web"
IMG = OUT / "images"

# 采集截图也放进来
shot = BASE / "07_采集截图" / "20261127_SubHD_S1简日双语字幕包_Fp7ilG.png"
if shot.exists() and not (IMG / "shot-subhd.png").exists():
    try:
        shutil.copy2(shot, IMG / "shot-subhd.png")
    except Exception as e:
        print("截图复制失败（沿用已有文件）：", e)

html = (SK / "assets" / "template.html").read_text(encoding="utf-8")
html = html.replace("<title>[必填] 替换为 PPT 标题 · Deck Title</title>",
                    "<title>群像叙事下的共情断裂 · 第二组</title>")

S = []

S.append("""
<section class="slide hero dark" data-slide-id="g01-cover">
  <div class="chrome"><div>《文本数据采集与知识图谱》小组案例 · 第二组</div><div>2026.12</div></div>
  <div class="frame" style="display:grid; gap:3.2vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>第二组</div>
    <h1 class="h-hero" style="font-size:7.6vw" data-anim>群像叙事下的共情断裂</h1>
    <h2 class="h-sub" data-anim>《边缘行者》两季的字幕与评价对比</h2>
    <p class="lead" style="max-width:56vw" data-anim>项目统筹：董安泽 202521054070 信管 2503　·　成员（待补）</p>
  </div>
  <div class="foot"><div>零 LLM 合成，全部实采</div><div>— 2026 —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g02-why">
  <div class="chrome"><div>研究缘起</div><div>02 / 12</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>从心疼到吵架</div>
        <h2 class="h-xl" style="font-size:5.6vw; white-space:nowrap" data-anim>两季，两种反应</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          第一季弹幕在喊「太痛」，第二季弹幕在吵「不是」。同一个团队、同一个世界观。
        </p>
      </div>
      <div class="callout" data-anim>
        不争哪季更好看，只问情感落在谁身上。
        <div class="callout-src">— 研究切口</div>
      </div>
    </div>
    <div style="display:grid; gap:2vh">
      <div class="stat-card" data-anim><div class="stat-label">S1 弹幕高频</div><div class="stat-nb" style="font-size:3.4vw">太痛 230 · 大卫 183</div><div class="stat-note">情绪绑在具体人物身上</div></div>
      <div class="stat-card" data-anim><div class="stat-label">S2 弹幕高频</div><div class="stat-nb" style="font-size:3.4vw">不是 114 · 就是 85</div><div class="stat-note">换成否定与争辩</div></div>
    </div>
  </div>
  <div class="foot"><div>Page 02</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g03-data">
  <div class="chrome"><div>数据与管线</div><div>03 / 12</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>四类语料</div>
    <h2 class="h-xl" data-anim>八个脚本，一条批处理</h2>
    <div class="grid-4" style="margin-top:3vh">
      <div class="stat-card" data-anim><div class="stat-label">字幕</div><div class="stat-nb">20 <span class="stat-unit">集</span></div><div class="stat-note">两季各 10 集</div></div>
      <div class="stat-card" data-anim><div class="stat-label">豆瓣短评</div><div class="stat-nb">120 / 120</div><div class="stat-note">长评各 40 条</div></div>
      <div class="stat-card" data-anim><div class="stat-label">B 站弹幕</div><div class="stat-nb" style="font-size:3vw">2129 / 1836</div><div class="stat-note">分集采集</div></div>
      <div class="stat-card" data-anim><div class="stat-label">英文轨</div><div class="stat-nb" style="font-size:2.5vw">20529 / 18110</div><div class="stat-note">词数，用于人名匹配</div></div>
    </div>
    <p class="lead" style="margin-top:3vh; max-width:76vw">
      字幕清洗 → 词频与角色提及 → 豆瓣与弹幕统计 → 交叉分析，结果都落成 CSV。
    </p>
  </div>
  <div class="foot"><div>Page 03 · 每个数字都能在 06_分析结果/ 里找到</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="g04-scrape">
  <div class="chrome"><div>采集规范与工程</div><div>04 / 12</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div>
      <div class="kicker" data-anim>踩坑记录</div>
      <h2 class="h-xl" style="font-size:5vw; white-space:nowrap" data-anim>卡住的地方都留了痕</h2>
      <ul style="margin-top:3vh; font-size:1.15vw; line-height:2.1; color:#cfd6e4">
        <li>零 LLM 合成，标题正文原样抓</li>
        <li>每条保留 URL、时间、截图</li>
        <li>豆瓣匿名接口 120 条到顶</li>
        <li>网页版先解 sha512，深页仍 403</li>
        <li>B 站 wbi 走不通，改采弹幕</li>
        <li>英文字幕轨做词边界校验</li>
      </ul>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim style="margin-top:6vh">
      <img src="images/shot-subhd.png" alt="字幕包下载留痕">
      <figcaption class="img-cap">S1 简日双语字幕包 · 2026-11-27 采集</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 04</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g05-length">
  <div class="chrome"><div>结构对比 · 一</div><div>05 / 12</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>台词体量</div>
        <h2 class="h-xl" style="font-size:5.2vw; white-space:nowrap" data-anim>多了三千七，也更不匀</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          S1 25,174 字、集间 CV 0.11；S2 28,862 字、CV 0.20。
        </p>
      </div>
      <div class="callout" data-anim>
        总量只多一点，节奏差很多。
        <div class="callout-src">— 多线并行的痕迹</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-episodes.png" alt="每集字数">
      <figcaption class="img-cap">两季逐集字数</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 05</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g06-role">
  <div class="chrome"><div>结构对比 · 二</div><div>06 / 12</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>角色提及</div>
    <h2 class="h-xl" data-anim>从一个人扛戏，到几个人分摊</h2>
    <p class="lead" style="margin-top:2vh; max-width:80vw" data-anim>
      微克只有 7 次（2.4/万字）；译名两处待核：Kingsley 的双关、英文轨里 61 次的 Capri。
    </p>
    <div class="grid-4" style="margin-top:3vh">
      <div class="stat-card" data-anim><div class="stat-label">S1 集中度</div><div class="stat-nb">1.11</div><div class="stat-note">10 人有提及</div></div>
      <div class="stat-card" data-anim><div class="stat-label">S2 集中度</div><div class="stat-nb">0.97</div><div class="stat-note">6 人有提及</div></div>
      <div class="stat-card" data-anim><div class="stat-label">S1 大卫</div><div class="stat-nb">57.1</div><div class="stat-note">次/万字，唯一主轴</div></div>
      <div class="stat-card" data-anim><div class="stat-label">S2 塔莉亚 / D</div><div class="stat-nb">45.3 / 35.3</div><div class="stat-note">两人分摊</div></div>
    </div>
  </div>
  <div class="foot"><div>Page 06</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g07-words">
  <div class="chrome"><div>语义重心</div><div>07 / 12</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>高频词</div>
        <h2 class="h-xl" style="font-size:5.4vw; white-space:nowrap" data-anim>人退场，装置进场</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          大卫 51.16 → 4.50，塔莉亚 0 → 41.17，芯片 1.98 → 19.72。
        </p>
      </div>
      <div class="callout" data-anim>
        精神病 −12.69：病痛这条线也退场了。
        <div class="callout-src">— 差值最大的一批词</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-words.png" alt="高频词对比">
      <figcaption class="img-cap">九个词的两季每万字</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 07</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g08-stars">
  <div class="chrome"><div>受众评价 · 豆瓣</div><div>08 / 12</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>星级</div>
        <h2 class="h-xl" style="font-size:5.4vw; white-space:nowrap" data-anim>五星几乎消失</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          均分 3.76 → 2.78；五星 48 → 6，三星堆到 47；负向词每百条 30.8 → 51.7。
        </p>
      </div>
      <div class="callout" data-anim>
        不是有人开始打低分，是愿意给五星的人不见了。
        <div class="callout-src">— 分布比均分更能说明问题</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-stars.png" alt="星级分布">
      <figcaption class="img-cap">两季短评星级分布</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 08</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="g09-bili">
  <div class="chrome"><div>跨平台互证</div><div>09 / 12</div></div>
  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>B 站弹幕</div>
    <h2 class="h-xl" data-anim>两个平台，指向同一个变化</h2>
    <div class="grid-3" style="margin-top:4vh">
      <div class="stat-card" data-anim><div class="stat-label">弹幕条数</div><div class="stat-nb" style="font-size:3vw">2129 / 1836</div><div class="stat-note">体量接近</div></div>
      <div class="stat-card" data-anim><div class="stat-label">负向词每千条</div><div class="stat-nb">13.2 → 25.1</div><div class="stat-note">翻了一倍</div></div>
      <div class="stat-card" data-anim><div class="stat-label">长评关注点</div><div class="stat-nb">命运 → 设定</div><div class="stat-note">从痛感转到争辩</div></div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:78vw; opacity:.8">
      S1 高频：太痛 230、大卫 183、月球 80；S2 高频：不是 114、这个 104、就是 85。文体不同，只并置不混池。
    </p>
  </div>
  <div class="foot"><div>Page 09</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g10-cross">
  <div class="chrome"><div>交叉归因</div><div>10 / 12</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>提到谁</div>
        <h2 class="h-xl" style="font-size:5.2vw; white-space:nowrap" data-anim>分数就不一样了</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          S1：提大卫 4.64、提露西 4.71，都比没提的高近一分。
          S2：提 D 只有 2.65，反而低于没提的 2.81。
        </p>
      </div>
      <div class="callout" data-anim>
        塔莉亚、罗曼略高，但样本只有三四条，只作方向看。
        <div class="callout-src">— 小样本提醒</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-cross.png" alt="交叉提及">
      <figcaption class="img-cap">提到 / 没提到的均分对比</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 10</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g11-limit">
  <div class="chrome"><div>机制与局限</div><div>11 / 12</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>三条线索</div>
    <h2 class="h-xl" data-anim>叙事分散、预期落差、旧作回响</h2>
    <p class="lead" style="margin-top:2vh; max-width:82vw; opacity:.75" data-anim>
      局限：样本约占 0.2%；提及≠出场时长；词典法未人工校验；弹幕与短评文体不同。只解释高赞评论，不做总体推断。
    </p>
    <div class="grid-3" style="margin-top:4vh">
      <div class="stat-card" data-anim><div class="stat-label">机制一</div><div class="stat-nb" style="font-size:2.6vw">叙事分散</div><div class="stat-note">四人分摊，情感没落点</div></div>
      <div class="stat-card" data-anim><div class="stat-label">机制二</div><div class="stat-nb" style="font-size:2.6vw">预期落差</div><div class="stat-note">第一季把标准抬太高</div></div>
      <div class="stat-card" data-anim><div class="stat-label">机制三</div><div class="stat-nb" style="font-size:2.6vw">旧作回响</div><div class="stat-note">大卫 20 次，但不是讲他</div></div>
    </div>
  </div>
  <div class="foot"><div>Page 11</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero dark" data-slide-id="g12-end">
  <div class="chrome"><div>后续</div><div>12 / 12</div></div>
  <div class="frame" style="display:grid; gap:4vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>接下来</div>
    <h1 class="h-hero" style="font-size:5vw; line-height:1.35" data-anim>
      <span style="display:block">补分工、扩样本、</span>
      <span style="display:block">把关系接成图谱。</span>
    </h1>
    <p class="lead" style="max-width:52vw" data-anim>谢谢老师，欢迎提问。</p>
  </div>
  <div class="foot"><div>第二组 · 董安泽 202521054070</div><div>— 2026.12 —</div>
</section>
""")

html = html.replace("<!-- SLIDES_HERE -->", "\n".join(S))

notes = [
    {"id": "g01-cover", "title": "封面", "section": "开场", "minutes": 1,
     "purpose": "交代题目与分工", "talk": ["两季对比，只谈动画", "游戏本体不进语料", "成员分工待补"],
     "transition": "先讲为什么做这个题"},
    {"id": "g02-why", "title": "研究缘起", "section": "缘起", "minutes": 1.5,
     "purpose": "用弹幕反差引出问题", "talk": ["S1 弹幕在喊太痛", "S2 在吵不是、就是", "我们不问哪季好看"],
     "transition": "先看数据怎么来的"},
    {"id": "g03-data", "title": "数据与管线", "section": "数据", "minutes": 1.5,
     "purpose": "说明四类语料与复现方式", "talk": ["字幕 20 集、短评 120+120", "弹幕 2129+1836", "八个脚本一条批处理"],
     "transition": "采集这段有不少坑"},
    {"id": "g04-scrape", "title": "采集与踩坑", "section": "数据", "minutes": 2,
     "purpose": "证明数据是实采的", "talk": ["零 LLM 合成", "豆瓣 120 条上限、PoW、403", "B 站改采弹幕"],
     "transition": "先看最粗的字数"},
    {"id": "g05-length", "title": "字数节奏", "section": "结构", "minutes": 1.5,
     "purpose": "说明第二季节奏更不匀", "talk": ["25174 对 28862", "CV 0.11 到 0.20", "总量差不多，起伏不同"],
     "transition": "再看角色"},
    {"id": "g06-role", "title": "角色集中度", "section": "结构", "minutes": 2,
     "purpose": "从单核到多核", "talk": ["大卫 57.1 独一档", "S2 塔莉亚 45.3、D 35.3", "微克只有 2.4"],
     "transition": "词频层面看得更清"},
    {"id": "g07-words", "title": "高频词", "section": "语义", "minutes": 1.5,
     "purpose": "人的词在退，装置在进", "talk": ["大卫掉 46.66", "芯片涨 17.74", "精神病也退场"],
     "transition": "转向观众评价"},
    {"id": "g08-stars", "title": "星级分布", "section": "评价", "minutes": 2,
     "purpose": "说明分数怎么掉的", "talk": ["均分 3.76 到 2.78", "五星 48 只剩 6", "负向词翻倍"],
     "transition": "再看另一个平台"},
    {"id": "g09-bili", "title": "弹幕", "section": "评价", "minutes": 1.5,
     "purpose": "跨平台互证", "talk": ["弹幕负向 13.2 到 25.1", "高频词从太痛到不是", "长评转向设定"],
     "transition": "最后做交叉"},
    {"id": "g10-cross", "title": "交叉归因", "section": "交叉", "minutes": 2,
     "purpose": "提到谁，分数不一样", "talk": ["S1 提大卫 4.64", "S2 提 D 只有 2.65", "小样本只作方向"],
     "transition": "把线索收一收"},
    {"id": "g11-limit", "title": "机制与局限", "section": "结论", "minutes": 1.5,
     "purpose": "给三条解释并说明局限", "talk": ["叙事分散、预期落差、旧作回响", "样本约 0.2%", "只解释高赞评论"],
     "transition": "说后面怎么补"},
    {"id": "g12-end", "title": "后续", "section": "收尾", "minutes": 0.5,
     "purpose": "收尾并进入提问", "talk": ["补分工、扩样本、接图谱"],
     "transition": "结束，进入提问"},
]
notes[-1]["talk"] = ["补分工、扩样本、接图谱", "仓库里数据和脚本都在", "欢迎提问"]
_total = sum(n.get("minutes", 0) for n in notes)
for n in notes:
    if n.get("minutes"):
        n["minutes"] = max(0.5, round(n["minutes"] * 15.0 / _total * 2) / 2)
notes_js = "const SPEAKER_NOTES = " + json.dumps(notes, ensure_ascii=False, indent=2) + ";"
html = re.sub(r"const SPEAKER_NOTES = \[.*?\n\];", notes_js, html, flags=re.S)

(OUT / "index.html").write_text(html, encoding="utf-8")
print("生成", OUT / "index.html", len(S), "页")
