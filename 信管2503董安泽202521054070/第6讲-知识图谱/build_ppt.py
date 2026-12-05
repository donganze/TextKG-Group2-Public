# -*- coding: utf-8 -*-
"""
build_ppt.py —— 第6讲作业 PPT：产业案例分析 + 知识图谱工具实践
输出：第6讲-知识图谱作业.pptx
"""
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Emu, Inches, Pt

OUT = Path(__file__).resolve().parent
NAVY = RGBColor(0x1B, 0x2A, 0x41)
GRAY = RGBColor(0x5A, 0x66, 0x78)
LIGHT = RGBColor(0xE8, 0xEE, 0xF7)
BLUE = RGBColor(0x2F, 0x6B, 0xD9)
ORANGE = RGBColor(0xE8, 0x8B, 0x2E)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Microsoft YaHei"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def txbox(slide, x, y, w, h, lines, size=18, color=NAVY, bold=False, align=PP_ALIGN.LEFT,
          spacing=1.35, font=FONT):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        run = p.add_run()
        run.text = line
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = font
    return box


def bar(slide, x, y, w, h, color):
    shape = slide.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def title(slide, text, kicker=None):
    bar(slide, 0, 0, 13.333, 0.16, BLUE)
    if kicker:
        txbox(slide, 0.75, 0.42, 8, 0.35, [kicker], size=13, color=ORANGE, bold=True)
        y = 0.78
    else:
        y = 0.6
    txbox(slide, 0.75, y, 11.8, 0.8, [text], size=30, bold=True)


def card(slide, x, y, w, h, head, body, accent=BLUE):
    bar(slide, x, y, 0.09, h, accent)
    box = slide.shapes.add_shape(1, Inches(x + 0.09), Inches(y), Inches(w - 0.09), Inches(h))
    box.fill.solid()
    box.fill.fore_color.rgb = RGBColor(0xF7, 0xF9, 0xFC)
    box.line.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    txbox(slide, x + 0.3, y + 0.18, w - 0.55, 0.4, [head], size=15, bold=True, color=NAVY)
    txbox(slide, x + 0.3, y + 0.68, w - 0.55, h - 0.8, body, size=11.5, color=GRAY, spacing=1.4)


# ---------- 1 封面 ----------
s = prs.slides.add_slide(BLANK)
bar(s, 0, 0, 13.333, 7.5, RGBColor(0x11, 0x1C, 0x2E))
bar(s, 0.9, 2.05, 0.1, 2.4, ORANGE)
txbox(s, 1.2, 1.95, 10.5, 0.5, ["第 6 讲 · 组织世界"], size=16, color=ORANGE, bold=True)
txbox(s, 1.2, 2.42, 11.2, 0.95, ["从「知识图谱 + 大模型」到画得出来的图谱"], size=33, bold=True, color=WHITE)
txbox(s, 1.2, 3.5, 11, 0.9,
      ["产业案例分析：丁香园 ｜ 工具实践：白板建模 · ECharts · Neo4j"], size=18,
      color=RGBColor(0xB9, 0xC6, 0xD8))
txbox(s, 1.2, 5.6, 10, 0.4, ["董安泽 ｜ 202521054070 ｜ 信管 2503"], size=14,
      color=RGBColor(0x8C, 0x9A, 0xB0))
txbox(s, 1.2, 6.0, 10, 0.4, ["《文本数据采集与知识图谱》结课作业"], size=12,
      color=RGBColor(0x6C, 0x7A, 0x90))

# ---------- 2 案例背景 ----------
s = prs.slides.add_slide(BLANK)
title(s, "病例、药品、指南都散着，模型凭什么不出错", "一、产业案例 · 丁香园（观澜网络）")
card(s, 0.75, 1.75, 3.85, 2.25, "痛点一：容错率极低",
     ["医疗是要命的事，模型说错一句", "就是事故。开放、快速迭代的", "大模型，与临床的严谨性天然", "冲突。"], ORANGE)
card(s, 4.75, 1.75, 3.85, 2.25, "痛点二：信息过载",
     ["指南、期刊、药监公告天天更新，", "医生没有时间逐篇读；", "决定用不用一个药，", "往往卡在“最新证据在哪”。"])
