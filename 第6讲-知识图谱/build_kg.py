# -*- coding: utf-8 -*-
"""
build_kg.py —— 第6讲（2）：三国人物关系图谱（独立作业，与小组案例无关）
输出：01_白板建模_人物关系.png、04_neo4j_编程绘制图谱.png、03_neo4j.cypher、kg_data.json
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib import font_manager

FONT = "C:/Windows/Fonts/msyh.ttc"
KAI = "C:/Windows/Fonts/simkai.ttf"
font_manager.fontManager.addfont(FONT)
font_manager.fontManager.addfont(KAI)
CN = font_manager.FontProperties(fname=FONT).get_name()
KAI_NAME = font_manager.FontProperties(fname=KAI).get_name()
plt.rcParams["font.family"] = [CN]
plt.rcParams["axes.unicode_minus"] = False

OUT = Path(__file__).resolve().parent

# 节点：三国人物 + 阵营
NODES = {
    "刘备": "蜀", "关羽": "蜀", "张飞": "蜀", "诸葛亮": "蜀",
    "赵云": "蜀", "马超": "蜀", "黄忠": "蜀",
    "曹操": "魏", "司马懿": "魏",
    "孙权": "吴", "周瑜": "吴",
    "董卓": "群雄", "吕布": "群雄",
}

# 边：头, 关系, 尾 —— 关系是人工读出来的，不是共现
EDGES = [
    ("刘备", "义兄弟", "关羽"), ("刘备", "义兄弟", "张飞"), ("关羽", "义兄弟", "张飞"),
    ("刘备", "三顾", "诸葛亮"), ("诸葛亮", "辅佐", "刘备"),
    ("刘备", "部下", "赵云"), ("刘备", "部下", "马超"), ("刘备", "部下", "黄忠"),
    ("诸葛亮", "联吴", "孙权"), ("孙权", "部下", "周瑜"),
    ("周瑜", "火攻", "曹操"), ("曹操", "敌对", "刘备"),
    ("董卓", "义父", "吕布"), ("吕布", "弑", "董卓"), ("曹操", "杀", "吕布"),
    ("曹操", "部下", "司马懿"), ("诸葛亮", "北伐", "司马懿"),
]

COLOR = {"蜀": "#E8684A", "魏": "#5B8FF9", "吴": "#5AD8A6", "群雄": "#9270CA"}

POS = {
    "刘备": (-0.9, 0.55), "关羽": (0.45, 1.5), "张飞": (-0.25, 1.85),
    "诸葛亮": (0.25, 0.1), "赵云": (-2.0, 0.55), "马超": (-1.85, -0.6),
    "黄忠": (-0.85, -0.95),
    "曹操": (1.85, -0.35), "司马懿": (2.7, 1.25),
    "孙权": (1.15, 1.6), "周瑜": (2.5, 0.45),
    "董卓": (-0.4, -1.75), "吕布": (0.85, -1.65),
}


def build():
    g = nx.DiGraph()
    for n, camp in NODES.items():
        g.add_node(n, camp=camp)
    for a, rel, b in EDGES:
        g.add_edge(a, b, rel=rel)
    return g


def _draw(g, ax, sketch=False):
    pos = POS
    deg = dict(g.degree())
    dmax = max(deg.values()) or 1
    size = [900 + deg[n] / dmax * 1500 for n in g.nodes]
    colors = [COLOR[g.nodes[n]["camp"]] for n in g.nodes]

    if sketch:
        edge_c, node_edge, lw, font_c, weight = "#333333", "#222222", 1.6, "#111111", "normal"
        node_colors = ["#ffffff" for _ in g.nodes]
    else:
        edge_c, node_edge, lw, font_c, weight = "#9aa4b2", "white", 2.2, "white", "bold"
        node_colors = colors

    nx.draw_networkx_edges(g, pos, ax=ax, edge_color=edge_c, width=1.6,
                           arrows=True, arrowsize=14, connectionstyle="arc3,rad=0.08",
                           node_size=size)
    nx.draw_networkx_nodes(g, pos, ax=ax, node_color=node_colors, node_size=size,
                           edgecolors=(colors if sketch else node_edge), linewidths=lw)
    nx.draw_networkx_labels(g, pos, ax=ax, font_size=13,
                            font_family=(KAI_NAME if sketch else CN),
                            font_color=font_c, font_weight=weight)
    nx.draw_networkx_edge_labels(
        g, pos, ax=ax, edge_labels={(u, v): d["rel"] for u, v, d in g.edges(data=True)},
        font_size=9, font_family=CN, label_pos=0.55,
        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.8))

    handles = [plt.Line2D([], [], marker="o", ls="", color=c, label=k, markersize=11,
                          markeredgecolor="#222" if sketch else c)
               for k, c in COLOR.items()]
    ax.legend(handles=handles, loc="lower right", frameon=False,
              prop={"family": CN, "size": 11}, title="阵营",
              title_fontproperties={"family": CN, "size": 11})


def draw(g, path, style="clean"):
    fig, ax = plt.subplots(figsize=(14, 9.5), dpi=200)
    if style == "sketch":
        with plt.rc_context({"font.family": [KAI_NAME], "path.sketch": (1.6, 120, 2)}):
            _draw(g, ax, sketch=True)
    else:
        _draw(g, ax)
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("已生成", path.name)


def cypher(g):
    lines = ["// 第6讲（2）知识图谱工具：三国人物关系，Neo4j 建图脚本",
             "// 在 Neo4j Browser 里整体粘贴执行即可复现", ""]
    for n in g.nodes:
        lines.append(f'MERGE (:人物 {{name: "{n}", camp: "{g.nodes[n]["camp"]}"}})')
    lines.append("")
    for u, v, d in g.edges(data=True):
        lines.append(f'MATCH (a {{name: "{u}"}}), (b {{name: "{v}"}}) MERGE (a)-[:{d["rel"]}]->(b)')
    lines.append("")
    lines.append("// 查询：刘备的两跳关系")
    lines.append('MATCH p=(a {name: "刘备"})-[*1..2]-(b) RETURN p LIMIT 50')
    return "\n".join(lines)


def main():
    g = build()
    draw(g, OUT / "04_neo4j_编程绘制图谱.png", "clean")
    draw(g, OUT / "01_白板建模_人物关系.png", "sketch")
    (OUT / "03_neo4j.cypher").write_text(cypher(g), encoding="utf-8")
    data = {
        "nodes": [{"name": n, "camp": g.nodes[n]["camp"], "degree": g.degree(n)}
                  for n in g.nodes],
        "links": [{"source": u, "target": v, "rel": d["rel"]} for u, v, d in g.edges(data=True)],
    }
    (OUT / "kg_data.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print("节点", g.number_of_nodes(), "边", g.number_of_edges())


if __name__ == "__main__":
    main()
