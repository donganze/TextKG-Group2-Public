# -*- coding: utf-8 -*-
"""生成结课汇报网页版 PPT（歸藏 guizang-ppt-skill · 风格 A 电子杂志）"""
import re
from pathlib import Path

SK = Path(r"D:\工作区1\dsh-browser-install\pnpm-store\v11\projects\f0376bbf900ca7cd0a51ec3d3d8f3cdf\node_modules\dsh-guizang-design\skills\guizang-ppt-skill")
ROOT = Path(r"C:\Users\donganze\Desktop\texthomework")
OUT = ROOT / "结课作业" / "汇报网页"
IMG = OUT / "images"
OUT.mkdir(parents=True, exist_ok=True)
IMG.mkdir(exist_ok=True)

html = (SK / "assets" / "template.html").read_text(encoding="utf-8")

# ---------- 1. 标题 ----------
html = html.replace("<title>[必填] 替换为 PPT 标题 · Deck Title</title>",
                    "<title>从分词做到知识图谱 · 董安泽结课汇报</title>")

# ---------- 2. 页面 ----------
S = []

S.append("""
<section class="slide hero dark" data-slide-id="s01-cover">
  <div class="chrome"><div>文本数据采集与知识图谱 · 结课汇报</div><div>2026.12</div></div>
  <div class="frame" style="display:grid; gap:3.5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>结课汇报 · 信管 2503</div>
    <h1 class="h-hero" data-anim>从分词做到知识图谱</h1>
    <h2 class="h-sub" data-anim>这学期做的五份作业，和踩过的坑</h2>
    <p class="lead" style="max-width:58vw" data-anim>19 个作业点，做完 18 个。没做完的那几项，最后单独一页说清楚。</p>
    <div class="meta-row" data-anim><span>董安泽</span><span>·</span><span>202521054070</span></div>
  </div>
  <div class="foot"><div>一学期的实验记录</div><div>— 2026 —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s02-overview">
  <div class="chrome"><div>总览 · Overview</div><div>02 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>先给个总览</div>
    <h2 class="h-xl" data-anim>一学期，19 个作业点</h2>
    <p class="lead" style="margin-bottom:2vh" data-anim>做完 18 个，缺 1 个：第 4 讲的代码运行截图。</p>
    <div class="grid-6" style="margin-top:2vh">
      <div class="stat-card" data-anim><div class="stat-label">作业点</div><div class="stat-nb">19</div><div class="stat-note">五讲合计</div></div>
      <div class="stat-card" data-anim><div class="stat-label">已完成</div><div class="stat-nb">18</div><div class="stat-note">缺一张截图</div></div>
      <div class="stat-card" data-anim><div class="stat-label">文献</div><div class="stat-nb">1177 <span class="stat-unit">篇</span></div><div class="stat-note">情报学报十年</div></div>
      <div class="stat-card" data-anim><div class="stat-label">网络</div><div class="stat-nb">13 / 71</div><div class="stat-note">节点 / 边</div></div>
      <div class="stat-card" data-anim><div class="stat-label">情感代码</div><div class="stat-nb">4 <span class="stat-unit">份</span></div><div class="stat-note">跑通并截图</div></div>
      <div class="stat-card" data-anim><div class="stat-label">汇报页数</div><div class="stat-nb">21</div><div class="stat-note">就是这份</div></div>
    </div>
  </div>
  <div class="foot"><div>Page 02 · 作业点总览</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero light" data-slide-id="s03-act1">
  <div class="chrome"><div>第 1 讲 · 分词与实体抽取</div><div>03 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>第 1 讲</div>
    <h1 class="h-hero" style="font-size:8vw" data-anim>先把词切对</h1>
    <p class="lead" style="max-width:52vw" data-anim>分词是分母。分母错了，后面统计再漂亮也没用。</p>
  </div>
  <div class="foot"><div>第一讲引子</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s04-thulac">
  <div class="chrome"><div>第 1 讲 · 在线分词</div><div>04 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>借个在线工具</div>
        <h2 class="h-xl" style="font-size:6vw; white-space:nowrap" data-anim>分词长什么样</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          微词云要扫码，NLPIR 官网打不开，最后用清华 THULAC 的演示页。
        </p>
      </div>
      <div class="callout" data-anim>
        分词不是把字切开，<br>是给每个词贴一个身份。
        <div class="callout-src">— 跑完这次才明白</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/04-thulac.png" alt="THULAC 在线分词结果">
      <figcaption class="img-cap">输入一句讲知识图谱的话，输出带词性</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 04 · 在线分词</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s05-hello">
  <div class="chrome"><div>第 1 讲 · 环境</div><div>05 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>Anaconda</div>
        <h2 class="h-xl" style="font-size:6vw; white-space:nowrap" data-anim>第一行代码</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          提示符里带着 (base)，说明进的是 Anaconda 环境；中文能输出，靠的是先把编码切成 UTF-8。
        </p>
      </div>
      <div class="callout" data-anim>
        就为了这一行，折腾了十几分钟。
        <div class="callout-src">— 环境这关，绕不过去</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/05-hello.png" alt="Anaconda 运行 Hello World">
      <figcaption class="img-cap">Hello World. Hello '董安泽'</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 05 · Hello World</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s06-pipeline">
  <div class="chrome"><div>第 1 讲 · 四步</div><div>06 / 21</div></div>
  <div class="frame">
    <div class="kicker">第 1 讲的四个动作</div>
    <h2 class="h-xl">从切词到抽实体</h2>
    <div class="pipeline-section">
      <div class="pipeline-label">001–004 · 四份代码</div>
      <div class="pipeline">
        <div class="step"><div class="step-nb">01</div><div class="step-title">切词</div><div class="step-desc">默认 / 加词典 / 去停用词</div></div>
        <div class="step"><div class="step-nb">02</div><div class="step-title">数词</div><div class="step-desc">企业年报的三组词频</div></div>
        <div class="step"><div class="step-nb">03</div><div class="step-title">抽实体</div><div class="step-desc">大模型 + 固定关系集</div></div>
        <div class="step"><div class="step-nb">04</div><div class="step-title">发现</div><div class="step-desc">词频说不清关系</div></div>
      </div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:70vw">
      数得出来，但说不清谁影响谁——这是第 1 讲留给我最大的问号。
    </p>
  </div>
  <div class="foot"><div>Page 06 · 第 1 讲流程</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero dark" data-slide-id="s07-question1">
  <div class="chrome"><div>第 1 讲留下的问题</div><div>07 / 21</div></div>
  <div class="frame" style="display:grid; gap:6vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>The Question</div>
    <h1 class="h-hero" style="font-size:6.6vw; line-height:1.2" data-anim>
      <span style="display:block">数出来的数，</span>
      <span style="display:block">能说明关系吗？</span>
    </h1>
    <p class="lead" style="max-width:50vw" data-anim>词频给的是点，关系得靠别的办法。</p>
  </div>
  <div class="foot"><div>Page 07 · 问题</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s08-5953">
  <div class="chrome"><div>第 2 讲 · 一个具体的坑</div><div>08 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>差的那 6 次</div>
    <h2 class="h-xl" data-anim>59 和 53</h2>
    <p class="lead" style="margin-bottom:2vh" data-anim>“黄旭华”文本里实际出现 59 次，分词只数到 53 次。</p>
    <div class="grid-3" style="margin-top:3vh">
      <div class="stat-card" data-anim><div class="stat-label">实际出现</div><div class="stat-nb">59</div><div class="stat-note">文本里逐字能数到</div></div>
      <div class="stat-card" data-anim><div class="stat-label">分词统计</div><div class="stat-nb">53</div><div class="stat-note">少了的那些去哪了</div></div>
      <div class="stat-card" data-anim><div class="stat-label">差额</div><div class="stat-nb">6</div><div class="stat-note">全是切错的</div></div>
    </div>
    <p class="lead" style="margin-top:3vh; max-width:72vw">
      原因很土：被切成了“黄旭 / 华为”这类。我一开始以为是统计写错，逐条对回去才发现是切词。
    </p>
  </div>
  <div class="foot"><div>Page 08 · 59 与 53</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s09-quote-denominator">
  <div class="chrome"><div>第 2 讲 · 记一笔</div><div>09 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>Quote</div>
    <blockquote style="font-family:var(--serif-zh); font-weight:700; font-size:5.4vw; line-height:1.25; max-width:74vw">
      <span data-anim style="display:block">“分母错了，</span>
      <span data-anim style="display:block">后面算什么都不对。”</span>
    </blockquote>
    <p class="lead" style="max-width:52vw; opacity:.7" data-anim>所以后面每一张图，我都先看一遍词表。</p>
  </div>
  <div class="foot"><div>Page 09 · 一句话</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s10-cnki">
  <div class="chrome"><div>第 2 讲 · CNKI</div><div>10 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>情报学报 2017–2026</div>
        <h2 class="h-xl" style="font-size:6vw; white-space:nowrap" data-anim>十年三次主角</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          1177 篇文献。深度学习 2020 年 16 次到顶；大语言模型 2026 年 10 次，已经是当年第一。
        </p>
      </div>
      <div class="callout" data-anim>
        ChatGPT 2022 年底发布，<br>这本刊 2023 年还是 0 次。
        <div class="callout-src">— 期刊比技术事件慢一两年</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/10-cnki.png" alt="重点主题年度走势">
      <figcaption class="img-cap">重点主题的年度走势</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 10 · CNKI 趋势</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s11-clouds">
  <div class="chrome"><div>第 3 讲 · 词云</div><div>11 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>三张词云</div>
    <h2 class="h-xl" data-anim>程序画的，和工具画的</h2>
    <div class="grid-3" style="margin-top:3vh">
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/11-cloud-rect.png" alt="黄旭华词云 矩形版">
        <figcaption class="img-cap">程序 · 矩形版 3200×2000</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/11-cloud-silhouette.png" alt="黄旭华词云 头像剪影版">
        <figcaption class="img-cap">程序 · 头像剪影版</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/11-cloud-online.png" alt="在线工具词云">
        <figcaption class="img-cap">在线工具 · 免登录那个</figcaption>
      </figure>
    </div>
  </div>
  <div class="foot"><div>Page 11 · 词云三张</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s12-quote-qr">
  <div class="chrome"><div>第 3 讲 · 一次绕路</div><div>12 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>微词云</div>
    <blockquote style="font-family:var(--serif-zh); font-weight:700; font-size:5.2vw; line-height:1.25; max-width:76vw">
      <span data-anim style="display:block">“流程都走通了，</span>
      <span data-anim style="display:block">最后一步卡在扫码。”</span>
    </blockquote>
    <p class="lead" style="max-width:58vw; opacity:.7" data-anim>
      换了免登录的 Word Cloud Generator，先把词在本地切好再导入，切词结果留了 txt 能核对。
    </p>
  </div>
  <div class="foot"><div>Page 12 · 在线词云</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero light" data-slide-id="s13-act3">
  <div class="chrome"><div>第 3 讲 · 词云与图谱</div><div>13 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>第 3 讲</div>
    <h1 class="h-hero" style="font-size:7.6vw" data-anim>看得见的图</h1>
    <p class="lead" style="max-width:52vw" data-anim>词云看频率，关系图看结构，两种图回答的不是一个问题。</p>
  </div>
  <div class="foot"><div>第三讲引子</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s14-echarts">
  <div class="chrome"><div>第 3 讲 · ECharts</div><div>14 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>三国演义 120 回</div>
        <h2 class="h-xl" style="font-size:5.6vw; white-space:nowrap" data-anim>四张图，四个问题</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          关系图：同回出现就连线，同回不到 3 次不画。另三张是逐回出场、阵营人数、活跃区间。
        </p>
      </div>
      <div class="callout" data-anim>
        “同回出现”这条边是我自己定的。<br>它比数台词更能看出人物结构。
        <div class="callout-src">— 一个设计决定</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/14-echarts.png" alt="ECharts 四图总览">
      <figcaption class="img-cap">四张图共用一个数据文件，离线可开</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 14 · ECharts</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s15-network">
  <div class="chrome"><div>第 3 讲 · 共现网络</div><div>15 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>13 个节点 · 71 条边</div>
    <h2 class="h-xl" data-anim>换布局，位置就变</h2>
    <div class="grid-2-6-6" style="margin-top:3vh">
      <figure class="frame-img fit-contain" style="height:44vh" data-anim>
        <img src="images/15-net-force.png" alt="力导向布局">
        <figcaption class="img-cap">力导向：刘关张曹诸葛挤在中间</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:44vh" data-anim>
        <img src="images/15-net-fr.png" alt="Fruchterman-Reingold 布局">
        <figcaption class="img-cap">FR：外圈人物被推得更远</figcaption>
      </figure>
    </div>
  </div>
  <div class="foot"><div>Page 15 · Gephi 没跑出结构，改用脚本出图</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s16-sentiment">
  <div class="chrome"><div>第 4 讲 · 情感分析</div><div>16 / 21</div></div>
  <div class="frame grid-2-7-5" style="padding-top:6vh">
    <div style="display:flex; flex-direction:column; justify-content:space-between; gap:3vh">
      <div>
        <div class="kicker" data-anim>27 条餐厅评论</div>
        <h2 class="h-xl" style="font-size:5.6vw; white-space:nowrap" data-anim>均值会骗人</h2>
        <p class="lead" style="margin-top:3vh" data-anim>
          均值 0.6988，中位数 0.9270。多数评论很高分，几条极低分把均值拽了下来。
        </p>
      </div>
      <div class="callout" data-anim>
        “东西是好东西，就是太贵了”<br>被判成正面，0.9482。
        <div class="callout-src">— 转折句按词加权看不见</div>
      </div>
    </div>
    <figure class="frame-img r-16x10 fit-contain" data-anim>
      <img src="images/16-timeline.png" alt="情感时间线">
      <figcaption class="img-cap">27 条评论的情感折线</figcaption>
    </figure>
  </div>
  <div class="foot"><div>Page 16 · 情感分析</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero dark" data-slide-id="s17-question2">
  <div class="chrome"><div>第 4 讲留下的问题</div><div>17 / 21</div></div>
  <div class="frame" style="display:grid; gap:6vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>The Question</div>
    <h1 class="h-hero" style="font-size:6.4vw; line-height:1.2" data-anim>
      <span style="display:block">模型说正面，</span>
      <span style="display:block">你信吗？</span>
    </h1>
    <p class="lead" style="max-width:52vw" data-anim>先摸清它在哪儿会错，再决定信几分。</p>
  </div>
  <div class="foot"><div>Page 17 · 问题</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s18-link">
  <div class="chrome"><div>第 6 讲 · 丁香园</div><div>18 / 21</div></div>
  <div class="frame">
    <div class="kicker">知识图谱怎么接进业务</div>
    <h2 class="h-xl">一条链路</h2>
    <div class="pipeline-section">
      <div class="pipeline-label">数据 → 实体 → 检索 → 场景</div>
      <div class="pipeline">
        <div class="step"><div class="step-nb">01</div><div class="step-title">数据</div><div class="step-desc">药品、指南、文献</div></div>
        <div class="step"><div class="step-nb">02</div><div class="step-title">实体</div><div class="step-desc">抽出来再对齐</div></div>
        <div class="step"><div class="step-nb">03</div><div class="step-title">检索</div><div class="step-desc">搜到的是实体不是网页</div></div>
        <div class="step"><div class="step-nb">04</div><div class="step-title">场景</div><div class="step-desc">临床警示 / 病历整理</div></div>
      </div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:74vw">
      我的意见三条：只讲提效不给指标；图谱大不是门槛，更新和溯源才是；出事谁负责，得写进流程。
    </p>
  </div>
  <div class="foot"><div>Page 18 · 丁香园</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide light" data-slide-id="s19-tools">
  <div class="chrome"><div>第 6 讲 · 工具</div><div>19 / 21</div></div>
  <div class="frame" style="padding-top:3vh">
    <div class="kicker" data-anim>同一张图，画了三种</div>
    <h2 class="h-xl" data-anim>白板、代码、检索</h2>
    <div class="grid-3" style="margin-top:3vh">
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/19-board.png" alt="白板建模">
        <figcaption class="img-cap">白板：13 实体 16 关系</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/19-neo4j.png" alt="编程绘制">
        <figcaption class="img-cap">编程：配 Cypher 可复现</figcaption>
      </figure>
      <figure class="frame-img fit-contain" style="height:34vh" data-anim>
        <img src="images/19-dbpedia.png" alt="DBpedia 检索">
        <figcaption class="img-cap">检索：DBpedia 查「苏轼」</figcaption>
      </figure>
    </div>
  </div>
  <div class="foot"><div>Page 19 · 图谱三种画法 · 大词林 502，CN-DBpedia 查不到</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide dark" data-slide-id="s20-missing">
  <div class="chrome"><div>收尾 · 没做完的</div><div>20 / 21</div></div>
  <div class="frame" style="padding-top:4vh">
    <div class="kicker" data-anim>缺就是缺</div>
    <h2 class="h-xl" data-anim>三项没做到位</h2>
    <div class="grid-3" style="margin-top:4vh">
      <div class="stat-card" data-anim><div class="stat-label">第 4 讲</div><div class="stat-nb">缺</div><div class="stat-note">代码运行截图没单独截</div></div>
      <div class="stat-card" data-anim><div class="stat-label">第 3 讲</div><div class="stat-nb">换</div><div class="stat-note">微词云要扫码，换了工具</div></div>
      <div class="stat-card" data-anim><div class="stat-label">第 3 讲</div><div class="stat-nb">改</div><div class="stat-note">Gephi 没跑出结构，改脚本</div></div>
    </div>
    <p class="lead" style="margin-top:4vh; max-width:72vw">
      硬凑一张图反而更难看。这几项在仓库的 README 里也如实写着。
    </p>
  </div>
  <div class="foot"><div>Page 20 · 未完成项</div><div>— · —</div></div>
</section>
""")

