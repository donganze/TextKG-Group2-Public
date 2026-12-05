# -*- coding: utf-8 -*-
"""生成小组案例网页版汇报（19 页，带分析过程；标题与正文比例收紧）"""
import json
import re
from pathlib import Path

SK = Path(r"D:\工作区1\dsh-browser-install\pnpm-store\v11\projects\f0376bbf900ca7cd0a51ec3d3d8f3cdf\node_modules\dsh-guizang-design\skills\guizang-ppt-skill")
OUT = Path(r"C:\Users\donganze\Desktop\第二组_赛博朋克_小组作业\08_汇报\web")

html = (SK / "assets" / "template.html").read_text(encoding="utf-8")
html = html.replace("<title>[必填] 替换为 PPT 标题 · Deck Title</title>",
                    "<title>群像叙事下的共情断裂 · 第二组</title>")

# 标题不抢戏：正文整体放大，标题压下来
override = """
<style>
  .h-hero { font-size: 5.2vw !important; }
  .h-xl   { font-size: 3.4vw !important; }
  .h-sub  { font-size: 1.7vw !important; }
  .lead   { font-size: 1.12vw !important; line-height: 1.9 !important; }
  .kicker { font-size: .82vw !important; letter-spacing: .16em; }
  .stat-nb { font-size: 2.6vw !important; }
  .stat-label { font-size: .78vw !important; }
  .stat-note { font-size: .82vw !important; }
  .img-cap { font-size: .8vw !important; }
  .chrome div { font-size: .78vw !important; }
  .foot div { font-size: .72vw !important; }
</style>
"""
html = html.replace("</head>", override + "</head>")

S = []

