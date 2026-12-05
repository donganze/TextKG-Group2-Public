# -*- coding: utf-8 -*-
"""结课汇报网页版 · 第二版（口语、短句、不端着）"""
import json
import re
from pathlib import Path

SK = Path(r"D:\工作区1\dsh-browser-install\pnpm-store\v11\projects\f0376bbf900ca7cd0a51ec3d3d8f3cdf\node_modules\dsh-guizang-design\skills\guizang-ppt-skill")
OUT = Path(r"C:\Users\donganze\Desktop\texthomework\信管2503董安泽202521054070\结课作业\汇报网页")
IMG = OUT / "images"

html = (SK / "assets" / "template.html").read_text(encoding="utf-8")
html = html.replace("<title>[必填] 替换为 PPT 标题 · Deck Title</title>",
                    "<title>从分词做到知识图谱 · 董安泽</title>")

S = []

S.append("""
<section class="slide hero dark" data-slide-id="s01-cover">
  <div class="chrome"><div>结课汇报 · 信管 2503</div><div>2026.12</div></div>
  <div class="frame" style="display:grid; gap:3.5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>五份作业</div>
    <h1 class="h-hero" data-anim>从分词做到知识图谱</h1>
    <h2 class="h-sub" data-anim>中间翻过几次车</h2>
    <div class="meta-row" data-anim><span>董安泽</span><span>·</span><span>202521054070</span></div>
  </div>
  <div class="foot"><div>做完十八项，缺一项</div><div>— 2026 —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s02-overview">
  <div class="chrome"><div>先看总数</div><div>02 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>十九个作业点</div>
    <h2 class="h-xl" data-anim>做完十八</h2>
    <p class="lead" style="margin-bottom:2vh" data-anim>差的那一项，最后一页说。</p>
    <div class="grid-6" style="margin-top:2vh">
      <div class="stat-card" data-anim><div class="stat-label">作业点</div><div class="stat-nb">19</div><div class="stat-note">五讲加起来</div></div>
      <div class="stat-card" data-anim><div class="stat-label">做完</div><div class="stat-nb">18</div><div class="stat-note">缺一张截图</div></div>
      <div class="stat-card" data-anim><div class="stat-label">文献</div><div class="stat-nb">1177 <span class="stat-unit">篇</span></div><div class="stat-note">情报学报十年</div></div>
      <div class="stat-card" data-anim><div class="stat-label">网络</div><div class="stat-nb">13 / 71</div><div class="stat-note">点 / 边</div></div>
      <div class="stat-card" data-anim><div class="stat-label">情感代码</div><div class="stat-nb">4 <span class="stat-unit">份</span></div><div class="stat-note">都跑通了</div></div>
      <div class="stat-card" data-anim><div class="stat-label">页数</div><div class="stat-nb">21</div><div class="stat-note">就是这份</div></div>
    </div>
  </div>
  <div class="foot"><div>Page 02</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero light" data-slide-id="s03-act1">
  <div class="chrome"><div>第 1 讲 · 分词</div><div>03 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>第 1 讲</div>
    <h1 class="h-hero" style="font-size:8vw" data-anim>先把词切对</h1>
    <p class="lead" style="max-width:52vw" data-anim>这一步错了，后面数出来的都不算数。</p>
  </div>
  <div class="foot"><div>— · —</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s04-thulac">
  <div class="chrome"><div>在线试一下分词</div><div>04 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>借个网页工具</div>
        <h2 class="h-xl" style="font-size:6vw; white-space:nowrap" data-anim>切出来长这样</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          微词云要扫码，NLPIR 打不开，用了清华那个演示页。
        </p>
      </div>
      <div class="callout" data-anim>
        每个词后面跟一个字母，那是词性。
        <div class="callout-src">— 原来分词还给词贴标签</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/04-thulac.png" alt="THULAC 分词结果">
      <figcaption class="img-cap">输入一句话，下面出带词性的结果</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 04</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s05-hello">
  <div class="chrome"><div>装完环境</div><div>05 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>Anaconda</div>
        <h2 class="h-xl" style="font-size:6vw; white-space:nowrap" data-anim>先跑一行</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          提示符前面有 (base)，说明在 Anaconda 里。中文要先 chcp 65001。
        </p>
      </div>
      <div class="callout" data-anim>
        折腾十几分钟，就为这一行。
        <div class="callout-src">— 环境这关躲不掉</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/05-hello.png" alt="Anaconda 运行结果">
      <figcaption class="img-cap">Hello World. Hello '董安泽'</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 05</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s06-pipeline">
  <div class="chrome"><div>001 到 004</div><div>06 / 21</div></div>
  <div class="frame">
    <div class="kicker">四份代码</div>
    <h2 class="h-xl">从切词到抽实体</h2>
    <div class="pipeline-section">
      <div class="pipeline-label">挨着做下来的</div>
      <div class="pipeline">
        <div class="step"><div class="step-nb">01</div><div class="step-title">切词</div><div class="step-desc">默认、加词典、去停用词</div></div>
        <div class="step"><div class="step-nb">02</div><div class="step-title">数词</div><div class="step-desc">企业年报的三组词</div></div>
        <div class="step"><div class="step-nb">03</div><div class="step-title">抽实体</div><div class="step-desc">大模型，关系限定几类</div></div>
        <div class="step"><div class="step-nb">04</div><div class="step-title">发现</div><div class="step-desc">词频说不清谁跟谁有关</div></div>
      </div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:70vw">
      第四步不是代码，是发现：数得出来，说不清关系。
    </p>
  </div>
  <div class="foot"><div>Page 06</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero dark" data-slide-id="s07-question1">
  <div class="chrome"><div>卡在这儿</div><div>07 / 21</div></div>
  <div class="frame" style="display:grid; gap:6vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>当时没想明白</div>
    <h1 class="h-hero" style="font-size:6.6vw; line-height:1.2" data-anim>
      <span style="display:block">数出来的数，</span>
      <span style="display:block">能说明关系吗？</span>
    </h1>
    <p class="lead" style="max-width:50vw" data-anim>说明不了。</p>
  </div>
  <div class="foot"><div>Page 07</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s08-5953">
  <div class="chrome"><div>一个具体的错</div><div>08 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>第 2 讲</div>
    <h2 class="h-xl" data-anim>59 和 53</h2>
    <p class="lead" style="margin-bottom:2vh" data-anim>“黄旭华”实际出现 59 次，分词只数到 53 次。</p>
    <div class="grid-3" style="margin-top:2vh">
      <div class="stat-card" data-anim><div class="stat-label">实际</div><div class="stat-nb">59</div><div class="stat-note">逐字能数到</div></div>
      <div class="stat-card" data-anim><div class="stat-label">分词</div><div class="stat-nb">53</div><div class="stat-note">少算了</div></div>
      <div class="stat-card" data-anim><div class="stat-label">差</div><div class="stat-nb">6</div><div class="stat-note">切没的</div></div>
    </div>
    <p class="lead" style="margin-top:2vh; max-width:66vw">
      被切成“黄旭 / 华为”了。一开始以为是统计写错，逐条对回去才发现。
    </p>
  </div>
  <div class="foot"><div>Page 08</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s09-quote-denominator">
  <div class="chrome"><div>记一笔</div><div>09 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>后来养成的习惯</div>
    <blockquote style="font-family:var(--serif-zh); font-weight:700; font-size:5.2vw; line-height:1.3; max-width:74vw">
      <span data-anim style="display:block">分母错了，</span>
      <span data-anim style="display:block">后面都白算。</span>
    </blockquote>
    <p class="lead" style="max-width:52vw; opacity:.7" data-anim>每张图之前，先翻一遍词表。</p>
  </div>
  <div class="foot"><div>Page 09</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s10-cnki">
  <div class="chrome"><div>情报学报 1177 篇</div><div>10 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>2017 到 2026</div>
        <h2 class="h-xl" style="font-size:5.6vw; white-space:nowrap" data-anim>热词换了三轮</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          深度学习 2020 年 16 次到顶。大语言模型 2026 年 10 次，当年最多。
        </p>
      </div>
      <div class="callout" data-anim>
        ChatGPT 2022 年底发布，这刊 2023 年还是 0 次。
        <div class="callout-src">— 期刊总慢一两年</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/10-cnki.png" alt="主题走势">
      <figcaption class="img-cap">重点主题逐年出现次数</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 10</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s11-clouds">
  <div class="chrome"><div>三张词云</div><div>11 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>第 3 讲</div>
    <h2 class="h-xl" data-anim>程序画的，和工具画的</h2>
    <div class="grid-3" style="margin-top:3vh">
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/11-cloud-rect.png" alt="矩形词云">
        <figcaption class="img-cap">程序 · 矩形版</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/11-cloud-silhouette.png" alt="剪影词云">
        <figcaption class="img-cap">程序 · 头像剪影</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/11-cloud-online.png" alt="在线词云">
        <figcaption class="img-cap">在线工具 · 免登录</figcaption>
      </figure>
    </div>
  </div>
  <div class="foot"><div>Page 11</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s12-quote-qr">
  <div class="chrome"><div>绕了个路</div><div>12 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>微词云</div>
    <blockquote style="font-family:var(--serif-zh); font-weight:700; font-size:5vw; line-height:1.3; max-width:76vw">
      <span data-anim style="display:block">流程都通了，</span>
      <span data-anim style="display:block">卡在扫码。</span>
    </blockquote>
    <p class="lead" style="max-width:58vw; opacity:.7" data-anim>
      换了免登录的工具，词先在本地切好再导进去，切词结果留了 txt。
    </p>
  </div>
  <div class="foot"><div>Page 12</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero light" data-slide-id="s13-act3">
  <div class="chrome"><div>第 3 讲 · 图谱</div><div>13 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>第 3 讲</div>
    <h1 class="h-hero" style="font-size:7.6vw" data-anim>把结构画出来</h1>
    <p class="lead" style="max-width:54vw" data-anim>词云看谁被提得多，关系图看谁跟谁有关。</p>
  </div>
  <div class="foot"><div>— · —</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s14-echarts">
  <div class="chrome"><div>三国 120 回</div><div>14 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>ECharts</div>
        <h2 class="h-xl" style="font-size:6vw; white-space:nowrap" data-anim>四张图</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          关系图：同一回出现就连线，不到 3 次不画。另外三张看出场、阵营、活跃区间。
        </p>
      </div>
      <div class="callout" data-anim>
        这条边是我定的：同一回出现。
        <div class="callout-src">— 比数台词更能看出人跟人的距离</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/14-echarts.png" alt="ECharts 四图">
      <figcaption class="img-cap">四张图一个数据文件，离线能开</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 14</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s15-network">
  <div class="chrome"><div>13 个点 71 条边</div><div>15 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>共现网络</div>
    <h2 class="h-xl" data-anim>换个布局，位置全变</h2>
    <div class="grid-2-6-6" style="margin-top:3vh">
      <figure class="frame-img fit-contain" style="height:44vh" data-anim>
        <img src="images/15-net-force.png" alt="力导向">
        <figcaption class="img-cap">力导向：刘关张曹诸葛在中间</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:44vh" data-anim>
        <img src="images/15-net-fr.png" alt="FR">
        <figcaption class="img-cap">FR：外圈那几个人被推开</figcaption>
      </figure>
    </div>
  </div>
  <div class="foot"><div>Page 15 · Gephi 装了没跑出结构，改用脚本</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s16-sentiment">
  <div class="chrome"><div>27 条餐厅评论</div><div>16 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>第 4 讲</div>
        <h2 class="h-xl" style="font-size:6vw; white-space:nowrap" data-anim>均值骗人</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          均值 0.6988，中位数 0.9270。几条差评把均值拽下来了。
        </p>
      </div>
      <div class="callout" data-anim>
        “就是太贵了”被判正面，0.9482。
        <div class="callout-src">— 转折词没认出来</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/16-timeline.png" alt="情感折线">
      <figcaption class="img-cap">27 条评论，按时间画的折线</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 16</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero dark" data-slide-id="s17-question2">
  <div class="chrome"><div>卡在这儿</div><div>17 / 21</div></div>
  <div class="frame" style="display:grid; gap:6vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>第 4 讲之后</div>
    <h1 class="h-hero" style="font-size:6.4vw; line-height:1.2" data-anim>
      <span style="display:block">模型说正面，</span>
      <span style="display:block">你信吗？</span>
    </h1>
    <p class="lead" style="max-width:52vw" data-anim>得先知道它在哪儿错。</p>
  </div>
  <div class="foot"><div>Page 17</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s18-link">
  <div class="chrome"><div>丁香园</div><div>18 / 21</div></div>
  <div class="frame">
    <div class="kicker">第 6 讲 · 案例</div>
    <h2 class="h-xl">一条链路</h2>
    <div class="pipeline-section">
      <div class="pipeline-label">从数据到场景</div>
      <div class="pipeline">
        <div class="step"><div class="step-nb">01</div><div class="step-title">数据</div><div class="step-desc">药品、指南、文献</div></div>
        <div class="step"><div class="step-nb">02</div><div class="step-title">实体</div><div class="step-desc">抽出来再对齐</div></div>
        <div class="step"><div class="step-nb">03</div><div class="step-title">检索</div><div class="step-desc">搜到的是实体</div></div>
        <div class="step"><div class="step-nb">04</div><div class="step-title">场景</div><div class="step-desc">临床警示、病历整理</div></div>
      </div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:76vw">
      我不太买账的地方：只讲提效，不给误诊率；图谱大不等于有用；出事谁负责没写进流程。
    </p>
  </div>
  <div class="foot"><div>Page 18</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s19-tools">
  <div class="chrome"><div>一张图三种画法</div><div>19 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>第 6 讲 · 工具</div>
    <h2 class="h-xl" data-anim>白板、代码、检索</h2>
    <div class="grid-3" style="margin-top:3vh">
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/19-board.png" alt="白板">
        <figcaption class="img-cap">白板：13 个人物 17 条关系</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/19-neo4j.png" alt="代码">
        <figcaption class="img-cap">代码：配 Cypher 能重建</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/19-dbpedia.png" alt="检索">
        <figcaption class="img-cap">检索：DBpedia 查“苏轼”</figcaption>
      </figure>
    </div>
  </div>
  <div class="foot"><div>Page 19 · 大词林 502，CN-DBpedia 查不到</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s20-missing">
  <div class="chrome"><div>没做完的</div><div>20 / 21</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>差三项</div>
    <h2 class="h-xl" data-anim>这三个没搞定</h2>
    <div class="grid-3" style="margin-top:4vh">
      <div class="stat-card" data-anim><div class="stat-label">第 4 讲</div><div class="stat-nb">没截</div><div class="stat-note">代码跑通了，忘了截图</div></div>
      <div class="stat-card" data-anim><div class="stat-label">第 3 讲</div><div class="stat-nb">换了</div><div class="stat-note">微词云要微信扫码</div></div>
      <div class="stat-card" data-anim><div class="stat-label">第 3 讲</div><div class="stat-nb">改了</div><div class="stat-note">Gephi 跑不出结构，用脚本</div></div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:72vw">
      硬凑一张反而更明显。README 里也这么写的。
    </p>
  </div>
  <div class="foot"><div>Page 20</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero dark" data-slide-id="s21-end">
  <div class="chrome"><div>就这些</div><div>21 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>一学期下来</div>
    <h1 class="h-hero" style="font-size:5.2vw; line-height:1.35" data-anim>
      <span style="display:block">分词是分母，</span>
      <span style="display:block">工具得自己试错。</span>
    </h1>
    <p class="lead" style="max-width:56vw" data-anim>谢谢老师。</p>
  </div>
  <div class="foot"><div>董安泽 · 202521054070</div><div>— 2026.12 —</div></div>
</section>
""")