S.append("""
<section class="slide hero dark" data-slide-id="s21-end">
  <div class="chrome"><div>最后</div><div>21 / 21</div></div>
  <div class="frame" style="display:grid; gap:5vh; align-content:center; min-height:80vh">
    <div class="kicker" data-anim>这学期真正记住的</div>
    <h1 class="h-hero" style="font-size:5.4vw; line-height:1.3" data-anim>
      <span style="display:block">分词是分母，</span>
      <span style="display:block">工具要去试它错在哪。</span>
    </h1>
    <p class="lead" style="max-width:56vw" data-anim>谢谢老师。</p>
  </div>
  <div class="foot"><div>董安泽 · 202521054070</div><div>— 2026.12 —</div></div>
</section>
""")

html = html.replace("<!-- SLIDES_HERE -->", "\n".join(S))

# ---------- 3. 演讲备注 ----------
notes = [
    {"id": "s01-cover", "title": "封面", "section": "开场", "minutes": 1,
     "purpose": "一句说清这学期做了什么", "talk": ["五讲作业，从分词一直做到知识图谱", "今天不只讲做成的，也讲没做成的"],
     "transition": "先给一个总览，让大家知道规模"},
    {"id": "s02-overview", "title": "作业点总览", "section": "开场", "minutes": 1,
     "purpose": "用数字交代完成度", "talk": ["19 个点做完 18 个", "缺的那一项后面单独说"],
     "transition": "从第 1 讲开始讲"},
    {"id": "s03-act1", "title": "第 1 讲引子", "section": "第1讲", "minutes": 0.5,
     "purpose": "把分词定位成整个流程的分母", "talk": ["分词错了，后面统计再好看也没意义"],
     "transition": "先看在线工具长什么样"},
    {"id": "s04-thulac", "title": "在线分词", "section": "第1讲", "minutes": 1.5,
     "purpose": "展示在线分词结果", "talk": ["微词云要扫码，NLPIR 打不开，用了清华 THULAC", "输出带词性，能看到词被贴了身份"],
     "transition": "环境搭好后写第一行代码"},
    {"id": "s05-hello", "title": "Hello World", "section": "第1讲", "minutes": 1,
     "purpose": "证明环境可用", "talk": ["(base) 是 Anaconda 环境", "中文输出要先切 UTF-8"],
     "transition": "接下来看四份代码做了什么"},
    {"id": "s06-pipeline", "title": "第1讲流程", "section": "第1讲", "minutes": 1.5,
     "purpose": "串起 001–004", "talk": ["切词、数词、抽实体", "最后发现词频说不清关系"],
     "transition": "这个问号一直留到后面"},
    {"id": "s07-question1", "title": "问题页", "section": "第1讲", "minutes": 0.5,
     "purpose": "把问题抛出来", "talk": ["词频给的是点，不是线"],
     "transition": "第 2 讲就撞上一个具体的坑"},
    {"id": "s08-5953", "title": "59 与 53", "section": "第2讲", "minutes": 2,
     "purpose": "用一个具体数字说明分词影响", "talk": ["实际 59 次，分词只数到 53", "差的 6 次是切成了黄旭/华为", "一开始以为统计写错"],
     "transition": "所以有后面那句话"},
    {"id": "s09-quote-denominator", "title": "分母错了", "section": "第2讲", "minutes": 0.5,
     "purpose": "留一句能记住的话", "talk": ["之后每张图我都先看词表"],
     "transition": "接着看 CNKI 的十年趋势"},
    {"id": "s10-cnki", "title": "CNKI 趋势", "section": "第2讲", "minutes": 2,
     "purpose": "说明热词更替的节奏", "talk": ["1177 篇，深度学习 2020 年 16 次到顶", "大语言模型 2026 年 10 次", "期刊比技术事件慢一两年"],
     "transition": "第 3 讲开始做图"},
    {"id": "s11-clouds", "title": "词云三张", "section": "第3讲", "minutes": 2,
     "purpose": "对比程序与工具生成", "talk": ["程序版能控字号和排版", "在线版省事但看不见切词"],
     "transition": "在线工具这里还卡过一次"},
    {"id": "s12-quote-qr", "title": "扫码这一关", "section": "第3讲", "minutes": 1,
     "purpose": "如实说一次绕路", "talk": ["微词云流程都通，最后要扫码", "换成免登录工具，先把词在本地切好"],
     "transition": "除了频率，还要看结构"},
    {"id": "s13-act3", "title": "第3讲引子", "section": "第3讲", "minutes": 0.5,
     "purpose": "区分频率与结构", "talk": ["词云回答谁被提得多，关系图回答谁和谁有关"],
     "transition": "先看 ECharts"},
    {"id": "s14-echarts", "title": "ECharts 四图", "section": "第3讲", "minutes": 2,
     "purpose": "展示四张图各答一个问题", "talk": ["同回出现就连线，不到 3 次不画", "另三张分别看出场、阵营、活跃区间"],
     "transition": "共现网络换了个工具"},
    {"id": "s15-network", "title": "共现网络", "section": "第3讲", "minutes": 2,
     "purpose": "说明布局会改变读法", "talk": ["13 节点 71 条边", "左图中心是刘关张曹诸葛，右图外圈被推开", "Gephi 装了但没跑出结构，最后用脚本"],
     "transition": "第 4 讲换到情感"},
    {"id": "s16-sentiment", "title": "情感分析", "section": "第4讲", "minutes": 2,
     "purpose": "说明均值会骗人", "talk": ["均值 0.6988，中位数 0.9270", "就是太贵了被判成正面"],
     "transition": "所以模型的话不能全信"},
    {"id": "s17-question2", "title": "问题页", "section": "第4讲", "minutes": 0.5,
     "purpose": "收束到判断力", "talk": ["先摸清它在哪儿错，再决定信几分"],
     "transition": "最后到知识图谱"},
    {"id": "s18-link", "title": "丁香园链路", "section": "第6讲", "minutes": 2,
     "purpose": "讲清图谱在业务里的位置", "talk": ["数据到实体到检索到场景", "我的三条意见"],
     "transition": "工具这边画了三张图"},
    {"id": "s19-tools", "title": "三种画法", "section": "第6讲", "minutes": 2,
     "purpose": "展示一张图的三种实现", "talk": ["白板先想清关系", "代码配 Cypher 可复现", "平台检索用 DBpedia，大词林 502"],
     "transition": "最后把没做完的说清楚"},
    {"id": "s20-missing", "title": "没做完的", "section": "收尾", "minutes": 1,
     "purpose": "不遮掩", "talk": ["代码截图没截", "微词云要扫码换了工具", "Gephi 没跑出结构改脚本"],
     "transition": "一句话收尾"},
    {"id": "s21-end", "title": "收尾", "section": "收尾", "minutes": 0.5,
     "purpose": "留一句总结", "talk": ["分词是分母", "工具要去试它错在哪"]},
]