S.append("""
<section class="slide hero dark" data-slide-id="g01-cover">
  <div class="chrome"><div>《文本数据采集与知识图谱》小组案例 · 第二组</div><div>2026.12</div></div>
  <div class="frame" style="display:grid; gap:2.6vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>第二组</div>
    <h1 class="h-hero" data-anim>群像叙事下的共情断裂</h1>
    <h2 class="h-sub" data-anim>《边缘行者》两季的字幕与评价对比</h2>
    <p class="lead" style="max-width:58vw" data-anim>
      项目统筹：董安泽　202521054070　信管 2503　·　成员（待补）
    </p>
  </div>
  <div class="foot"><div>零 LLM 合成，全部实采</div><div>— 2026 —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g02-why">
  <div class="chrome"><div>研究缘起</div><div>02 / 19</div></div>
  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>从心疼到吵架</div>
    <h2 class="h-xl" data-anim>两季，两种反应</h2>
    <p class="lead" style="margin-top:2.5vh; max-width:78vw" data-anim>
      第一季播完，弹幕最高频的是「太痛」（230 次）和「大卫」（183 次），观众是在为一个人难受；
      第二季播完，高频词换成「不是」（114 次）「就是」（85 次）「没有」（72 次），大家开始吵设定、吵叙事。
      同一个团队、同一个世界观，反应却是两样。我们不打算论证哪一季更好看，只想用能数的东西回答：
      人物被提得多集中、情感落在谁身上、分数为什么掉。
    </p>
  </div>
  <div class="foot"><div>Page 02</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g03-question">
  <div class="chrome"><div>研究问题</div><div>03 / 19</div></div>
  <div class="frame" style="padding-top:5vh">
    <div class="kicker" data-anim>三个可测量的问题</div>
    <h2 class="h-xl" data-anim>先把它拆成能算的东西</h2>
    <div class="grid-3" style="margin-top:4vh">
      <div class="stat-card" data-anim><div class="stat-label">Q1 结构</div><div class="stat-nb" style="font-size:2.2vw">集中度</div><div class="stat-note">人物提及是单核还是多核</div></div>
      <div class="stat-card" data-anim><div class="stat-label">Q2 评价</div><div class="stat-nb" style="font-size:2.2vw">分数与情绪</div><div class="stat-note">星级分布与负向词密度</div></div>
      <div class="stat-card" data-anim><div class="stat-label">Q3 关联</div><div class="stat-nb" style="font-size:2.2vw">谁带来分</div><div class="stat-note">提角色的短评分更高吗</div></div>
    </div>
    <p class="lead" style="margin-top:3.5vh; max-width:80vw">
      三个问题各对应一组指标，指标的计算口径下一页说清楚，避免各说各话。
    </p>
  </div>
  <div class="foot"><div>Page 03</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g04-data">
  <div class="chrome"><div>数据全景</div><div>04 / 19</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>四类语料</div>
    <h2 class="h-xl" data-anim>一共抓了多少</h2>
    <div class="grid-4" style="margin-top:3vh">
      <div class="stat-card" data-anim><div class="stat-label">字幕</div><div class="stat-nb">20 <span class="stat-unit">集</span></div><div class="stat-note">两季各 10 集，另有英文轨</div></div>
      <div class="stat-card" data-anim><div class="stat-label">豆瓣短评</div><div class="stat-nb">120 / 120</div><div class="stat-note">长评各 40 条（标题＋摘要）</div></div>
      <div class="stat-card" data-anim><div class="stat-label">B 站弹幕</div><div class="stat-nb" style="font-size:2.3vw">2129 / 1836</div><div class="stat-note">按分集采集</div></div>
      <div class="stat-card" data-anim><div class="stat-label">英文轨</div><div class="stat-nb" style="font-size:2.1vw">20529 / 18110</div><div class="stat-note">词数，用于人名匹配</div></div>
    </div>
    <p class="lead" style="margin-top:3.5vh; max-width:82vw">
      范围只到扳机社两季动画（S1 2022、S2 2026）；《赛博朋克 2077》游戏本体只当世界观背景，不进语料、不进统计。
    </p>
  </div>
  <div class="foot"><div>Page 04</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="g05-scrape-sub">
  <div class="chrome"><div>采集一 · 字幕</div><div>05 / 19</div></div>
  <div class="frame grid-2-7-5" style="padding-top:5vh">
    <div>
      <div class="kicker" data-anim>SubHD</div>
      <h2 class="h-xl" data-anim>字幕这关不算难</h2>
      <p class="lead" style="margin-top:2.5vh">
        两季各一个字幕包，S1 是简日双语，S2 是 Netflix 官方多语轨，带英文原声。
        下载页要登录，直接下载链接会失效，最后是手动拿包再解压。
      </p>
      <p class="lead" style="margin-top:2vh">
        包里混着日文、英文、特效字幕多条轨，先按文件名和编码筛出简体轨，再逐集切分成纯台词。
      </p>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim style="margin-top:5vh">
      <img src="images/shot-subhd.png" alt="字幕包下载留痕">
      <figcaption class="img-cap">S1 简日双语字幕包 · 2026-11-27 采集</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 05</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="g06-scrape-db">
  <div class="chrome"><div>采集二 · 豆瓣</div><div>06 / 19</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>三次尝试</div>
    <h2 class="h-xl" data-anim>120 条就是天花板</h2>
    <div class="grid-3" style="margin-top:4vh">
      <div class="stat-card" data-anim><div class="stat-label">① 公开接口</div><div class="stat-nb" style="font-size:1.9vw">120 条封顶</div><div class="stat-note">start 超过 120 直接返回空</div></div>
      <div class="stat-card" data-anim><div class="stat-label">② 网页版</div><div class="stat-nb" style="font-size:1.9vw">先解校验</div><div class="stat-note">sha512 算出 0000 开头的 nonce，深页仍 403</div></div>
      <div class="stat-card" data-anim><div class="stat-label">③ 取舍</div><div class="stat-nb" style="font-size:1.9vw">接受样本</div><div class="stat-note">每季 120 短评＋40 长评，只谈高赞倾向</div></div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:84vw; opacity:.8">
      这个取舍写进了局限：样本约占条目评价的 0.2%，结论只说高赞评论，不做总体推断。
    </p>
  </div>
  <div class="foot"><div>Page 06</div><div>— · —</div></div>
</section>

<section class="slide dark" data-slide-id="g07-scrape-bili">
  <div class="chrome"><div>采集三 · B 站</div><div>07 / 19</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>换了三次路</div>
    <h2 class="h-xl" data-anim>评论抓不动，改抓弹幕</h2>
    <div class="grid-3" style="margin-top:4vh">
      <div class="stat-card" data-anim><div class="stat-label">旧版评论接口</div><div class="stat-nb" style="font-size:1.9vw">12002</div><div class="stat-note">直接报错，拿不到</div></div>
      <div class="stat-card" data-anim><div class="stat-label">wbi 签名接口</div><div class="stat-nb" style="font-size:1.9vw">−403</div><div class="stat-note">补了 buvid 仍被拦</div></div>
      <div class="stat-card" data-anim><div class="stat-label">dm/list.so</div><div class="stat-nb" style="font-size:1.6vw">2129 / 1836</div><div class="stat-note">弹幕拿到，deflate 要手动解</div></div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:84vw; opacity:.8">
      弹幕与短评是两种文体，所以只做并置对照，不并进同一个语料池算总分。
    </p>
  </div>
  <div class="foot"><div>Page 07</div><div>— · —</div></div>
</section>

<section class="slide light" data-slide-id="g08-clean">
  <div class="chrome"><div>分析过程一 · 清洗</div><div>08 / 19</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>字幕怎么变成数字</div>
    <h2 class="h-xl" data-anim>四步清洗</h2>
    <div class="pipeline-section" style="margin-top:3vh">
      <div class="pipeline-label">01_字幕清洗.py</div>
      <div class="pipeline">
        <div class="step"><div class="step-nb">01</div><div class="step-title">选轨</div><div class="step-desc">只留简体中文轨</div></div>
        <div class="step"><div class="step-nb">02</div><div class="step-title">去标签</div><div class="step-desc">时间轴、样式、特效</div></div>
        <div class="step"><div class="step-nb">03</div><div class="step-title">去重</div><div class="step-desc">连续重复行只留一次</div></div>
        <div class="step"><div class="step-nb">04</div><div class="step-title">计数</div><div class="step-desc">去空白标点算有效字数</div></div>
      </div>
    </div>
    <p class="lead" style="margin-top:3.5vh; max-width:82vw">
      清洗后 S1 25,174 字、S2 28,862 字。有效字数的口径要统一，否则“每万字”的归一化就会漂。
    </p>
  </div>
  <div class="foot"><div>Page 08</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g09-metrics">
  <div class="chrome"><div>分析过程二 · 指标</div><div>09 / 19</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>四个指标怎么算</div>
    <h2 class="h-xl" data-anim>先把尺子定死</h2>
    <div class="grid-2-6-6" style="margin-top:3vh">
      <div>
        <p class="lead"><strong>每万字提及</strong>：某角色出现次数 ÷ 全季有效字数 × 10000</p>
        <p class="lead" style="margin-top:1.6vh"><strong>集中度 CV</strong>：各角色每万字频次的标准差 ÷ 均值，越大越“一个人扛戏”</p>
      </div>
      <div>
        <p class="lead"><strong>集间波动</strong>：每集字数同样算 CV，看节奏匀不匀</p>
        <p class="lead" style="margin-top:1.6vh"><strong>负向词密度</strong>：负向词命中数 ÷ 评论条数 × 100（弹幕按千条）</p>
      </div>
    </div>
    <p class="lead" style="margin-top:3vh; max-width:84vw; opacity:.8">
      两个分母别混：角色提及用“有效字数”，高频词用“jieba 词次”。同一个人两处次数不同（144 与 129）就是这个原因。
    </p>
  </div>
  <div class="foot"><div>Page 09</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g10-alias">
  <div class="chrome"><div>分析过程三 · 角色表</div><div>10 / 19</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>别名与边界</div>
    <h2 class="h-xl" data-anim>名字对不上，数就错了</h2>
    <p class="lead" style="max-width:82vw; margin-top:2.5vh">
      每个角色先编一张别名表（中文名、英文名、绰号），匹配时中文按子串、英文加词边界——
      单字母角色名 D 不加边界，会把 David、Dorio 里的 D 也数进去。
    </p>
    <p class="lead" style="max-width:82vw; margin-top:2vh">
      对不上的两处：微克英文是 Kingsley，台词里还有「Weak Kingsley」的双关；英文轨里出现 61 次的 Capri，
      中文角色表里没有对应译名，先标注待核。
    </p>
  </div>
  <div class="foot"><div>Page 10</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g11-length">
  <div class="chrome"><div>结果一 · 台词体量</div><div>11 / 19</div></div>
  <div class="frame grid-2-7-5" style="padding-top:5vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>字数与节奏</div>
        <h2 class="h-xl" data-anim>多了三千七，也更不匀</h2>
        <p class="lead" style="margin-top:2.5vh">
          S1 25,174 字、集均 2,517、集间 CV 0.11；S2 28,862 字、集均 2,886、CV 0.20。
          总量只多一点，节奏差很多——第二季有几集特别密，有几集明显松。
        </p>
      </div>
      <div class="callout" data-anim>
        多线并行的痕迹，先从这里露头。
        <div class="callout-src">— 集间波动翻倍</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-episodes.png" alt="每集字数">
      <figcaption class="img-cap">两季逐集字数</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 11</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g12-role">
  <div class="chrome"><div>结果二 · 角色集中度</div><div>12 / 19</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>谁在撑戏</div>
    <h2 class="h-xl" data-anim>从一个人扛戏，到几个人分摊</h2>
    <p class="lead" style="max-width:82vw; margin-top:2vh">
      S1 大卫 144 次（57.1/万字）、曼恩 56 次（22.2）、露西 52 次（20.6）；
      S2 塔莉亚 131 次（45.3）、D 102 次（35.3），四名主角之一的微克只有 7 次（2.4）。
    </p>
    <div class="grid-4" style="margin-top:4vh">
      <div class="stat-card" data-anim><div class="stat-label">S1 集中度</div><div class="stat-nb">1.11</div><div class="stat-note">10 人有提及</div></div>
      <div class="stat-card" data-anim><div class="stat-label">S2 集中度</div><div class="stat-nb">0.97</div><div class="stat-note">6 人有提及</div></div>
      <div class="stat-card" data-anim><div class="stat-label">S1 大卫</div><div class="stat-nb">57.1</div><div class="stat-note">次/万字，唯一主轴</div></div>
      <div class="stat-card" data-anim><div class="stat-label">S2 塔莉亚 / D</div><div class="stat-nb" style="font-size:2.2vw">45.3 / 35.3</div><div class="stat-note">两人分摊</div></div>
    </div>
  </div>
  <div class="foot"><div>Page 12</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g13-words">
  <div class="chrome"><div>结果三 · 语义重心</div><div>13 / 19</div></div>
  <div class="frame grid-2-7-5" style="padding-top:5vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>高频词差值</div>
        <h2 class="h-xl" data-anim>人退场，装置进场</h2>
        <p class="lead" style="margin-top:2.5vh">
          大卫 51.16 → 4.50（−46.66）、塔莉亚 0 → 41.17、露西 20.62 → 0；
          芯片 1.98 → 19.72、维达 0 → 14.19、罗曼 0 → 13.84；精神病 12.69 → 0。
        </p>
      </div>
      <div class="callout" data-anim>
        人的名字和病痛在退，零件和厂牌在进。
        <div class="callout-src">— 九个词的两季对比</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-words.png" alt="高频词对比">
      <figcaption class="img-cap">两季每万字</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 13</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g14-stars">
  <div class="chrome"><div>结果四 · 豆瓣星级</div><div>14 / 19</div></div>
  <div class="frame grid-2-7-5" style="padding-top:5vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>评价分布</div>
        <h2 class="h-xl" data-anim>五星几乎消失</h2>
        <p class="lead" style="margin-top:2.5vh">
          均分 3.76 → 2.78。五星 48 → 6，四星 24 → 21，三星 27 → 47，二星 14 → 34，一星 6 → 11。
          不是有人开始打低分，是原来愿意给五星的人不见了。
        </p>
      </div>
      <div class="callout" data-anim>
        负向词：每百条 30.8 → 51.7。
        <div class="callout-src">— 分布比均分更能说明问题</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-stars.png" alt="星级分布">
      <figcaption class="img-cap">两季短评星级</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 14</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g15-longreviews">
  <div class="chrome"><div>结果五 · 长评主题</div><div>15 / 19</div></div>
  <div class="frame grid-2-7-5" style="padding-top:5vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>40 条长评</div>
        <h2 class="h-xl" data-anim>从讲人，到讲片子</h2>
        <p class="lead" style="margin-top:2.5vh">
          第一季长评主题词围着人物和情绪转；第二季更多落在设定、叙事结构、剧情合理不合理上。
          短评看情绪，长评看论证，两边一起看才完整。
        </p>
      </div>
      <div class="callout" data-anim>
        同一个转折，在短评里是“失望”，在长评里是“为什么失望”。
        <div class="callout-src">— 两种文体两种信息</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-longreviews.png" alt="长评主题词">
      <figcaption class="img-cap">S1 前 10 词在两季的次数</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 15</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="g16-danmaku">
  <div class="chrome"><div>结果六 · B 站弹幕</div><div>16 / 19</div></div>
  <div class="frame grid-2-7-5" style="padding-top:5vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>即时反应</div>
        <h2 class="h-xl" data-anim>两个平台，同向变化</h2>
        <p class="lead" style="margin-top:2.5vh">
          弹幕条数 2129 / 1836，体量接近；负向词每千条 13.2 → 25.1，翻了一倍。
          S1 高频是「太痛」「月球」「重锤」，S2 换成「不是」「这个」「就是」。
        </p>
      </div>
      <div class="callout" data-anim>
        文体不同，只并置对照，不混池。
        <div class="callout-src">— 方法上的让步</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-danmaku.png" alt="弹幕负向词密度">
      <figcaption class="img-cap">每千条负向词</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 16</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g17-cross">
  <div class="chrome"><div>结果七 · 交叉归因</div><div>17 / 19</div></div>
  <div class="frame grid-2-7-5" style="padding-top:5vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>提到谁</div>
        <h2 class="h-xl" data-anim>分数就不一样了</h2>
        <p class="lead" style="margin-top:2.5vh">
          S1：提大卫 4.64（11 条）对没提的 3.67、提露西 4.71（7 条）对 3.70、提曼恩 4.50（2 条）对 3.75。
          S2：提 D 2.65（17 条）反而低于没提的 2.81；塔莉亚 3.00、罗曼 3.15 略高，但只有三四十条里的小样本。
        </p>
      </div>
      <div class="callout" data-anim>
        角色名在第一季是加分项，第二季不是了。
        <div class="callout-src">— 全篇最关键的一组数</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/chart-cross.png" alt="交叉提及">
      <figcaption class="img-cap">提到 / 没提到的均分</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 17</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="g18-limit">
  <div class="chrome"><div>机制与局限</div><div>18 / 19</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>三条线索</div>
    <h2 class="h-xl" data-anim>解释，和解释不了的部分</h2>
    <div class="grid-3" style="margin-top:3.5vh">
      <div class="stat-card" data-anim><div class="stat-label">机制一</div><div class="stat-nb" style="font-size:2vw">叙事分散</div><div class="stat-note">四人分摊，情感没有固定落点</div></div>
      <div class="stat-card" data-anim><div class="stat-label">机制二</div><div class="stat-nb" style="font-size:2vw">预期落差</div><div class="stat-note">第一季把标准抬得太高</div></div>
      <div class="stat-card" data-anim><div class="stat-label">机制三</div><div class="stat-nb" style="font-size:2vw">旧作回响</div><div class="stat-note">大卫还剩 20 次，但不是讲他</div></div>
    </div>
    <p class="lead" style="margin-top:3vh; max-width:84vw; opacity:.8">
      局限四条：样本约占 0.2%；提及次数是戏份的代理指标；情感用自建词表、没做人工标注；弹幕与短评文体不同。
    </p>
  </div>
  <div class="foot"><div>Page 18</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero dark" data-slide-id="g19-end">
  <div class="chrome"><div>后续</div><div>19 / 19</div></div>
  <div class="frame" style="display:grid; gap:3vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>接下来</div>
    <h1 class="h-hero" style="font-size:4.6vw; line-height:1.4" data-anim>
      <span style="display:block">补分工、扩样本、</span>
      <span style="display:block">把人物关系接成图谱。</span>
    </h1>
    <p class="lead" style="max-width:56vw" data-anim>谢谢老师，欢迎提问。</p>
  </div>
  <div class="foot"><div>第二组 · 董安泽 202521054070</div><div>— 2026.12 —</div></div>
</section>
""")