html = html.replace("<!-- SLIDES_HERE -->", "\n".join(S))

notes = [
    {"id": "s01-cover", "title": "封面", "section": "开场", "minutes": 1,
     "purpose": "说自己做了哪些事", "talk": ["五份作业，从分词一直做到图谱", "中间有几处翻车，后面会说"],
     "transition": "先报个总数"},
    {"id": "s02-overview", "title": "总览", "section": "开场", "minutes": 1,
     "purpose": "交代完成度", "talk": ["十九项，做完十八", "缺的那项是截图，最后一页讲"],
     "transition": "从第一讲开始"},
    {"id": "s03-act1", "title": "第1讲", "section": "第1讲", "minutes": 0.5,
     "purpose": "把分词说成整条链的起点", "talk": ["分词错了，后面全歪"],
     "transition": "先看在线工具"},
    {"id": "s04-thulac", "title": "在线分词", "section": "第1讲", "minutes": 1.5,
     "purpose": "展示分词结果", "talk": ["微词云扫码，NLPIR 挂了，用清华的", "输出后面那些字母是词性"],
     "transition": "环境装好写第一行"},
    {"id": "s05-hello", "title": "Hello World", "section": "第1讲", "minutes": 1,
     "purpose": "证明环境能用", "talk": ["(base) 是在 Anaconda 里", "中文要先切编码"],
     "transition": "接下来四份代码"},
    {"id": "s06-pipeline", "title": "四份代码", "section": "第1讲", "minutes": 1.5,
     "purpose": "串起 001–004", "talk": ["切词、数词、抽实体", "最后发现词频说不清关系"],
     "transition": "这个问号留到后面"},
    {"id": "s07-question1", "title": "问题", "section": "第1讲", "minutes": 0.5,
     "purpose": "把问题摆出来", "talk": ["词频给的是点，不是线"],
     "transition": "第二讲撞了个具体的坑"},
    {"id": "s08-5953", "title": "59 和 53", "section": "第2讲", "minutes": 2,
     "purpose": "用数字说明分词的影响", "talk": ["实际 59，只数到 53", "切成黄旭/华为了", "一开始以为统计写错"],
     "transition": "所以有后面那句话"},
    {"id": "s09-quote-denominator", "title": "分母", "section": "第2讲", "minutes": 0.5,
     "purpose": "留一句记着的话", "talk": ["后来每张图先看词表"],
     "transition": "看 CNKI"},
    {"id": "s10-cnki", "title": "CNKI", "section": "第2讲", "minutes": 2,
     "purpose": "说明热词的更替", "talk": ["1177 篇，深度学习 2020 到顶", "大模型 2026 年最多", "期刊比事件慢一两年"],
     "transition": "第三讲开始画图"},
    {"id": "s11-clouds", "title": "词云", "section": "第3讲", "minutes": 1.5,
     "purpose": "对比程序和工具", "talk": ["程序版能调字号和排版", "在线版省事但看不见切词"],
     "transition": "在线工具还卡了一次"},
    {"id": "s12-quote-qr", "title": "扫码", "section": "第3讲", "minutes": 1,
     "purpose": "说一次绕路", "talk": ["微词云最后要微信", "换了免登录的，本地先切好"],
     "transition": "除了频率还要看结构"},
    {"id": "s13-act3", "title": "第3讲", "section": "第3讲", "minutes": 0.5,
     "purpose": "区分两种图", "talk": ["词云看频率，关系图看结构"],
     "transition": "先看 ECharts"},
    {"id": "s14-echarts", "title": "ECharts", "section": "第3讲", "minutes": 2,
     "purpose": "四张图各答一个问题", "talk": ["同回出现就连线，不到三次不画", "另三张看出场、阵营、活跃区间"],
     "transition": "共现网络换了工具"},
    {"id": "s15-network", "title": "共现网络", "section": "第3讲", "minutes": 2,
     "purpose": "说明布局会改读法", "talk": ["13 个点 71 条边", "左图中间是刘关张曹诸葛", "Gephi 装了没跑出结构，用脚本"],
     "transition": "第四讲换成情感"},
    {"id": "s16-sentiment", "title": "情感", "section": "第4讲", "minutes": 2,
     "purpose": "说明均值不可靠", "talk": ["均值 0.6988，中位数 0.9270", "就是太贵了被判正面"],
     "transition": "所以模型的话不能全信"},
    {"id": "s17-question2", "title": "问题", "section": "第4讲", "minutes": 0.5,
     "purpose": "收一下", "talk": ["先知道它在哪儿错"],
     "transition": "最后讲图谱"},
    {"id": "s18-link", "title": "丁香园", "section": "第6讲", "minutes": 2,
     "purpose": "讲图谱在业务里的位置", "talk": ["数据到实体到检索到场景", "我的三条不买账"],
     "transition": "工具画了三张图"},
    {"id": "s19-tools", "title": "三种画法", "section": "第6讲", "minutes": 2,
     "purpose": "一张图三种做法", "talk": ["白板先想关系", "代码配 Cypher", "平台用 DBpedia，大词林挂了"],
     "transition": "最后说没做完的"},
    {"id": "s20-missing", "title": "没做完", "section": "收尾", "minutes": 1,
     "purpose": "不绕过去", "talk": ["截图没截", "微词云扫码", "Gephi 跑不出"],
     "transition": "一句话收尾"},
    {"id": "s21-end", "title": "收尾", "section": "收尾", "minutes": 0.5,
     "purpose": "结束", "talk": ["分词是分母", "工具得自己试错"],
     "transition": "结束，提问"},
]