card(s, 8.75, 1.75, 3.85, 2.25, "痛点三：知识是散的",
     ["药品结构化数据、指南全文、", "诊疗方案各存一处，", "彼此不连通，", "模型检索时只能看到碎片。"], RGBColor(0x2E, 0xA6, 0x7A))
bar(s, 0.75, 4.45, 11.85, 0.02, RGBColor(0xD9, 0xE1, 0xEC))
txbox(s, 0.75, 4.7, 11.85, 0.5, ["知识图谱在这里的作用，不是画一张炫技的图，而是给大模型一个“事实锚点”。"],
      size=17, bold=True, color=NAVY)
txbox(s, 0.75, 5.3, 11.85, 1.6,
      ["丁香园有二十余年的垂类积累：问诊病例、健康百科、用药助手、科普图文。这些数据如果只是躺在库里，",
       "大模型用不上；把它们抽成“实体—关系—属性”，再把最新论文与既有药品、指南关联起来，模型才有据可依。",
       "——案例来源：《中国网信》2025 年第 5 期，丁香园董事长李天天署名文章。"], size=12, color=GRAY)

# ---------- 3 落地链条 ----------
s = prs.slides.add_slide(BLANK)
title(s, "图谱落地：三个场景，一条链路", "一、产业案例 · 知识图谱怎么用起来")
card(s, 0.75, 1.7, 3.8, 3.1, "① 医生端：临床进展简报",
     ["毫秒级抓取期刊、药监公告、", "学会指南，自动过滤非专业内容；",
      "再把新证据与用药助手的结构化", "药品数据、指南全文、诊疗方案",
      "", "融合，生成“临床影响警示”。", "", "→ 图谱负责“关联”，模型负责“读”。"], ORANGE)
card(s, 4.8, 1.7, 3.8, 3.1, "② 大众端：丁香 AI 助手",
     ["用户问“皮肤如何防晒”，", "回答不只是一句话，",
      "而是病因 + 分情况建议；", "", "背后是健康百科、问诊病例",
      "与用药数据被串成同一张网，", "检索到的不是网页，是实体。"])
card(s, 8.85, 1.7, 3.8, 3.1, "③ 问诊端：AI 生成病历",
     ["患者主诉常常混乱重复，", "模型先梳理、生成电子病历，",
      "医生在进诊室前就看到要点；", "", "这一步不追求“下诊断”，",
      "只做信息压缩——", "把风险留在人这一侧。"], RGBColor(0x2E, 0xA6, 0x7A))
bar(s, 0.75, 5.15, 11.85, 1.35, LIGHT)
txbox(s, 0.95, 5.3, 11.5, 1.1,
      ["我读下来的一条链路：垂类数据 → 实体与关系抽取 → 图谱融合（药品 / 指南 / 文献）→ 检索增强 → 场景化输出。",
       "这里真正稀缺的不是模型，是那二十年、能合法使用的结构化医疗数据。"], size=13, color=NAVY)

# ---------- 4 评价 ----------
s = prs.slides.add_slide(BLANK)
title(s, "我的评价：图谱不是护城河，更新与追责才是", "一、产业案例 · 自己的判断")
card(s, 0.75, 1.7, 5.9, 1.75, "批评一：只谈“效率提升”，不谈指标",
     ["文章举的例证都是“更快、更省事”，却没有感染率、误诊率、", "住院时长、药物不良事件这类可量化结果。产业界通病：", "把“接入大模型”当成果，把“指标没变差”当结论。"], ORANGE)
card(s, 6.7, 1.7, 5.9, 1.75, "批评二：图谱规模不是壁垒",
     ["实体三百万还是三千万，对临床决策差别有限；真正决定", "可用性的是更新频率与溯源能力——这条结论今天是不是", "还成立、出自哪版指南，比节点数重要得多。"])
card(s, 0.75, 3.65, 5.9, 1.75, "批评三：责任边界要写进流程",
     ["模型给的是“检索结果 + 提示”，不是诊断；", "所以产品形态上必须保留人工复核节点，",
      "这一点丁香园的文章自己也承认（保留人工协助）。"], RGBColor(0x2E, 0xA6, 0x7A))
