# -*- coding: utf-8 -*-
"""
build_echarts.py —— 第6讲（2）作业：用 ECharts 做 3 个以上图，其中一个是「关系」图
读取 kg_data.json，把数据内联进 HTML（离线可开），生成 02_echarts图谱.html
"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
kg = json.loads((OUT / "kg_data.json").read_text(encoding="utf-8"))

cats = ["人物", "组织", "地点"]
POS = {
    "荒坂": (0.0, 1.95), "法拉第": (1.15, 1.15), "葛洛丽亚": (-1.95, 1.0),
    "月球": (2.15, 0.85), "露西": (0.35, 0.8), "大卫": (-0.95, 0.55),
    "丽贝卡": (1.75, 0.1), "法尔科": (-2.2, -0.3), "曼恩": (-0.6, -0.75),
    "皮拉": (1.45, -0.95), "琦薇": (0.8, -1.55), "多莉欧": (-1.6, -1.5),
    "夜之城": (-0.15, -2.15),
}
SCALE = 39
nodes = [{
    "name": n["name"],
    "category": cats.index(n["kind"]),
    "value": n["kind"],
    "symbolSize": 46 if n["kind"] == "人物" else 54,
    "x": POS[n["name"]][0] * SCALE,
    "y": -POS[n["name"]][1] * SCALE,
    "label": {"color": "#fff"},
} for n in kg["nodes"]]
links = [{"source": l["source"], "target": l["target"],
          "value": l["rel"], "label": {"show": True, "formatter": l["rel"]}} for l in kg["links"]]

eps = list(range(1, 11))
s1 = [2631, 2260, 2500, 2095, 2450, 2302, 3039, 2474, 2917, 2506]
s2 = [3023, 3051, 2524, 3881, 1980, 3050, 3810, 2507, 2614, 2422]

html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>《边缘行者》知识图谱与数据可视化 · ECharts</title>
<script src="echarts.min.js"></script>
<style>
  body {{ margin:0; background:#f6f8fb; font-family:"Microsoft YaHei",sans-serif; }}
  .grid {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; padding:14px; }}
  .card {{ background:#fff; border-radius:10px; box-shadow:0 2px 10px rgba(0,0,0,.06); }}
  .chart {{ width:100%; height:430px; }}
  h2 {{ font-size:15px; margin:10px 0 0 14px; color:#334; font-weight:600; }}
  p.sub {{ margin:2px 0 0 14px; font-size:12px; color:#8a94a6; }}
</style>
</head>
<body>
<div class="grid">
  <div class="card">
    <h2>图一 · 《边缘行者》第一季人物关系图谱</h2>
    <p class="sub">13 个实体、16 条关系，按「人物 / 组织 / 地点」三类着色</p>
    <div id="g1" class="chart"></div>
  </div>
  <div class="card">
    <h2>图二 · 两季每集台词量对比</h2>
    <p class="sub">第二季集间波动更大（变异系数 0.11 → 0.20），多线并行让各集轻重不匀</p>
    <div id="g2" class="chart"></div>
  </div>
  <div class="card">
    <h2>图三 · 豆瓣短评星级分布</h2>
    <p class="sub">五星由 48 条降到 6 条，二星由 14 条升到 34 条</p>
    <div id="g3" class="chart"></div>
  </div>
  <div class="card">
    <h2>图四 · 短评情感词构成</h2>
    <p class="sub">负向词占比由 17.7% 升到 36.0%</p>
    <div id="g4" class="chart"></div>
  </div>
</div>
<script>
const kgNodes = {json.dumps(nodes, ensure_ascii=False)};
const kgLinks = {json.dumps(links, ensure_ascii=False)};

const g1 = echarts.init(document.getElementById('g1'));
g1.setOption({{
  tooltip: {{}},
  legend: [{{ data: {json.dumps(cats, ensure_ascii=False)}, bottom: 6, itemWidth: 10 }}],
  series: [{{
    type: 'graph', layout: 'none', roam: true, draggable: true,
    categories: {json.dumps([{"name": c} for c in cats], ensure_ascii=False)},
    symbolSize: 50,
    label: {{ show: true, fontSize: 12, color: '#fff', fontWeight: 'bold' }},
    lineStyle: {{ color: '#aab4c4', width: 1.6, curveness: 0.12,
                  label: {{ show: true, fontSize: 10, color: '#6b7687' }} }},
    edgeLabel: {{ show: true, fontSize: 10, color: '#6b7687', formatter: p => p.data.value }},
    emphasis: {{ focus: 'adjacency', lineStyle: {{ width: 3 }} }},
    data: kgNodes, links: kgLinks
  }}],
  color: ['#5B8FF9', '#F6903D', '#5AD8A6']
}});

const g2 = echarts.init(document.getElementById('g2'));
g2.setOption({{
  tooltip: {{ trigger: 'axis' }},
  legend: {{ data: ['第一季', '第二季'], bottom: 6 }},
  grid: {{ left: 55, right: 24, top: 40, bottom: 60 }},
  xAxis: {{ type: 'category', data: {json.dumps([f'第{i}集' for i in eps], ensure_ascii=False)}, axisLabel: {{ fontSize: 10 }} }},
  yAxis: {{ type: 'value', name: '台词字数', splitLine: {{ lineStyle: {{ color: '#eef1f6' }} }} }},
  series: [
    {{ name: '第一季', type: 'line', smooth: true, symbolSize: 6, data: {json.dumps(s1)},
       lineStyle: {{ width: 2.5 }}, itemStyle: {{ color: '#5B8FF9' }} }},
    {{ name: '第二季', type: 'line', smooth: true, symbolSize: 6, data: {json.dumps(s2)},
       lineStyle: {{ width: 2.5 }}, itemStyle: {{ color: '#F6903D' }} }}
  ]
}});

const g3 = echarts.init(document.getElementById('g3'));
g3.setOption({{
  tooltip: {{ trigger: 'axis' }},
  legend: {{ data: ['第一季', '第二季'], bottom: 6 }},
  grid: {{ left: 55, right: 24, top: 40, bottom: 60 }},
  xAxis: {{ type: 'category', data: ['五星', '四星', '三星', '二星', '一星'] }},
  yAxis: {{ type: 'value', name: '条数', splitLine: {{ lineStyle: {{ color: '#eef1f6' }} }} }},
  series: [
    {{ name: '第一季', type: 'bar', barWidth: 18, data: [48, 24, 27, 14, 6],
       itemStyle: {{ color: '#5B8FF9', borderRadius: [4, 4, 0, 0] }} }},
    {{ name: '第二季', type: 'bar', barWidth: 18, data: [6, 21, 47, 34, 11],
       itemStyle: {{ color: '#F6903D', borderRadius: [4, 4, 0, 0] }} }}
  ]
}});

const g4 = echarts.init(document.getElementById('g4'));
g4.setOption({{
  tooltip: {{ trigger: 'item', formatter: '{{b}}：{{c}} 个（{{d}}%）' }},
  legend: {{ bottom: 6 }},
  series: [{{
    type: 'pie', radius: ['38%', '62%'], center: ['50%', '46%'],
    label: {{ formatter: '{{b}}\\n{{d}}%', fontSize: 11 }},
    data: [
      {{ name: 'S1 正向', value: 172, itemStyle: {{ color: '#5B8FF9' }} }},
      {{ name: 'S1 负向', value: 37, itemStyle: {{ color: '#BFD4FF' }} }},
      {{ name: 'S2 正向', value: 110, itemStyle: {{ color: '#F6903D' }} }},
      {{ name: 'S2 负向', value: 62, itemStyle: {{ color: '#FFD3A8' }} }}
    ]
  }}]
}});

window.addEventListener('resize', () => [g1, g2, g3, g4].forEach(c => c.resize()));
</script>
</body>
</html>
"""
(OUT / "02_echarts图谱.html").write_text(html, encoding="utf-8")
print("已生成 02_echarts图谱.html")
