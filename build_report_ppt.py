# -*- coding: utf-8 -*-
"""
build_report_ppt.py —— 结课汇报 PPT（22 页，口语版）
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


def page(title, kicker=None):
    s = prs.slides.add_slide(BLANK)
    rect(s, 0, 0, 13.333, 0.16, BLUE)
    if kicker:
        txbox(s, 0.7, 0.36, 9, 0.32, [kicker], size=12, color=ORANGE, bold=True)
        y = 0.7
    else:
        y = 0.55
    txbox(s, 0.7, y, 11.9, 0.75, [title], size=26, bold=True)
    return s


def bullets(x, y, items, size=17, color=NAVY, gap=0.62, mark="·", mark_color=BLUE):
    for i, t in enumerate(items):
        txbox(s := prs.slides[-1], x, y + i * gap, 0.3, 0.4, [mark], size=size, color=mark_color, bold=True)
        txbox(s, x + 0.34, y + i * gap, 5.5, 0.45, [t], size=size, color=color)


def pic(s, path, x, y, w=None, h=None):
    kw = {}
    if w:
        kw["width"] = Inches(w)
    if h:
        kw["height"] = Inches(h)
    s.shapes.add_picture(str(ROOT / path), Inches(x), Inches(y), **kw)


P1 = "第1讲-课程导言与分词/作业截图/"
P2 = "第2讲-词频统计与分析/"
P3 = "第3讲-词云与可视化/"
P4 = "第4讲-情感分析/"
P6 = "第6讲-知识图谱/"

# ---------------- 1 封面 ----------------
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, RGBColor(0x0F, 0x1A, 0x2B))
rect(s, 0.85, 1.9, 0.1, 2.4, ORANGE)
txbox(s, 1.15, 1.75, 11, 0.4, ["文本数据采集与知识图谱 · 结课汇报"], size=14, color=ORANGE, bold=True)
txbox(s, 1.15, 2.15, 11.4, 0.9, ["从分词做到知识图谱"], size=40, bold=True, color=WHITE)
txbox(s, 1.15, 3.05, 11, 0.5, ["这学期做的五份作业，和踩过的那些坑"], size=17, color=RGBColor(0xB9, 0xC6, 0xD8))
txbox(s, 1.15, 5.1, 8, 0.4, ["董安泽 ｜ 202521054070 ｜ 信管 2503"], size=15, color=RGBColor(0x9A, 0xA8, 0xBE))
txbox(s, 1.15, 5.55, 8, 0.4, ["任课教师：吴志祥"], size=12, color=RGBColor(0x6E, 0x7D, 0x94))

# ---------------- 2 一页看懂 ----------------
s = page("一学期下来，19 个作业点做完 18 个", "先给个总览")
rows = [
    ("第1讲", "分词、实体抽取、论文阅读", "✔"),
    ("第1讲", "在线分词截图、Hello World", "✔"),
    ("第2讲", "词频统计、CNKI 趋势、论文阅读", "✔"),
    ("第3讲", "词云、ECharts、共现网络图谱", "✔"),
    ("第4讲", "平台截图、四份代码", "✔"),
    ("第6讲", "丁香园案例、知识图谱工具", "✔"),
    ("全课", "代码运行截图（第4讲）", "△"),
]
y = 1.6
for i, (a, b, c) in enumerate(rows):
    if i % 2 == 0:
        rect(s, 0.7, y - 0.04, 11.9, 0.52, RGBColor(0xF6, 0xF9, 0xFD))
    txbox(s, 0.85, y, 1.1, 0.4, [a], size=13, color=GRAY)
    txbox(s, 2.0, y, 8.0, 0.4, [b], size=13, color=NAVY)
    txbox(s, 10.6, y, 1.6, 0.4, [c], size=15, bold=True, color=(GREEN if c == "✔" else ORANGE))
    y += 0.52
txbox(s, 0.8, y + 0.35, 11.6, 1.2,
      ["一个三角没补：第 4 讲的代码运行截图我没截，notebook 里有输出但没单独截图。",
       "其余缺过的几项都在过程中补上了，最后一页会说清楚哪几项、怎么处理的。"], size=13, color=GRAY)

# ---------------- 3 在线分词 ----------------
s = page("先借在线工具看一眼分词长什么样", "第 1 讲 · 分词")
pic(s, P1 + "01b_THULAC分词结果_局部.png", 0.7, 1.55, w=7.2)
txbox(s, 8.2, 1.65, 4.4, 4.0,
      ["用的是清华 THULAC 演示页。", "微词云要扫码，NLPIR 官网打不开。", "",
       "输入一句讲知识图谱的话，", "输出带词性：“人工智能_n 技术_n …”", "",
       "看到这一步才明白：分词不是把字切开，", "是给每个词贴一个身份。"],
      size=13, color=GRAY, spacing=1.5)
txbox(s, 0.7, 6.6, 11.9, 0.4, ["截图存在 第1讲/作业截图/，说明里写了为什么选它"], size=10.5, color=GRAY)

# ---------------- 4 Hello World ----------------
s = page("环境装好，第一行代码能跑", "第 1 讲 · Anaconda")
pic(s, P1 + "02_Anaconda_HelloWorld.png", 0.7, 1.55, w=7.6)
txbox(s, 8.6, 1.7, 4.1, 4.2,
      ["(base) 说明进的是 Anaconda 环境。", "",
       "代码就一行：", "print(\"Hello World. Hello '董安泽'\")", "",
       "中文能正常输出，", "靠的是先 chcp 65001 切编码。", "",
       "这一步花了十几分钟，", "值得记一笔。"], size=12.5, color=GRAY, spacing=1.45)
txbox(s, 0.7, 6.6, 11.9, 0.4, ["脚本 hello.py 和 run_hello.bat 都在仓库里，换台机器能复现"], size=10.5, color=GRAY)

# ---------------- 5 三种切法 + 年报 ----------------
s = page("三种切法，和一次数不出关系的统计", "第 1 讲 · 分词与词频")
txbox(s, 0.75, 1.55, 5.8, 0.4, ["001 · 三版切法对比"], size=15, bold=True, color=BLUE)
bullets(0.75, 2.05, ["默认切分、加词典、去停用词", "加 17 条词典，长词才不被切碎",
                     "停用词一去，虚词不占排名"], size=15, gap=0.55)
txbox(s, 0.75, 4.1, 5.8, 0.4, ["003 · 数企业年报"], size=15, bold=True, color=ORANGE)
bullets(0.75, 4.6, ["数字化、智能化、安全各数一遍", "数得出来，但说不清谁影响谁",
                    "词频只说“提得多”，不说“什么关系”"], size=15, gap=0.55, mark_color=ORANGE)
rect(s, 6.9, 1.6, 5.7, 3.0, LIGHT)
txbox(s, 7.15, 1.8, 5.2, 2.7,
      ["当时觉得词频挺厉害，", "几个数字就把文本讲完了。", "",
       "后来发现它能告诉你的只有一件事：", "大家反复提的是哪几个词。", "",
       "至于这几个词之间是促进还是风险，", "它一个字都答不了。"], size=13, color=NAVY, spacing=1.5)
txbox(s, 6.9, 5.0, 5.7, 1.4, ["这也是后面要学图谱的原因：", "词频给的是点，图谱给的是线。"], size=14, bold=True, color=BLUE)

# ---------------- 6 大模型抽实体 ----------------
s = page("让大模型抽实体，它会编", "第 1 讲 · 004")
bullets(0.75, 1.7, ["提示词定死三件事", "关系只从固定几类里挑", "每条必须给原文句子", "输出必须是 JSON"], size=16, gap=0.6)
txbox(s, 7.0, 1.7, 5.6, 0.4, ["真实感受"], size=15, bold=True, color=ORANGE)
txbox(s, 7.0, 2.2, 5.6, 4.2,
      ["· scRNA-seq 这种术语，通用 NER 抽不出来，它行", "",
       "· 但同一条摘要跑两次，实体不一样", "",
       "· 它会补上原文没有的关系，看着很合理", "",
       "结论：能当草稿，不能当数据"], size=13, color=GRAY, spacing=1.5)

# ---------------- 7 论文① ----------------
s = page("论文①：方法名出现，不代表作者用了", "第 1 讲 · 论文阅读")
rect(s, 0.75, 1.6, 5.9, 4.6, RGBColor(0xF8, 0xFA, 0xFD), RGBColor(0xE3, 0xE9, 0xF2))
txbox(s, 1.0, 1.8, 5.4, 4.2,
      ["章成志、张颖怡，情报学报 2020", "",
       "把“方法”拆成两种：", "作者自己用的 / 引文献里提到的", "",
       "标了 198 篇论文", "3382 句、4991 个实体", "再比 8 种网络模型"], size=13, color=GRAY, spacing=1.45)
rect(s, 7.0, 1.6, 5.6, 2.1, LIGHT)
txbox(s, 7.25, 1.8, 5.2, 1.8,
      ["使用方法 F1 65.42（原 57.78）", "引用方法 F1 57.72（原 40.00）"],
      size=14, color=NAVY, spacing=1.6)
txbox(s, 7.0, 4.0, 5.6, 2.2,
      ["提升全在召回，精确率还降了。", "",
       "意思是：它补的是“漏掉的”，", "不是“认错的”。", "",
       "65% 的 F1，只够做粗统计。"], size=13, color=GRAY, spacing=1.5)

# ---------------- 8 词频 ----------------
s = page("词频：三个词讲完一个人一辈子", "第 2 讲")
pic(s, P2 + "fig1_top_keywords.png", 0.7, 1.55, w=5.6)
txbox(s, 6.7, 1.65, 6.0, 4.5,
      ["黄旭华传记序言：", "黄旭华 53、核潜艇 32、采集 29", "",
       "三国前十回：", "董卓 97、吕布 60、曹操 59", "",
       "前者是“人物 + 事业 + 工程”，", "后者正好对上“董卓进京”那条线。", "",
       "词频看叙事重心，是靠谱的。"], size=14, color=GRAY, spacing=1.5)

# ---------------- 9 59 vs 53 ----------------
s = page("差的那 6 次，全是切错的", "第 2 讲 · 一个具体坑")
rect(s, 0.8, 1.7, 5.4, 3.4, RGBColor(0xF8, 0xFA, 0xFD), RGBColor(0xE3, 0xE9, 0xF2))
txbox(s, 1.1, 1.95, 4.9, 3.0,
      ["“黄旭华”实际出现 59 次", "", "分词统计只数到 53 次", "", "差的 6 次，文本里明明有"],
      size=15, color=NAVY, spacing=1.7)
txbox(s, 6.6, 1.9, 6.0, 3.0,
      ["原因：切成了“黄旭 / 华为”这类。", "",
       "我一开始以为是统计写错了，", "逐条对回去才发现是切词。", "",
       "分母错了，后面算什么都不对。"], size=14, color=GRAY, spacing=1.55)
txbox(s, 6.6, 5.2, 6.0, 0.8, ["所以后面每一张图，我都先看词表"], size=15, bold=True, color=BLUE)

# 59 vs 53 对比条
txbox(s, 0.8, 5.35, 11.8, 0.35, ["实际出现 59 次"], size=11, color=GRAY)
rect(s, 0.8, 5.72, 9.4, 0.34, RGBColor(0xBF, 0xD4, 0xFF))
txbox(s, 0.85, 5.76, 1.2, 0.3, ["59"], size=12, bold=True, color=NAVY)
txbox(s, 0.8, 6.15, 11.8, 0.35, ["分词统计 53 次"], size=11, color=GRAY)
rect(s, 0.8, 6.52, 8.45, 0.34, RGBColor(0xE3, 0xE9, 0xF2))
txbox(s, 0.85, 6.56, 1.2, 0.3, ["53"], size=12, bold=True, color=NAVY)

# ---------------- 10 CNKI ----------------
s = page("CNKI：十年里热词换了三次主角", "第 2 讲 · 情报学报 1177 篇")
pic(s, P2 + "fig3_topic_trend.png", 0.65, 1.5, w=6.0)
pic(s, P2 + "fig4_new_words.png", 0.65, 4.0, w=6.0)
txbox(s, 7.0, 1.6, 5.7, 5.2,
      ["2017–2018：大数据", "2020：深度学习 16 次到顶", "2026：大语言模型 10 次，当年第一", "",
       "ChatGPT 2022 年底发布，", "这本刊 2023 年还是 0 次，", "2025 年才跳到 9 次。", "",
       "每年新词 254–402 个，十年没降。"], size=13, color=GRAY, spacing=1.45)

# ---------------- 11 论文② ----------------
s = page("论文②：换把尺子量“出名”", "第 2 讲 · 论文阅读")
rect(s, 0.75, 1.6, 5.9, 4.5, RGBColor(0xF8, 0xFA, 0xFD), RGBColor(0xE3, 0xE9, 0xF2))
txbox(s, 1.0, 1.8, 5.4, 4.1,
      ["Wang 等，JOI 2018", "",
       "引用数只管三五年、只覆盖学术圈", "奖项又太主观", "",
       "作者改数：名字在电子书里被提到几次", "把“影响”和“声望”拆开"], size=13, color=GRAY, spacing=1.5)
txbox(s, 7.0, 1.8, 5.6, 4.4,
      ["2000–2015 年，书里提到", "爱因斯坦 149,169 册", "牛顿 125,593 册", "",
       "学术语料里牛顿 1948 年才被反超", "只看英式英语，牛顿一直领先", "",
       "这就是词频的正式用法，", "尺子从一本刊拉到了三百年。"], size=13, color=GRAY, spacing=1.5)

# ---------------- 12 Python 词云 ----------------
s = page("先让字看得清，再谈好不好看", "第 3 讲 · 词云")
pic(s, P3 + "黄旭华词云_高清矩形版.png", 0.6, 1.5, w=6.3)
pic(s, P3 + "黄旭华词云_头像剪影版.png", 7.2, 1.5, h=4.6)
txbox(s, 0.6, 6.35, 6.3, 0.9, ["画布放大、全部横排、字号下限提到 10", "人像遮罩先模糊再卡阈值，边缘才不糊"],
      size=10.5, color=GRAY, spacing=1.35)

# ---------------- 13 在线词云 ----------------
s = page("在线工具：最后一步卡在扫码", "第 3 讲 · 作业①")
pic(s, P3 + "作业截图/作业①_在线工具词云.png", 0.7, 1.55, w=7.4)
txbox(s, 8.3, 1.7, 4.4, 4.6,
      ["微词云流程都走通了，", "最后“生成并使用”要微信扫码。", "",
       "换了 Word Cloud Generator，免登录。", "",
       "先在本地 jieba 切好再导入，", "切词结果留了 txt，能核对。"], size=12.5, color=GRAY, spacing=1.55)
txbox(s, 0.7, 6.55, 11.9, 0.4, ["在线工具省事，代价是看不见切词；所以我把词表也交了"], size=10.5, color=GRAY)

# ---------------- 14 ECharts ----------------
s = page("四张图，每张只回答一个问题", "第 3 讲 · ECharts")
pic(s, P3 + "echarts_四图总览.png", 0.6, 1.5, h=5.4)
txbox(s, 4.7, 1.65, 8.1, 0.4, ["数据：《三国演义》全本 120 回"], size=13, bold=True, color=BLUE)
txbox(s, 4.7, 2.15, 8.1, 4.6,
      ["· 关系图：同回出现就连线，", "　 同回少于 3 次不画", "",
       "· 折线：主要人物逐回出场", "",
       "· 柱状：各阵营人数与台词量", "",
       "· 区间条：人物活跃区间", "",
       "“同回出现”这条边是我定的，", "它比数台词更能看出人物结构。"],
      size=12.5, color=GRAY, spacing=1.5)

# ---------------- 15 共现网络 ----------------
s = page("共现网络：换布局，位置就变", "第 3 讲 · 作业③")
pic(s, P3 + "作业截图/作业③_共现网络_力导向.png", 0.55, 1.5, w=6.0)
pic(s, P3 + "作业截图/作业③_共现网络_FR.png", 6.9, 1.5, w=6.0)
txbox(s, 0.55, 5.95, 12.3, 1.3,
      ["13 个节点、71 条边。左：刘关张曹诸葛挤在中间；右：换 Fruchterman–Reingold，外圈人物被推得更远。",
       "同一份数据，位置是布局给的，不是数据自带的。Gephi 装了但没跑出结构，最后用脚本出图。"],
      size=10.5, color=GRAY, spacing=1.4)

# ---------------- 16 情感分析 ----------------
s = page("四份代码，先摸清它在哪儿会错", "第 4 讲")
pic(s, P4 + "第4讲-HanLP情感分析截图.png", 0.65, 1.55, w=4.4)
txbox(s, 5.3, 1.6, 7.4, 5.0,
      ["① SnowNLP 单句、批量打分", "② 27 条餐厅评论画时间线",
       "③ 大模型抽 部位 / 症状 / 情感", "④《背影》58 句情感轨迹", "",
       "平台那张是 HanLP，给一段客观文本打 +0.36。",
       "均值 0.6988，中位数 0.9270——", "多数评论很高分，几条极低把均值拽下来。"],
      size=13, color=GRAY, spacing=1.55)

# ---------------- 17 两个坑 ----------------
s = page("两个坑：转折句，和只抽了一半", "第 4 讲 · 结果")
pic(s, P4 + "timeline_ggplot.png", 0.65, 1.55, w=6.0)
txbox(s, 7.0, 1.6, 5.7, 5.2,
      ["“东西是好东西，就是太贵了”", "SnowNLP 给 0.9482，判正面。", "",
       "它是按词加权，“就是”看不见。", "",
       "程序 3 里大模型吐了 8 条 JSON，", "6 条“情感”写的是“无具体描述”。", "",
       "成了症状抽取，没做成情感抽取。"], size=13, color=GRAY, spacing=1.5)

# ---------------- 18 丁香园痛点 ----------------
s = page("为什么挑丁香园", "第 6 讲 · 产业案例")
cards = [
    ("出错代价太大", ["医疗上说错一句就是事故", "大模型的快和临床的稳，天生别扭"], ORANGE),
    ("东西太多看不完", ["指南、期刊、药监公告天天更新", "开药前最想知道最新证据在哪"], BLUE),
    ("数据各放各的", ["药品、指南、方案分三个地方存", "检索出来全是碎片"], GREEN),
]
for i, (head, body, color) in enumerate(cards):
    x = 0.75 + i * 4.05
    rect(s, x, 1.7, 0.08, 2.6, color)
    txbox(s, x + 0.25, 1.85, 3.5, 0.4, [head], size=16, bold=True)
    txbox(s, x + 0.25, 2.4, 3.5, 1.8, body, size=12, color=GRAY, spacing=1.5)
txbox(s, 0.75, 4.7, 11.8, 1.6,
      ["这三个痛点，说白了是同一件事：知识是散的，模型只能看到碎片，",
       "所以它答得很快，但不一定对。"], size=15, color=NAVY, spacing=1.6)

# ---------------- 19 丁香园做法与评价 ----------------
s = page("它怎么用图谱，我的意见是什么", "第 6 讲 · 案例")
txbox(s, 0.75, 1.55, 5.9, 0.4, ["链路"], size=15, bold=True, color=BLUE)
txbox(s, 0.75, 2.0, 5.9, 4.4,
      ["垂类数据 → 抽实体和关系", "→ 和药品、指南、文献对上", "→ 检索 → 落到场景", "",
       "医生端：临床影响警示", "大众端：搜出来是实体，不是网页",
       "问诊端：只整理病历，不下诊断"], size=13, color=GRAY, spacing=1.5)
txbox(s, 7.0, 1.55, 5.7, 0.4, ["我的三条意见"], size=15, bold=True, color=ORANGE)
txbox(s, 7.0, 2.0, 5.7, 4.4,
      ["1. 只讲提效，不给指标", "　 感染率、误诊率一个没有", "",
       "2. 图谱大不是门槛", "　 更新频率和溯源才是", "",
       "3. 出事谁负责，得写进流程"], size=13, color=GRAY, spacing=1.5)

# ---------------- 20 三种画法 + 平台 ----------------
s = page("同一张图，画了三种", "第 6 讲 · 工具")
pic(s, P6 + "01_白板建模_人物关系.png", 0.55, 1.45, h=2.7)
pic(s, P6 + "04_neo4j_编程绘制图谱.png", 4.75, 1.45, h=2.7)
pic(s, P6 + "作业截图/作业①_平台检索_DBpedia.png", 8.95, 1.45, w=4.0)
txbox(s, 0.55, 4.3, 3.9, 0.9, ["① 白板：13 实体 16 关系", "先想清关系叫什么"], size=10, color=GRAY)
txbox(s, 4.75, 4.3, 3.9, 0.9, ["② 编程：配 Cypher 可复现", "粘进 Neo4j 就能重建"], size=10, color=GRAY)
txbox(s, 8.95, 4.3, 4.0, 0.9, ["③ 平台检索：DBpedia", "大词林 502，CN-DBpedia 查不到"], size=10, color=GRAY)
txbox(s, 0.55, 5.5, 12.2, 1.6,
      ["选《边缘行者》是因为正好和小组成员项目同题：大卫—母子—葛洛丽亚、琦薇—出卖—曼恩、法拉第—服务—荒坂。",
       "白板画完才发现，第一季的关系是一根主干，第二季散成几条平行线。"], size=11, color=NAVY, spacing=1.45)

# ---------------- 21 没做完的 ----------------
s = page("没做完的部分", "最后说清楚")
rows = [
    ("第4讲 代码运行截图", "notebook 有输出，但没单独截", "缺"),
    ("第3讲 微词云", "最后一步要微信扫码", "换工具"),
    ("第3讲 Gephi", "装好、导入正常，布局跑不出结构", "改脚本"),
]
y = 1.75
for a, b, c in rows:
    rect(s, 0.75, y, 11.9, 0.95, RGBColor(0xF8, 0xFA, 0xFD), RGBColor(0xE3, 0xE9, 0xF2))
    txbox(s, 1.0, y + 0.12, 4.4, 0.4, [a], size=13, bold=True)
    txbox(s, 1.0, y + 0.5, 8.8, 0.4, [b], size=11, color=GRAY)
    txbox(s, 10.9, y + 0.22, 1.6, 0.4, [c], size=12, bold=True, color=ORANGE)
    y += 1.05
txbox(s, 0.75, y + 0.25, 11.9, 1.2,
      ["缺一项就是缺一项，硬凑一张图反而更难看。",
       "这几项在仓库的 README 里也如实写着。"], size=13, color=NAVY, spacing=1.5)

# ---------------- 22 收尾 ----------------
s = prs.slides.add_slide(BLANK)
rect(s, 0, 0, 13.333, 7.5, RGBColor(0x0F, 0x1A, 0x2B))
txbox(s, 0.9, 1.1, 11.6, 0.45, ["最后"], size=14, color=ORANGE, bold=True)
txbox(s, 0.9, 1.6, 11.6, 0.85, ["这学期真正记住的几件事"], size=30, bold=True, color=WHITE)
items = [
    ("分词是分母，错了后面全歪", "黄旭华 59 次，分词只数到 53"),
    ("工具在哪会错，得自己先试", "“就是太贵了”被判成正面"),
    ("图的价值在关系定得准", "13 个点 71 条边，结构一眼看出来"),
    ("缺就写缺，别装做过", "微词云、Gephi、代码截图"),
]
y = 2.7
for a, b in items:
    rect(s, 0.9, y + 0.05, 0.07, 0.5, ORANGE)
    txbox(s, 1.15, y, 11.2, 0.4, [a], size=15, color=WHITE, bold=True)
    txbox(s, 1.15, y + 0.38, 11.2, 0.35, [b], size=11.5, color=RGBColor(0x9F, 0xAE, 0xC4))
    y += 0.95
txbox(s, 0.9, 6.6, 11.5, 0.4, ["谢谢老师。"], size=13, color=RGBColor(0x7C, 0x8B, 0xA3))

prs.save(OUT / "202521054070董安泽.pptx")
print("已生成", OUT / "202521054070董安泽.pptx", "共", len(prs.slides), "页")