html = html.replace("<!-- SLIDES_HERE -->", "\n".join(S))

T = {
 "g01-cover": ("封面", "开场", 1, "交代题目与分工", ["两季对比，只谈动画", "游戏本体不进语料", "成员分工待补"], "先讲为什么做这个题"),
 "g02-why": ("研究缘起", "缘起", 2, "用弹幕反差引出问题", ["S1 弹幕在喊太痛", "S2 在吵不是、就是", "不问哪季好看，只问情感落在谁身上"], "把问题拆成可测的"),
 "g03-question": ("研究问题", "缘起", 1.5, "三个问题对应三组指标", ["结构：集中度", "评价：分数与负向词", "关联：提角色能不能加分"], "指标口径要说清楚"),
 "g04-data": ("数据全景", "数据", 1.5, "讲清语料规模与边界", ["字幕 20 集、短评 120+120", "弹幕 2129+1836", "只到动画，游戏不进统计"], "采集过程有不少坑"),
 "g05-scrape-sub": ("字幕采集", "数据", 1.5, "说明字幕怎么拿到、怎么筛轨", ["两个字幕包", "直接下载失效，手动拿包", "多条轨只留简体"], "豆瓣更难"),
 "g06-scrape-db": ("豆瓣采集", "数据", 2, "说明 120 条上限的来龙去脉", ["接口 120 条到顶", "网页版先解 sha512", "深页仍 403，接受这个样本"], "B 站也不顺"),
 "g07-scrape-bili": ("B 站采集", "数据", 1.5, "说明为什么改抓弹幕", ["评论接口 12002 与 -403", "改 dm/list.so 弹幕", "两季 2129 与 1836"], "数据有了，开始清洗"),
 "g08-clean": ("清洗流程", "方法", 1.5, "交代清洗四步", ["选轨、去标签、去重、计数", "有效字数口径要统一", "S1 25174、S2 28862"], "指标怎么算"),
 "g09-metrics": ("指标定义", "方法", 1.5, "把尺子定死", ["每万字、CV、集间波动", "负向词密度", "两个分母别混"], "角色表是另一个坑"),
 "g10-alias": ("角色表", "方法", 1.5, "说明别名与词边界", ["中文子串、英文加边界", "D 不加边界会误伤 David", "Kingsley、Capri 待核"], "开始看结果"),
 "g11-length": ("台词体量", "结果", 1.5, "节奏更不匀", ["25174 对 28862", "CV 0.11 到 0.20", "总量差不多，起伏不同"], "再看角色"),
 "g12-role": ("角色集中度", "结果", 2, "从单核到多核", ["大卫 57.1 独一档", "S2 塔莉亚 45.3、D 35.3", "微克只有 2.4"], "词频层面更清楚"),
 "g13-words": ("高频词", "结果", 1.5, "人的词退、装置进", ["大卫 −46.66", "芯片 +17.74", "精神病也退场"], "转到评价"),
 "g14-stars": ("星级", "结果", 2, "分数怎么掉的", ["均分 3.76 到 2.78", "五星 48 只剩 6", "负向词 30.8 到 51.7"], "长评补一层"),
 "g15-longreviews": ("长评主题", "结果", 1.5, "从讲人到讲片子", ["长评围着设定与叙事", "短评看情绪，长评看论证", "两种信息互补"], "再看另一个平台"),
 "g16-danmaku": ("弹幕", "结果", 1.5, "跨平台互证", ["负向 13.2 到 25.1", "高频词从太痛到不是", "只并置不混池"], "最后做交叉"),
 "g17-cross": ("交叉归因", "结果", 2, "提角色是否加分", ["S1 提大卫 4.64", "S2 提 D 只有 2.65", "小样本只作方向"], "把线索收一收"),
 "g18-limit": ("机制与局限", "结论", 1.5, "三条机制四条局限", ["分散、落差、回响", "样本 0.2%", "只解释高赞评论"], "说接下来"),
 "g19-end": ("后续", "收尾", 0.5, "收尾进入提问", ["补分工、扩样本", "把关系接成图谱", "数据和脚本都在仓库"], "结束，进入提问"),
}
notes = []
for sid, (title, section, minutes, purpose, talk, trans) in T.items():
    notes.append({"id": sid, "title": title, "section": section, "minutes": minutes,
                  "purpose": purpose, "talk": talk, "transition": trans})
_total = sum(n["minutes"] for n in notes)
for n in notes:
    n["minutes"] = max(0.5, round(n["minutes"] * 18.0 / _total * 2) / 2)

notes_js = "const SPEAKER_NOTES = " + json.dumps(notes, ensure_ascii=False, indent=2) + ";"
html = re.sub(r"const SPEAKER_NOTES = \[.*?\n\];", notes_js, html, flags=re.S)

(OUT / "index.html").write_text(html, encoding="utf-8")
print("生成", len(S), "页")
