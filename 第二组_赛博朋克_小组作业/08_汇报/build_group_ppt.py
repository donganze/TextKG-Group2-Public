# -*- coding: utf-8 -*-
"""build_group_ppt.py —— 第二组案例汇报 PPT（12 页）"""
import csv
from pathlib import Path

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

BASE = Path(r"C:\Users\donganze\Desktop\第二组_赛博朋克_小组作业")
ANA = BASE / "06_分析结果"
OUT = BASE / "08_汇报"
OUT.mkdir(exist_ok=True)

NAVY = RGBColor(0x16, 0x1B, 0x26)
GRAY = RGBColor(0x5A, 0x66, 0x78)
LIGHT = RGBColor(0xF2, 0xF4, 0xF8)
BLUE = RGBColor(0x3D, 0x6A, 0xE0)   # S1
RED = RGBColor(0xE0, 0x5A, 0x3C)    # S2
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Microsoft YaHei"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def read(name):
    with (ANA / name).open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def tx(s, x, y, w, h, lines, size=16, color=NAVY, bold=False, align=PP_ALIGN.LEFT, sp=1.35):
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = sp
        r = p.add_run()
        r.text = line
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        r.font.name = FONT
    return box


def rect(s, x, y, w, h, color, line=None):
    sh = s.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line
    return sh


PAGE = {"n": 0}


def page(title, kicker, dark=False):
    PAGE["n"] += 1
    s = prs.slides.add_slide(BLANK)
    if dark:
        rect(s, 0, 0, 13.333, 7.5, NAVY)
    rect(s, 0, 0, 13.333, 0.12, RED if not dark else BLUE)
    tx(s, 0.7, 0.35, 9, 0.3, [kicker], size=11, color=(RED if not dark else BLUE), bold=True)
    tx(s, 0.7, 0.68, 11.9, 0.8, [title], size=25, bold=True, color=(NAVY if not dark else WHITE))
    tx(s, 0.7, 6.95, 6, 0.3, [f"{PAGE['n']:02d} / 12"], size=10, color=(GRAY if not dark else WHITE))
    return s


def bullets(s, x, y, items, size=15, gap=0.5, color=NAVY, mark="·", mark_color=None):
    for i, t in enumerate(items):
        tx(s, x, y + i * gap, 0.3, 0.4, [mark], size=size, color=(mark_color or RED), bold=True)
        tx(s, x + 0.32, y + i * gap, 5.6, 0.45, [t], size=size, color=color)


def card(s, x, y, w, h, label, value, note, color=BLUE, vsize=26):
    rect(s, x, y, w, h, LIGHT)
    rect(s, x, y, 0.06, h, color)
    tx(s, x + 0.22, y + 0.16, w - 0.4, 0.3, [label], size=10.5, color=GRAY)
    tx(s, x + 0.22, y + 0.52, w - 0.4, 0.62, [value], size=vsize, bold=True, color=NAVY)
    tx(s, x + 0.22, y + h - 0.5, w - 0.4, 0.4, [note], size=10, color=GRAY)


def pic(s, path, x, y, w=None, h=None):
    kw = {}
    if w:
        kw["width"] = Inches(w)
    if h:
        kw["height"] = Inches(h)
    s.shapes.add_picture(str(path), Inches(x), Inches(y), **kw)


def style_chart(ch, size=10):
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.BOTTOM
    ch.legend.include_in_layout = False
    ch.font.size = Pt(size)
    ch.font.name = FONT
    ch.font.color.rgb = GRAY


# ---------------- 1 封面 ----------------
s = prs.slides.add_slide(BLANK)
PAGE["n"] = 1
rect(s, 0, 0, 13.333, 7.5, NAVY)
rect(s, 0.8, 2.0, 0.09, 2.3, RED)
tx(s, 1.1, 1.85, 11, 0.35, ["《文本数据采集与知识图谱》小组案例 · 第二组"], size=12, color=RED, bold=True)
tx(s, 1.1, 2.25, 11.6, 0.9, ["群像叙事下的共情断裂"], size=38, bold=True, color=WHITE)
tx(s, 1.1, 3.15, 11.6, 0.5, ["《赛博朋克：边缘行者》两季的虚构文本与受众评价对比"], size=16, color=RGBColor(0xB9, 0xC6, 0xD8))
tx(s, 1.1, 5.0, 11, 0.4, ["项目统筹 / 整理：董安泽　202521054070　信管 2503"], size=13, color=RGBColor(0x9A, 0xA8, 0xBE))
tx(s, 1.1, 5.45, 11, 0.4, ["小组成员：（待补）"], size=12, color=RGBColor(0x6E, 0x7D, 0x94))
tx(s, 1.1, 6.55, 11, 0.35, ["2026.12"], size=11, color=RGBColor(0x6E, 0x7D, 0x94))