EXTRA_ALL = {
 "s01-cover": "时间大概 15 分钟，中间可以打断我",
 "s02-overview": "五讲顺序就是课程顺序",
 "s03-act1": "这一讲最基础，也最容易被跳过",
 "s03-act1-2": "分词有错，后面所有数字都要打折",
 "s04-thulac": "在线工具能直观看到切词结果",
 "s05-hello": "脚本和说明都放在仓库里，能复现",
 "s06-pipeline": "四份代码是递进关系，不是并列",
 "s07-question1": "这个问题第 6 讲才真正回答",
 "s07-question1-2": "词频只能当关注度的代理",
 "s09-quote-denominator": "这句话后来变成了我的检查习惯",
 "s09-quote-denominator-2": "所以图再好看也要先验分母",
 "s11-clouds": "三张图用的是同一份文本",
 "s12-quote-qr": "换成免登录工具后，切词过程反而能查",
 "s13-act3": "这一讲开始做可视化",
 "s13-act3-2": "图的价值在于把结构露出来",
 "s14-echarts": "四张图都在一个离线 HTML 里",
 "s16-sentiment": "这几条极低分是真实的差评",
 "s17-question2": "下一讲用图谱把关系补上",
 "s17-question2-2": "模型能做草稿，不能当结论",
 "s18-link": "案例来源是 2025 年的公开文章",
 "s21-end": "就到这儿，谢谢",
}
for n in notes:
    if len(n.get("talk", [])) < 3:
        for k in (n["id"], n["id"] + "-2"):
            if k in EXTRA_ALL:
                n["talk"].append(EXTRA_ALL[k])

# 把总时长压到 15 分钟左右
total = sum(n.get("minutes", 0) for n in notes)
scale = 15.0 / total
for n in notes:
    if n.get("minutes"):
        n["minutes"] = max(0.5, round(n["minutes"] * scale * 2) / 2)
notes[-1]["transition"] = "结束，进入提问"

notes_js = "const SPEAKER_NOTES = " + __import__("json").dumps(notes, ensure_ascii=False, indent=2) + ";"

notes_js = "const SPEAKER_NOTES = " + __import__("json").dumps(notes, ensure_ascii=False, indent=2) + ";"
html = re.sub(r"const SPEAKER_NOTES = \[.*?\n\];", notes_js, html, flags=re.S)

(OUT / "index.html").write_text(html, encoding="utf-8")
print("生成", OUT / "index.html", len(html), "字节，", len(S), "页")
