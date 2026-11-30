# -*- coding: utf-8 -*-
"""
build_kg.py —— 第6讲（2）知识图谱工具：用 networkx 编程绘制《边缘行者》人物关系图谱
输出：
  01_白板建模_人物关系.png   手绘风格（模拟白板建模）
  04_neo4j_编程绘制图谱.png  规整风格（对应 Neo4j 的图结构）
  03_neo4j.cypher            可直接粘进 Neo4j 的建图语句
  kg_data.json               供 ECharts 使用的节点与边
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib import font_manager

FONT = "C:/Windows/Fonts/msyh.ttc"
font_manager.fontManager.addfont(FONT)
CN = font_manager.FontProperties(fname=FONT).get_name()
plt.rcParams["font.family"] = [CN]
plt.rcParams["axes.unicode_minus"] = False

OUT = Path(__file__).resolve().parent

# 节点：人物 / 组织 / 地点
NODES = {
    "大卫": ("人物", "夜之城边缘行者，主角"),
    "露西": ("人物", "网络黑客，大卫的恋人"),
    "曼恩": ("人物", "边缘行者小队队长"),
    "多莉欧": ("人物", "曼恩的搭档与恋人"),
    "琦薇": ("人物", "小队黑客，后出卖团队"),
    "皮拉": ("人物", "小队成员"),
    "丽贝卡": ("人物", "小队枪手"),
    "法尔科": ("人物", "小队司机"),
    "法拉第": ("人物", "中间人，替荒坂办事"),
    "葛洛丽亚": ("人物", "大卫的母亲"),
    "荒坂": ("组织", "巨型企业"),
    "夜之城": ("地点", "故事发生地"),
    "月球": ("地点", "露西的梦想之地"),
}

# 边：头, 关系, 尾, 权重
EDGES = [
    ("葛洛丽亚", "母子", "大卫", 3),
    ("大卫", "恋人", "露西", 3),
    ("大卫", "师徒", "曼恩", 3),
    ("曼恩", "恋人", "多莉欧", 2),
    ("曼恩", "队长", "琦薇", 2),
    ("曼恩", "队长", "皮拉", 1),
    ("曼恩", "队长", "丽贝卡", 2),
    ("曼恩", "队长", "法尔科", 1),
    ("琦薇", "出卖", "曼恩", 3),
    ("法拉第", "雇佣", "琦薇", 2),
    ("法拉第", "服务", "荒坂", 2),
    ("露西", "出身", "荒坂", 2),
    ("大卫", "对抗", "荒坂", 3),
    ("露西", "向往", "月球", 2),
    ("大卫", "生活在", "夜之城", 1),
    ("曼恩", "生活在", "夜之城", 1),
]

COLOR = {"人物": "#5B8FF9", "组织": "#F6903D", "地点": "#5AD8A6"}


def build():
    g = nx.DiGraph()
    for n, (kind, desc) in NODES.items():
        g.add_node(n, kind=kind, desc=desc)
    for h, rel, t, w in EDGES:
        g.add_edge(h, t, rel=rel, weight=w)
    return g


KAI = "C:/Windows/Fonts/simkai.ttf"
font_manager.fontManager.addfont(KAI)
KAI_NAME = font_manager.FontProperties(fname=KAI).get_name()


def draw(g, path, style="clean"):
    fig, ax = plt.subplots(figsize=(15, 10.5), dpi=200)
    if style == "sketch":
        with plt.rc_context({"font.family": [KAI_NAME], "axes.linewidth": 1.4,
                             "path.sketch": (1.6, 120, 2)}):
            _draw(g, ax, sketch=True)
    else:
        _draw(g, ax)
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("已生成", path.name)


def _draw(g, ax, sketch=False):
    pos = {
        "荒坂": (0.0, 1.95), "法拉第": (1.15, 1.15), "葛洛丽亚": (-1.95, 1.0),
        "月球": (2.15, 0.85), "露西": (0.35, 0.8), "大卫": (-0.95, 0.55),
        "丽贝卡": (1.75, 0.1), "法尔科": (-2.2, -0.3), "曼恩": (-0.6, -0.75),
        "皮拉": (1.45, -0.95), "琦薇": (0.8, -1.55), "多莉欧": (-1.6, -1.5),
        "夜之城": (-0.15, -2.15),
    }
    if sketch:
        palette = {"人物": "#ffffff", "组织": "#ffe9c9", "地点": "#d8f3e2"}
        colors = [palette[g.nodes[n]["kind"]] for n in g.nodes]
        edge_colors, line_w, font_c, edge_c = "#222222", 1.6, "#111111", "#333333"
    else:
        colors = [COLOR[g.nodes[n]["kind"]] for n in g.nodes]
        edge_colors, line_w, font_c, edge_c = "white", 2, "white", "#9aa4b2"
    sizes = [2600 if g.nodes[n]["kind"] == "人物" else 3400 for n in g.nodes]
    nx.draw_networkx_nodes(g, pos, ax=ax, node_color=colors, node_size=[s * 1.15 for s in sizes],
                           edgecolors=edge_colors, linewidths=line_w)
    nx.draw_networkx_edges(g, pos, ax=ax, edge_color=edge_c, width=1.8,
                           arrows=True, arrowsize=16, connectionstyle="arc3,rad=0.08",
                           node_size=2600)
    nx.draw_networkx_labels(g, pos, ax=ax, font_size=13,
                            font_family=(KAI_NAME if sketch else CN),
                            font_color=font_c, font_weight=("normal" if sketch else "bold"))
    nx.draw_networkx_edge_labels(g, pos, ax=ax,
                                 edge_labels={(u, v): d["rel"] for u, v, d in g.edges(data=True)},
                                 font_size=9, font_family=CN, label_pos=0.55,
                                 bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
    legend_colors = palette if sketch else COLOR
    handles = [plt.Line2D([], [], marker="o", ls="", color=c, label=k, markersize=11,
                          markeredgecolor="#222" if sketch else c)
               for k, c in legend_colors.items()]
    ax.legend(handles=handles, loc="lower left", frameon=False, prop={"family": CN, "size": 11})


def cypher(g):
    lines = ["// 第6讲（2）知识图谱工具：Neo4j 建图脚本",
             "// 在 Neo4j Browser 里整体粘贴执行即可复现", ""]
    for n, d in g.nodes(data=True):
        lines.append(f'MERGE (:{d["kind"]} {{name: "{n}", desc: "{d["desc"]}"}})')
    lines.append("")
    for u, v, d in g.edges(data=True):
        lines.append(f'MATCH (a {{name: "{u}"}}), (b {{name: "{v}"}}) '
                     f'MERGE (a)-[:{d["rel"]} {{weight: {d["weight"]}}}]->(b)')
    lines.append("")
    lines.append("// 查询：大卫的两跳关系")
    lines.append('MATCH p=(a {name: "大卫"})-[*1..2]-(b) RETURN p LIMIT 50')
    return "\n".join(lines)


def main():
    g = build()
    draw(g, OUT / "04_neo4j_编程绘制图谱.png", "clean")
    draw(g, OUT / "01_白板建模_人物关系.png", "sketch")
    (OUT / "03_neo4j.cypher").write_text(cypher(g), encoding="utf-8")
    data = {
        "nodes": [{"name": n, "kind": g.nodes[n]["kind"], "desc": g.nodes[n]["desc"]} for n in g.nodes],
        "links": [{"source": u, "target": v, "rel": d["rel"], "weight": d["weight"]}
                  for u, v, d in g.edges(data=True)],
    }
    (OUT / "kg_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("节点", g.number_of_nodes(), "边", g.number_of_edges())


if __name__ == "__main__":
    main()