# ---------------- 2 缘起 ----------------
s = page("从「心疼大卫」到「争起来了」", "研究缘起")
tx(s, 0.7, 1.65, 6.0, 4.4,
   ["第一季播完，弹幕最高频的是「太痛」和「大卫」，",
    "观众是在为一个人难受。",
    "",
    "第二季播完，高频词变成「不是」「就是」「没有」，",
    "大家开始吵设定、吵叙事，没人再提那个人。"], size=14, color=GRAY, sp=1.55)
card(s, 7.3, 1.7, 5.2, 1.75, "S1 弹幕高频", "太痛 230 · 大卫 183", "情绪绑在具体人物身上", BLUE, vsize=22)
card(s, 7.3, 3.65, 5.2, 1.75, "S2 弹幕高频", "不是 114 · 就是 85", "换成否定与争辩", RED, vsize=22)
tx(s, 0.7, 6.15, 11.9, 0.7, ["不争论哪季更好看，只问：观众的情感落在谁身上，为什么掉下来了。"], size=14, bold=True, color=NAVY)

# ---------------- 3 数据全景 ----------------
s = page("四类语料，八个脚本，一条批处理", "数据与管线")
card(s, 0.7, 1.6, 2.9, 1.6, "字幕", "20 集", "两季各 10 集，另有英文轨", BLUE)
card(s, 3.75, 1.6, 2.9, 1.6, "豆瓣短评", "120 / 120", "长评各 40 条", RED)
card(s, 6.8, 1.6, 2.9, 1.6, "B 站弹幕", "2129 / 1836", "分集采集", BLUE, vsize=21)
card(s, 9.85, 1.6, 2.9, 1.6, "英文轨", "20529 / 18110", "词数，用于人名匹配", RED, vsize=19)
tx(s, 0.7, 3.55, 11.9, 3.2,
   ["管线：字幕清洗 → 词频与角色提及 → 豆瓣与弹幕统计 → 交叉分析",
    "",
    "01–08 号脚本各管一段，一键跑完.bat 顺序调用；",
    "中间产物都落成 CSV，换台机器重跑一遍结果一样。",
    "",
    "今天的每个数字，都能在 06_分析结果/ 里找到对应的表。"], size=14, color=GRAY, sp=1.5)

# ---------------- 4 采集与踩坑 ----------------
s = page("数据全是实采的，卡住的地方都留了痕", "采集规范与工程")
bullets(s, 0.7, 1.75, ["零 LLM 合成，标题、正文都是原样抓的",
                       "每条保留 URL、采集时间与截图",
                       "豆瓣匿名接口 120 条到顶",
                       "网页版先解 sha512 校验，深页仍 403",
                       "B 站 wbi 签名走不通，改采弹幕",
                       "英文字幕轨做词边界校验（D 不误伤 David）"], size=13.5, gap=0.55)
pic(s, BASE / "07_采集截图" / "20261127_SubHD_S1简日双语字幕包_Fp7ilG.png", 7.0, 1.7, h=4.9)
tx(s, 7.0, 6.55, 5.9, 0.4, ["字幕包下载留痕：S1 简日双语，2026-11-27 采集。"], size=10, color=GRAY)

# ---------------- 5 结构一：字数 ----------------
s = page("第二季说得更多，但每集轻重不匀", "结构对比 · 一")
ep = read("每集字数.csv")
cd = CategoryChartData()
cd.categories = [str(i) for i in range(1, 11)]
for season in ("S1", "S2"):
    cd.add_series(season, [int(r["字数"]) for r in ep if r["季"] == season])
ch = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(0.6), Inches(1.55), Inches(7.4), Inches(4.6), cd)
style_chart(ch.chart)
ch.chart.series[0].format.line.color.rgb = BLUE
ch.chart.series[1].format.line.color.rgb = RED
tx(s, 8.3, 1.7, 4.5, 4.6,
   ["S1 共 25,174 字，集均 2,517，集间 CV 0.11。",
    "",
    "S2 共 28,862 字，集均 2,886，集间 CV 0.20。",
    "",
    "总量只多三千七，但第二季有几集特别密，",
    "有几集明显松——多线并行，各集不匀。"], size=13, color=GRAY, sp=1.5)

