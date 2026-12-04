# -*- coding: utf-8 -*-
"""
draw_network.py —— 第三讲作业③：三国人物共现网络，两种布局各出一张图
数据：三国人物网络_共现.gml（13 节点 / 71 边，边权 = 同回出现次数）
输出：作业截图/作业③_共现网络_力导向.png、作业③_共现网络_FR.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from matplotlib import font_manager

BASE = Path(__file__).resolve().parent
FONT = "C:/Windows/Fonts/msyh.ttc"
font_manager.fontManager.addfont(FONT)
CN = font_manager.FontProperties(fname=FONT).get_name()
plt.rcParams["font.family"] = [CN]
plt.rcParams["axes.unicode_minus"] = False

CAMP_COLOR = {"蜀": "#E8684A", "魏": "#5B8FF9", "吳": "#5AD8A6", "群雄": "#9270CA"}


def draw(g, pos, path, title):
    fig, ax = plt.subplots(figsize=(14, 10), dpi=160)
    deg = dict(g.degree(weight="weight"))
    dmax = max(deg.values()) or 1
    node_size = [320 + (deg[n] / dmax) * 1700 for n in g.nodes]
    colors = [CAMP_COLOR.get(g.nodes[n].get("camp", ""), "#999999") for n in g.nodes]
    wmax = max(d.get("weight", 1) for _, _, d in g.edges(data=True)) or 1
    widths = [0.5 + (g[u][v].get("weight", 1) / wmax) * 4.0 for u, v in g.edges]

    nx.draw_networkx_edges(g, pos, ax=ax, width=widths, edge_color="#B7C1D0", alpha=0.85)
    nx.draw_networkx_nodes(g, pos, ax=ax, node_size=node_size, node_color=colors,
                           edgecolors="white", linewidths=2.5)
    nx.draw_networkx_labels(g, pos, ax=ax, labels={n: g.nodes[n]["label"] for n in g.nodes},
                            font_size=15, font_family=CN,
                            font_color="#1B2A41", font_weight="bold")
    handles = [plt.Line2D([], [], marker="o", ls="", color=c, label=k, markersize=12)
               for k, c in CAMP_COLOR.items()]
    ax.legend(handles=handles, loc="lower left", frameon=False,
              prop={"family": CN, "size": 13}, title="阵营", title_fontproperties={"family": CN, "size": 13})
    ax.set_title(title, fontsize=20, color="#1B2A41", pad=18, fontproperties=None)
    ax.set_axis_off()
    fig.tight_layout()
    fig.savefig(path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("已生成", path.name)


def main():
    out = BASE / "作业截图"
    out.mkdir(exist_ok=True)
    import re
    raw = (BASE / "三国人物网络_共现.gml").read_text(encoding="utf-8")
    g = nx.Graph()
    for m in re.finditer(r"node\s*\[(.*?)\]", raw, re.S):
        b = m.group(1)
        nid = int(re.search(r"id\s+(\d+)", b).group(1))
        label = re.search(r'label\s+"(.*?)"', b).group(1)
        camp = re.search(r'camp\s+"(.*?)"', b)
        val = re.search(r"value\s+([\d.]+)", b)
        g.add_node(nid, label=label, camp=(camp.group(1) if camp else ""),
                   value=float(val.group(1)) if val else 1.0)
    for m in re.finditer(r"edge\s*\[(.*?)\]", raw, re.S):
        b = m.group(1)
        u = int(re.search(r"source\s+(\d+)", b).group(1))
        v = int(re.search(r"target\s+(\d+)", b).group(1))
        w = re.search(r"weight\s+([\d.]+)", b)
        g.add_edge(u, v, weight=float(w.group(1)) if w else 1.0)
    print("节点", g.number_of_nodes(), "边", g.number_of_edges())

    pos1 = nx.spring_layout(g, weight="weight", k=2.2, iterations=2000, seed=7)
    draw(g, pos1, out / "作业③_共现网络_力导向.png",
         "三国人物共现网络 · 力导向布局（节点大小按加权度数，边粗细按同回次数）")

    pos2 = nx.fruchterman_reingold_layout(g, weight="weight", iterations=1200, seed=42)
    draw(g, pos2, out / "作业③_共现网络_FR.png",
         "三国人物共现网络 · Fruchterman–Reingold 布局（同一份数据，换布局即换读法）")


if __name__ == "__main__":
    main()