card(s, 6.7, 3.65, 5.9, 1.75, "我的判断",
     ["医疗知识图谱的护城河有三层：数据授权 > 更新机制 > 算法。", "前两层做不好，第三层白搭；",
      "而这三层里，唯独算法最容易在 PPT 上被讲成全部。"], NAVY)
txbox(s, 0.75, 5.75, 11.85, 0.6,
      ["一句话：能让医生少看十篇文献当然好，但先证明它没让病人多担一分风险。"],
      size=16, bold=True, color=BLUE)

# ---------- 5 工具实践（一）----------
s = prs.slides.add_slide(BLANK)
title(s, "工具实践①：先把关系想清楚，再谈用什么画", "二、第 6 讲（2）知识图谱工具")
s.shapes.add_picture(str(OUT / "01_白板建模_人物关系.png"), Inches(0.55), Inches(1.6), height=Inches(4.0))
s.shapes.add_picture(str(OUT / "04_neo4j_编程绘制图谱.png"), Inches(6.75), Inches(1.6), height=Inches(4.0))
txbox(s, 0.55, 5.75, 5.9, 0.4, ["① 白板建模：13 个人物、17 条关系"], size=14, bold=True)
txbox(s, 0.55, 6.15, 5.9, 0.8,
      ["先手画清“谁跟谁、什么关系、关系叫什么”，再用工具实现。", "关系是读出来的：义兄弟、部下、敌对、义父、弑、杀。"], size=10.5, color=GRAY)
txbox(s, 6.75, 5.75, 5.9, 0.4, ["② 编程绘制：networkx 建模 + 输出 Cypher"], size=14, bold=True)
txbox(s, 6.75, 6.15, 5.9, 0.8,
      ["同一张图用代码再画一遍，附 03_neo4j.cypher，", "整体粘进 Neo4j Browser 即可复现。"], size=10.5, color=GRAY)

# ---------- 6 工具实践（二）----------
s = prs.slides.add_slide(BLANK)
title(s, "工具实践②：ECharts 四张图，关系图 + 三组统计", "二、第 6 讲（2）知识图谱工具")
s.shapes.add_picture(str(OUT / "02_echarts截图.png"), Inches(0.55), Inches(1.55), height=Inches(5.4))
txbox(s, 8.55, 1.7, 4.2, 0.4, ["图一 · 人物关系图谱"], size=13, bold=True, color=BLUE)
txbox(s, 8.55, 2.05, 4.2, 0.9, ["力导向自动排布，颜色分阵营，", "节点大小按连接数。", "刘备一个点连出去 10 条。"], size=10.5, color=GRAY)
txbox(s, 8.55, 3.0, 4.2, 0.4, ["图二 · 谁的关系最多"], size=13, bold=True, color=BLUE)
txbox(s, 8.55, 3.35, 4.2, 0.9, ["刘备 10 条，曹操、诸葛亮各 4 条，", "底下赵云、马超、黄忠只有 1 条。", "谁在故事中心，一眼能看出来。"], size=10.5, color=GRAY)
txbox(s, 8.55, 4.3, 4.2, 0.4, ["图三、图四 · 阵营与关系类型"], size=13, bold=True, color=BLUE)
txbox(s, 8.55, 4.65, 4.2, 1.4, ["蜀 7 人、魏 2、吴 2、群雄 2；", "关系里“部下”最多，占 7 条，", "其次是“义兄弟”。", "数据只来自《三国演义》原文，独立于小组案例。"], size=10.5, color=GRAY)
bar(s, 8.55, 6.05, 4.2, 0.9, LIGHT)
txbox(s, 8.7, 6.13, 3.9, 0.8, ["HTML 离线可开：", "02_echarts图谱.html + 本地 echarts.min.js"], size=10, color=NAVY)

prs.save(OUT / "第6讲-知识图谱作业.pptx")
print("已生成 第6讲-知识图谱作业.pptx，页数", len(prs.slides))