# ---------------- 6 结构二：角色 ----------------
s = page("从一个人扛戏，到几个人分摊", "结构对比 · 二")
card(s, 0.7, 1.65, 2.85, 1.5, "S1 集中度 CV", "1.11", "10 人有提及", BLUE)
card(s, 3.7, 1.65, 2.85, 1.5, "S2 集中度 CV", "0.97", "6 人有提及", RED)
card(s, 6.7, 1.65, 2.7, 1.5, "S1 大卫", "57.1 /万字", "唯一主轴", BLUE)
card(s, 9.55, 1.65, 2.7, 1.5, "S2 塔莉亚 / D", "45.3 / 35.3", "两人分摊", RED)
tx(s, 0.7, 3.55, 11.9, 2.9,
   ["S1：大卫 144 次（57.1/万字），第二的曼恩只有 22.2。",
    "S2：塔莉亚 131 次（45.3）、D 102 次（35.3）；四名主角之一的微克只有 7 次（2.4）。",
    "",
    "两处要核的译名：微克英文是 Kingsley，台词里带「Weak Kingsley」的双关；",
    "另外英文轨里有个 Capri，出现 61 次，中文角色表里还对不上。"], size=13.5, color=GRAY, sp=1.5)

# ---------------- 7 高频词差值 ----------------
s = page("人的名字在退，零件和公司在进", "语义重心")
WANT = ["大卫", "塔莉亚", "露西", "曼恩", "芯片", "军用", "维达", "罗曼", "精神病"]
freq = {r["词"]: r for r in read("高频词.csv")}
picked = [w for w in WANT if w in freq]
cd = CategoryChartData()
cd.categories = picked
cd.add_series("S1 每万字", [float(freq[w]["S1每万字"]) for w in picked])
cd.add_series("S2 每万字", [float(freq[w]["S2每万字"]) for w in picked])
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.5), Inches(7.6), Inches(4.8), cd)
style_chart(ch.chart)
ch.chart.series[0].format.fill.solid()
ch.chart.series[0].format.fill.fore_color.rgb = BLUE
ch.chart.series[1].format.fill.solid()
ch.chart.series[1].format.fill.fore_color.rgb = RED
tx(s, 8.5, 1.65, 4.4, 4.8,
   ["掉：大卫 51.16 → 4.50、露西 20.62 → 0、曼恩 19.83 → 1.04。",
    "",
    "涨：塔莉亚 0 → 41.17、芯片 1.98 → 19.72、维达 0 → 14.19、罗曼 0 → 13.84。",
    "",
    "人的名字在退，零件和厂牌在进。"], size=12.5, color=GRAY, sp=1.5)

# ---------------- 8 豆瓣评价 ----------------
s = page("分数掉一分，五星几乎消失", "受众评价 · 豆瓣")
stars = read("星级分布.csv")
cd = CategoryChartData()
cd.categories = ["5 星", "4 星", "3 星", "2 星", "1 星"]
for season in ("S1", "S2"):
    cd.add_series(season, [int(r["条数"]) for r in stars if r["季"] == season])
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(0.6), Inches(1.5), Inches(7.4), Inches(4.6), cd)
style_chart(ch.chart)
ch.chart.series[0].format.fill.solid()
ch.chart.series[0].format.fill.fore_color.rgb = BLUE
ch.chart.series[1].format.fill.solid()
ch.chart.series[1].format.fill.fore_color.rgb = RED
tx(s, 8.3, 1.6, 4.5, 5.0,
   ["均分 3.76 → 2.78。",
    "",
    "五星 48 条只剩 6 条，三星堆到 47 条。",
    "",
    "负向词：每百条 30.8 → 51.7。",
    "",
    "不是有人开始打低分，是原来愿意给五星的人不见了。"], size=13, color=GRAY, sp=1.5)

# ---------------- 9 弹幕 ----------------
s = page("两个平台，指向同一个变化", "跨平台互证")
card(s, 0.7, 1.65, 3.6, 1.5, "弹幕条数", "2129 / 1836", "两季体量接近", BLUE)
card(s, 4.6, 1.65, 3.6, 1.5, "负向词每千条", "13.2 → 25.1", "翻了一倍", RED)
tx(s, 0.7, 3.5, 5.7, 3.0,
   ["S1 高频：太痛 230、大卫 183、月球 80、重锤 68、露西 61。",
    "",
    "S2 高频：不是 114、这个 104、就是 85、没有 72。"], size=13, color=GRAY, sp=1.5)
tx(s, 6.7, 3.5, 6.0, 3.0,
   ["豆瓣长评也在变：",
    "从讲人物命运、讲痛感，",
    "转向讨论设定合不合理、叙事撑不撑得住。",
    "",
    "两种文体不同，只并置对照，不混进同一个池子。"], size=13, color=GRAY, sp=1.5)

