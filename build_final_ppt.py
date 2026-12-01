# -*- coding: utf-8 -*-
"""
build_final_ppt.py —— 个人结课作业 PPT（五讲汇总）
输出：结课作业/202521054070董安泽.pptx
"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "结课作业"
OUT.mkdir(exist_ok=True)

NAVY = RGBColor(0x1B, 0x2A, 0x41)
GRAY = RGBColor(0x5A, 0x66, 0x78)
LIGHT = RGBColor(0xEE, 0xF3, 0xFA)
BLUE = RGBColor(0x2F, 0x6B, 0xD9)
ORANGE = RGBColor(0xE8, 0x8B, 0x2E)
GREEN = RGBColor(0x2E, 0xA6, 0x7A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Microsoft YaHei"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def txbox(slide, x, y, w, h, lines, size=18, color=NAVY, bold=False,
          align=PP_ALIGN.LEFT, spacing=1.35):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = FONT
    return box


def rect(slide, x, y, w, h, color, line=None):
    sh = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
    return sh


def page(text, kicker=None):
    s = prs.slides.add_slide(BLANK)
    rect(s, 0, 0, 13.333, 0.16, BLUE)
    if kicker:
        txbox(s, 0.7, 0.38, 9, 0.34, [kicker], size=12.5, color=ORANGE, bold=True)
        y = 0.72
    else:
        y = 0.55
    txbox(s, 0.7, y, 11.9, 0.8, [text], size=27, bold=True)
    return s


def card(s, x, y, w, h, head, body, accent=BLUE, size=11.5):
    rect(s, x, y, 0.085, h, accent)
    rect(s, x + 0.085, y, w - 0.085, h, RGBColor(0xF8, 0xFA, 0xFD), RGBColor(0xE3, 0xE9, 0xF2))
    txbox(s, x + 0.3, y + 0.16, w - 0.5, 0.38, [head], size=14.5, bold=True)
    txbox(s, x + 0.3, y + 0.62, w - 0.5, h - 0.72, body, size=size, color=GRAY, spacing=1.4)


def pic(s, path, x, y, w=None, h=None):
    kw = {}
    if w:
        kw["width"] = Inches(w)
    if h:
        kw["height"] = Inches(h)
    s.shapes.add_picture(str(ROOT / path), Inches(x), Inches(y), **kw)


# ================= 1 封面 =================
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, RGBColor(0x0F, 0x1A, 0x2B))
rect(s, 0.85, 1.85, 0.1, 2.5, ORANGE)
txbox(s, 1.15, 1.8, 11, 0.4, ["文本数据采集与知识图谱 · 结课作业"], size=15, color=ORANGE, bold=True)
txbox(s, 1.15, 2.2, 11.4, 0.95, ["这学期做的五份作业，从分词做到知识图谱"], size=34, bold=True, color=WHITE)
txbox(s, 1.15, 3.15, 11, 0.55,
      ["分词 · 词频 · 词云与可视化 · 情感分析 · 知识图谱"], size=17, color=RGBColor(0xB9, 0xC6, 0xD8))
txbox(s, 1.15, 5.05, 8, 0.4, ["董安泽 ｜ 202521054070 ｜ 信管 2503"], size=15, color=RGBColor(0x9A, 0xA8, 0xBE))
txbox(s, 1.15, 5.5, 8, 0.4, ["任课教师：吴志祥"], size=12, color=RGBColor(0x6E, 0x7D, 0x94))

# ================= 2 总览 =================
s = page("一共十三个作业点，做完了十个", "总览")
rows = [
    ("第1讲", "001–004 分词、NER、大模型抽实体", "四份 notebook", "✔"),
    ("第1讲", "论文阅读：研究方法实体自动识别", "2 页 PPT", "✔"),
    ("第2讲", "全文词频 / 指定词频（黄旭华、三国）", "四份 notebook + 图", "✔"),
    ("第2讲", "CNKI 主题趋势（情报学报 1177 篇）", "代码 + 四张图", "✔"),
    ("第2讲", "论文阅读：Long live the scientists", "2 页 PPT", "✔"),
    ("第3讲", "科学家文本词云（越清晰越好）", "两张高清 PNG", "✔"),
    ("第3讲", "ECharts 三图以上（含关系图）", "离线 HTML + 截图", "✔"),
    ("第3讲", "Gephi / VOSviewer 图谱", "共现网络 .net/.gml", "△"),
    ("第3讲", "在线词云工具 + 一段解释", "—", "△"),
    ("第4讲", "HanLP 截图 + 四份情感分析代码", "截图 + 四份 notebook", "✔"),
    ("第6讲", "产业案例分析（丁香园）", "3 页正文", "✔"),
    ("第6讲", "白板建模 + ECharts + Neo4j", "图 + Cypher 脚本", "✔"),
    ("第6讲", "知识图谱平台检索截图", "—", "△"),
]
y = 1.55
txbox(s, 0.75, y, 1.1, 0.3, ["讲次"], size=11, bold=True, color=BLUE)
txbox(s, 1.85, y, 6.2, 0.3, ["作业点"], size=11, bold=True, color=BLUE)
txbox(s, 8.1, y, 3.4, 0.3, ["交的东西"], size=11, bold=True, color=BLUE)
txbox(s, 11.7, y, 1.0, 0.3, ["状态"], size=11, bold=True, color=BLUE)
y += 0.12
rect(s, 0.72, y + 0.22, 12.0, 0.012, RGBColor(0xD7, 0xDF, 0xEB))
y += 0.3
for i, (lec, item, out, st) in enumerate(rows):
    if i % 2 == 0:
        rect(s, 0.72, y - 0.03, 12.0, 0.365, RGBColor(0xF6, 0xF9, 0xFD))
    txbox(s, 0.8, y, 1.0, 0.3, [lec], size=10.5, color=GRAY)
    txbox(s, 1.85, y, 6.2, 0.3, [item], size=10.5, color=NAVY)
    txbox(s, 8.1, y, 3.6, 0.3, [out], size=10.5, color=GRAY)
    txbox(s, 11.75, y, 0.8, 0.3, [st], size=13, bold=True,
          color=(GREEN if st == "✔" else ORANGE))
    y += 0.365
txbox(s, 0.75, y + 0.1, 12.0, 0.55,
      ["打勾的都在仓库里。三个三角是必须开网页或者开软件点几下才能出来的东西，材料我都备好了，就差那几下点击：",
       "第 3 讲要登在线词云、要在 Gephi 里点导图；第 6 讲那个古籍图谱网站要微信扫码。缺就写缺，不硬凑。"],
      size=10.5, color=GRAY)

# ================= 3 第1讲 分词 =================
s = page("分词和抽实体：先把词切对，别的才谈得上", "第 1 讲")
card(s, 0.7, 1.6, 3.85, 2.6, "001 三种切法都跑了一遍",
     ["默认切分、加词典、去停用词，", "各跑一次。加了 17 条词典，",
      "“长短期记忆网络”才没被切两半；", "停用词一去，虚词就不占排名。"], BLUE, size=11)
card(s, 4.75, 1.6, 3.85, 2.6, "003 数企业年报的时候发现",
     ["数“数字化、智能化、安全”", "三个词，数是数出来了，",
      "但数完发现词频只说明", "大家都在说，说明不了关系。"], ORANGE, size=11)
card(s, 8.8, 1.6, 3.85, 2.6, "004 让大模型抽实体",
     ["提示词定死三件事：关系只从", "几类里挑、每条带原文、输出 JSON。",
      "scRNA-seq 这种词通用 NER 抽不出，", "大模型能，但它会编。"], GREEN, size=11)
rect(s, 0.7, 4.45, 11.95, 1.15, LIGHT)
txbox(s, 0.95, 4.62, 11.5, 0.9,
      ["分词切错，后面统计再漂亮也没用。第 2 讲就撞上这个：黄旭华实际出现 59 次，分词只数到 53 次。",
       "差的 6 次全在切错上，不是文本里没有。"], size=13, color=NAVY)

# ================= 4 第1讲 论文 =================
s = page("论文①：方法名出现了，不等于作者真用了", "第 1 讲 · 论文阅读（章成志、张颖怡，情报学报 2020）")
card(s, 0.7, 1.6, 5.9, 2.35, "这篇想解决的问题",
     ["把论文里的“方法”拆成两种：", "作者自己用了的，和被引文献提到、",
      "只是拿来比的。标了 198 篇《情报学报》，", "3382 句、4991 个实体，再比 8 种模型。"], BLUE)
card(s, 6.75, 1.6, 5.9, 2.35, "结果",
     ["使用方法识别 F1 65.42（原来 57.78），", "引用方法 57.72（原来 40.00）。",
      "提升主要在召回，精确率还降了点，", "补的是漏掉的，不是认错的。"], ORANGE)
card(s, 0.7, 4.15, 5.9, 1.6, "我能拿去用的两条",
     ["先想清楚标签怎么分，再挑模型；", "词向量要用本领域的：通用词向量召回 28.9，", "领域 word2vec 是 53.5。"], GREEN)
card(s, 6.75, 4.15, 5.9, 1.6, "我的看法",
     ["65% 的 F1 只能做粗一点的统计。", "换我处理自己的文本，第一步该定", "“什么算被提到过”，而不是先试模型。"], NAVY)

# ================= 5 第2讲 词频 =================
s = page("词频：谁被反复提到，一眼就看出来", "第 2 讲")
pic(s, "第2讲-词频统计与分析/fig1_top_keywords.png", 0.65, 1.55, w=4.35)
txbox(s, 0.65, 4.6, 4.4, 0.3, ["图：情报学报 1177 篇的关键词 Top15"], size=10, color=GRAY)
card(s, 5.35, 1.55, 7.3, 1.75, "黄旭华传记：黄旭华 53、核潜艇 32、采集 29",
     ["三个词基本把一个人的一辈子说完了。",
      "不过“黄旭华”实际是 59 次，分词只数到 53 次。"], BLUE)
card(s, 5.35, 3.45, 7.3, 1.75, "三国前十回：董卓 97、吕布 60、曹操 59",
     ["和“董卓进京、吕布反目、曹操起兵”这条线完全对得上。",
      "所以词频看叙事重心是靠谱的。"], ORANGE)
card(s, 5.35, 5.35, 7.3, 1.25, "顺手踩的一个坑",
     ["课件里 font.family = 'Heiti TC' 是 Mac 的字体，Windows 上中文全变成方框。",
      "改成雅黑、黑体、宋体的回退列表就好了。"], GREEN)

# ================= 6 第2讲 CNKI =================
s = page("十年里，热词换了三次主角", "第 2 讲 · 作业①（情报学报 2017–2026，1177 篇）")
pic(s, "第2讲-词频统计与分析/fig3_topic_trend.png", 0.65, 1.45, w=5.75)
pic(s, "第2讲-词频统计与分析/fig4_new_words.png", 0.65, 4.5, w=5.75)
card(s, 7.0, 1.5, 5.65, 1.75, "大数据、深度学习、大语言模型，接力上",
     ["深度学习 2020 年 16 次到顶，之后一路往下；",
      "大语言模型 2024 年才 1 次，2026 年到 10 次，已经是当年第一。"], BLUE)
card(s, 7.0, 3.4, 5.65, 1.6, "这本刊比技术事件慢一两年",
     ["ChatGPT 2022 年底发布，这里 2023 年 0 次、2024 年 1 次，",
      "2025 年才跳到 9 次。做实验、写、审稿、见刊，一层层加上去。"], ORANGE)
card(s, 7.0, 5.15, 5.65, 1.6, "新词一直没见少",
     ["每年新出现的词 254–402 个，十年没降。",
      "要是领域在形成共识，大家该越用越重复才对。"], GREEN)

# ================= 7 第2讲 论文 =================
s = page("论文②：换把尺子量“出名”", "第 2 讲 · 论文阅读（Wang et al., JOI 2018）")
card(s, 0.7, 1.6, 5.9, 2.3, "为什么换尺子",
     ["引用数只管三五年、只覆盖学术圈，奖项又太主观。",
      "作者改数“名字在电子书里被提到多少次”，把“影响”和“声望”分开。"], BLUE)
card(s, 6.75, 1.6, 5.9, 2.3, "数出来是这样",
     ["2000–2015 年，书里提到爱因斯坦 149169 册、牛顿 125593 册；",
      "学术语料里牛顿到 1948 年才被反超；只看英式英语，牛顿一百年都压着爱因斯坦。"], ORANGE)
card(s, 0.7, 4.1, 11.95, 1.7, "它和第 2 讲是一回事",
     ["我前面数“黄旭华”出现几次，这篇数“牛顿”在几百万本书里出现几次，方法一样，尺子长得多。",
      "它的毛病（同名、太出名时人名被省略、英文语料占九成五）也正好提醒我：前面那些结论都得带上说法。"], GREEN)

# ================= 8 第3讲 词云 =================
s = page("词云：先让字看得清，再谈好不好看", "第 3 讲")
pic(s, "第3讲-词云与可视化/黄旭华词云_高清矩形版.png", 0.65, 1.45, w=5.0)
pic(s, "第3讲-词云与可视化/黄旭华词云_头像剪影版.png", 7.0, 1.55, h=4.5)
card(s, 0.65, 4.95, 5.6, 1.75, "改了四件事",
     ["画布 400×200 放大到 1600×1000；全部横排；",
      "词数 200 降到 160，最小字号 4 提到 10；存 PNG。"], BLUE)
txbox(s, 7.0, 6.2, 5.6, 0.8, ["头像那张：先转灰度、卡阈值、高斯模糊，再卡一次，", "四周补 46 像素白边，边上的词才不会被裁掉。"],
      size=10.5, color=GRAY)

# ================= 9 第3讲 ECharts =================
s = page("ECharts 四张图，头一张是关系图", "第 3 讲 · 作业②（《三国演义》全本 120 回）")
pic(s, "第3讲-词云与可视化/echarts_四图总览.png", 0.6, 1.5, h=5.5)
txbox(s, 4.6, 1.6, 8.2, 0.4, ["数据就是人物、出场回数、阵营、两两同回的次数"], size=13, bold=True, color=BLUE)
txbox(s, 4.6, 2.1, 8.2, 3.6,
      ["关系图：节点是人，大小看出场回数，颜色分阵营；",
       "两个人同一回出现就连一条线，同回不到 3 次不画。",
       "", "另外三张：主要人物逐回出场曲线、",
       "各阵营的人数与台词量、人物的活跃区间。",
       "", "四张图共用一个 echarts_data.json，双击 HTML 就能看。"],
      size=12, color=GRAY, spacing=1.5)
rect(s, 4.6, 5.9, 8.0, 1.0, LIGHT)
txbox(s, 4.8, 6.02, 7.6, 0.8,
      ["“同回出现”这条边是我自己定的。它比数台词直观，",
       "能直接回答“谁跟谁老在一块儿”。"], size=11, color=NAVY)

# ================= 10 第3讲 图谱 =================
s = page("Gephi 那两张图，我没截出来", "第 3 讲 · 作业③")
card(s, 0.7, 1.6, 5.9, 2.2, "做了的部分",
     ["算了人物共现，导出 13 个点、71 条边，给了两种格式：",
      "· .net（Pajek），VOSviewer 和 Gephi 都能开",
      "· .gml，Gephi 和 CiteSpace 都能开"], BLUE)
card(s, 6.75, 1.6, 5.9, 2.2, "为什么没图",
     ["这两个软件都要图形界面，还得装 Java，命令行出不来图。",
      "与其贴一张别人的模板，不如把数据做成一打开就能出图。"], ORANGE)
card(s, 0.7, 4.0, 11.95, 1.3, "补图就三步",
     ["Gephi 打开 .gml → 布局选 ForceAtlas2 → 节点大小按度数 → 筛掉 3 次以下的边 → 导出 PNG。",
      "布局至少跑 5000 次迭代再动颜色，不然结构是散的。"], GREEN)
txbox(s, 0.7, 5.55, 12, 0.4, ["缺了就是缺了，先写清楚。"], size=15, bold=True, color=NAVY)

# ================= 11 第4讲 情感 =================
s = page("情感分析：先摸清它在哪儿会错", "第 4 讲")
pic(s, "第4讲-情感分析/第4讲-HanLP情感分析截图.png", 0.65, 1.55, w=4.5)
txbox(s, 0.65, 4.55, 4.5, 0.3, ["图：HanLP 在线平台给一段客观文本打 +0.36"], size=10, color=GRAY)
card(s, 5.5, 1.55, 7.15, 1.6, "四份代码跑了什么",
     ["① SnowNLP 单句和批量打分　② 27 条餐厅评论画时间线",
      "③ 大模型抽 {部位, 症状, 情感}　④《背影》58 句情感轨迹"], BLUE)
card(s, 5.5, 3.3, 7.15, 1.75, "印象最深的一个误判",
     ["“东西是好东西，就是太贵了”，SnowNLP 给 0.9482，判成正面。",
      "它是按词加权，“就是”这种转折看不见，否定词在短句里也没起作用。"], ORANGE)
card(s, 5.5, 5.2, 7.15, 1.55, "程序 3 里有点意外",
     ["大模型老老实实吐了 8 条 JSON，格式没跑偏，",
      "但 8 条里有 6 条“情感”填的是“无具体描述”——实际上只做了症状抽取。"], GREEN)

# ================= 12 第4讲 结论 =================
s = page("均值会骗人", "第 4 讲 · 结果")
pic(s, "第4讲-情感分析/timeline_ggplot.png", 0.65, 1.5, w=5.3)
txbox(s, 0.65, 4.75, 6.0, 0.3, ["图：27 条餐厅评论的情感折线（用 plotnine 重画的）"], size=10, color=GRAY)
card(s, 0.65, 5.15, 6.0, 1.65, "均分 0.6988，中位数 0.9270",
     ["多数评论分很高，几条极低分把均值拽了下来。",
      "这正是“拿情感分析找异常点”的典型样子。"], BLUE)
card(s, 7.35, 1.55, 5.3, 2.4, "记住三条",
     ["看分布，别只看均值；", "转折句、否定句是系统性漏洞，不能当偶然；",
      "大模型抽实体算稳，但任务得先说清楚。"], ORANGE)
card(s, 7.35, 4.15, 5.3, 2.55, "跟后面几讲是接得上的",
     ["第 2 讲数词，第 4 讲判态度，第 6 讲连关系。",
      "同一批文本三种切法，到我自己的小组案例上正好凑成一套。"], GREEN)

# ================= 13 第6讲 案例 =================
s = page("丁香园：把知识图谱接进 AI 助手", "第 6 讲 · 产业案例")
card(s, 0.7, 1.6, 3.8, 2.1, "出错代价太大",
     ["医疗上说错一句就是事故。", "大模型那种快节奏，和临床要的稳，天然别扭。"], ORANGE)
card(s, 4.75, 1.6, 3.8, 2.1, "东西太多看不完",
     ["指南、期刊、药监公告天天更新，医生没时间逐篇看。",
      "开药前最想知道的是“最新证据在哪”。"], BLUE)
card(s, 8.8, 1.6, 3.8, 2.1, "数据各放各的",
     ["药品数据、指南全文、诊疗方案分三个地方存，", "检索出来都是碎片。"], GREEN)
card(s, 0.7, 3.95, 11.95, 1.55, "它把这几件事串成一条线",
     ["垂类数据 → 抽实体和关系 → 和药品、指南、文献对上 → 检索 → 落到具体场景。",
      "医生端出“临床影响警示”，大众端搜出来的是一段段实体不是网页，问诊端只整理病历、不下诊断。"], NAVY)
txbox(s, 0.7, 5.75, 12, 0.9,
      ["我的意见三条：只讲提效不讲指标；图谱大不是门槛，更新和溯源才是；出了事谁负责，得写在流程里。"],
      size=13, color=GRAY)

# ================= 14 第6讲 工具 =================
s = page("同一张图，画了三种", "第 6 讲 · 知识图谱工具")
pic(s, "第6讲-知识图谱/01_白板建模_人物关系.png", 0.55, 1.5, h=2.9)
pic(s, "第6讲-知识图谱/04_neo4j_编程绘制图谱.png", 4.85, 1.5, h=2.9)
pic(s, "第6讲-知识图谱/02_echarts截图.png", 9.1, 1.5, w=3.85)
txbox(s, 0.55, 4.5, 3.9, 0.3, ["① 白板建模"], size=12, bold=True)
txbox(s, 4.85, 4.5, 3.9, 0.3, ["② networkx 画的"], size=12, bold=True)
txbox(s, 9.1, 4.5, 3.9, 0.3, ["③ ECharts 交互版"], size=12, bold=True)
txbox(s, 0.55, 4.85, 3.9, 1.2, ["13 个实体、16 条关系，分人物、组织、地点三类。", "先想清楚关系叫什么，再谈工具。"], size=10, color=GRAY)
txbox(s, 4.85, 4.85, 3.9, 1.2, ["配一份 03_neo4j.cypher，", "粘进 Neo4j Browser 就能复现同一张图。"], size=10, color=GRAY)
txbox(s, 9.1, 4.85, 3.9, 1.2, ["四张图离线能开（本地 echarts.min.js）。", "关系图加台词量、星级、情感构成。"], size=10, color=GRAY)
rect(s, 0.55, 6.15, 12.3, 0.85, LIGHT)
txbox(s, 0.75, 6.25, 11.9, 0.7,
      ["顺手做了网络科学：BA 模型 100 个点验证幂律；PageRank 和入度一比有点反直觉——",
       "入度最高的 8 号只排第三，第一名是入度只有 5 的 2 号。"], size=10.5, color=NAVY)

# ================= 15 结语 =================
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, RGBColor(0x0F, 0x1A, 0x2B))
txbox(s, 0.9, 1.1, 11.6, 0.45, ["结语"], size=15, color=ORANGE, bold=True)
txbox(s, 0.9, 1.6, 11.6, 0.9, ["做完之后，真正记住的是这几件事"], size=30, bold=True, color=WHITE)
items = [
    ("黄旭华 59 次，分词只数到 53 次", "分母错了，后面怎么算都不准"),
    ("“就是太贵了”被判成正面", "工具会在哪儿出错，得自己先试一遍"),
    ("Gephi、在线词云、扫码平台没截图", "缺就写缺，别装做过"),
    ("13 个点 71 条边，结构一眼能看出来", "图好不好不在点多，在关系定得准"),
]
y = 2.75
for a, b in items:
    rect(s, 0.9, y + 0.05, 0.07, 0.5, ORANGE)
    txbox(s, 1.15, y, 11.2, 0.4, [a], size=15, color=WHITE, bold=True)
    txbox(s, 1.15, y + 0.38, 11.2, 0.35, [b], size=12, color=RGBColor(0x9F, 0xAE, 0xC4))
    y += 1.0
txbox(s, 0.9, 6.55, 11.5, 0.4, ["谢谢。"], size=13, color=RGBColor(0x7C, 0x8B, 0xA3))

prs.save(OUT / "202521054070董安泽.pptx")
print("已生成", OUT / "202521054070董安泽.pptx", "共", len(prs.slides), "页")