EXTRA = {
 "s01-cover": "大概十五分钟，讲完留两分钟提问",
 "s02-overview": "数字都来自仓库里的文件",
 "s03-act1": "这一讲看着简单，其实最容易出错",
 "s04-thulac": "截图和说明都放在作业截图文件夹",
 "s05-hello": "脚本也留了，换台机器能复现",
 "s06-pipeline": "四份代码是接着做的，不是一个套路",
 "s07-question1": "这个问号后来变成课题",
 "s08-5953": "差的那六次都记在词表里",
 "s09-quote-denominator": "这算是一次教训",
 "s10-cnki": "数据是四批导出来合并去重的",
 "s11-clouds": "三张用的是同一份文本",
 "s12-quote-qr": "换工具之后切词反而看得见",
 "s13-act3": "图表开始有信息量",
 "s14-echarts": "四张图做成一个离线页面",
 "s15-network": "两张图同一份数据",
 "s16-sentiment": "差评是真实的低分",
 "s17-question2": "下一讲用关系补上一点",
 "s18-link": "材料是 2025 年的公开文章",
 "s19-tools": "平台检索用了能打开的那个",
 "s20-missing": "缺的地方都在 README 里",
 "s21-end": "就到这儿",
}
for n in notes:
    if len(n.get("talk", [])) < 3 and n["id"] in EXTRA:
        n["talk"].append(EXTRA[n["id"]])
total = sum(n.get("minutes", 0) for n in notes)
for n in notes:
    if n.get("minutes"):
        n["minutes"] = max(0.5, round(n["minutes"] * 15.0 / total * 2) / 2)


EXTRA2 = {
 "s03-act1": "切错一个词，统计就少一次",
 "s07-question1": "词频只能当关注度用",
 "s09-quote-denominator": "图再好看也要先验分母",
 "s13-act3": "图的作用是把结构露出来",
 "s17-question2": "模型能给草稿，不能给结论",
}
for n in notes:
    if len(n.get("talk", [])) < 3 and n["id"] in EXTRA2:
        n["talk"].append(EXTRA2[n["id"]])

notes_js = "const SPEAKER_NOTES = " + json.dumps(notes, ensure_ascii=False, indent=2) + ";"
html = re.sub(r"const SPEAKER_NOTES = \[.*?\n\];", notes_js, html, flags=re.S)

(OUT / "index.html").write_text(html, encoding="utf-8")
print("ok", len(S), "页")