# ---------------- 10 交叉 ----------------
s = page("提到谁，分数就不一样了", "交叉归因")
cross = read("交叉提及.csv")
rows = [r for r in cross if r["季"] == "S1"]
tx(s, 0.7, 1.5, 5.9, 0.35, ["S1 · 提到角色的短评"], size=13, bold=True, color=BLUE)
tbl = s.shapes.add_table(len(rows) + 1, 3, Inches(0.7), Inches(1.9), Inches(5.9), Inches(2.2)).table
for j, h in enumerate(["角色", "提及均分", "未提及"]):
    tbl.cell(0, j).text = h
for i, r in enumerate(rows, start=1):
    tbl.cell(i, 0).text = r["角色"]
    tbl.cell(i, 1).text = f'{r["提及均分"]}（{r["提及条数"]}条）'
    tbl.cell(i, 2).text = r["未提及均分"]
rows2 = [r for r in cross if r["季"] == "S2"]
tx(s, 6.9, 1.5, 5.9, 0.35, ["S2 · 提到角色的短评"], size=13, bold=True, color=RED)
tbl2 = s.shapes.add_table(len(rows2) + 1, 3, Inches(6.9), Inches(1.9), Inches(5.9), Inches(2.6)).table
for j, h in enumerate(["角色", "提及均分", "未提及"]):
    tbl2.cell(0, j).text = h
for i, r in enumerate(rows2, start=1):
    tbl2.cell(i, 0).text = r["角色"]
    tbl2.cell(i, 1).text = f'{r["提及均分"]}（{r["提及条数"]}条）'
    tbl2.cell(i, 2).text = r["未提及均分"]
for t, hc in ((tbl, BLUE), (tbl2, RED)):
    for i, row in enumerate(t.rows):
        for cell in row.cells:
            cell.fill.solid()
            cell.fill.fore_color.rgb = hc if i == 0 else (WHITE if i % 2 else LIGHT)
            for p in cell.text_frame.paragraphs:
                if not p.runs:
                    continue
                r = p.runs[0]
                r.font.size = Pt(12)
                r.font.name = FONT
                r.font.bold = (i == 0)
                r.font.color.rgb = WHITE if i == 0 else NAVY
tx(s, 0.7, 5.1, 12.0, 1.7,
   ["第一季提大卫 4.64、提露西 4.71，都比没提的高近一分；",
    "第二季提 D 只有 2.65，反而低于没提的 2.81。",
    "塔莉亚、罗曼略高，但样本只有三四条，只能当方向看。"], size=13, color=GRAY, sp=1.5)

# ---------------- 11 机制与局限 ----------------
s = page("叙事分散、预期落差、旧作回响", "机制与局限")
bullets(s, 0.7, 1.7, ["叙事分散：四个人分摊，情感没有落点",
                      "预期落差：第一季把标准抬太高",
                      "旧作回响：大卫还剩 20 次，但不是在讲他"], size=14, gap=0.62)
tx(s, 0.7, 3.75, 11.9, 2.6,
   ["四项局限：",
    "短评只取热门排序前 120 条，约占条目评价 0.2%；",
    "提及次数是戏份的代理指标，不等于出场时长；",
    "情感用自建词表，没做人工标注校验；",
    "弹幕与短评文体不同，只做并置对照。"], size=12.5, color=GRAY, sp=1.45)
tx(s, 0.7, 6.25, 11.9, 0.5, ["结论只解释高赞评论的倾向，不做总体推断。"], size=13, bold=True, color=NAVY)

# ---------------- 12 计划与 Q&A ----------------
s = page("接下来做什么", "后续与致谢", dark=True)
bullets(s, 0.7, 1.8, ["补上组员分工与署名",
                      "样本再扩：短评与弹幕都加量",
                      "核角色表：Capri 与微克译名",
                      "把人物关系接成图谱再比一次"], size=15, gap=0.7,
        color=WHITE, mark_color=BLUE)
tx(s, 7.4, 2.2, 5.2, 1.2, ["Q & A"], size=48, bold=True, color=WHITE)
tx(s, 7.4, 3.6, 5.2, 1.6, ["仓库里有全部数据与脚本：", "第二组_赛博朋克_小组作业/" ], size=12, color=RGBColor(0xB9, 0xC6, 0xD8), sp=1.5)

prs.save(OUT / "第二组_赛博朋克两季对比.pptx")
print("已生成", OUT / "第二组_赛博朋克两季对比.pptx", "共", len(prs.slides), "页")
