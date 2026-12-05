# -*- coding: utf-8 -*-
"""build_echarts.py —— 第6讲（2）：三国人物关系的 ECharts 页面（关系图 + 三张统计）"""
import json
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
kg = json.loads((OUT / "kg_data.json").read_text(encoding="utf-8"))

CAMP = {"蜀": "#E8684A", "魏": "#5B8FF9", "吴": "#5AD8A6", "群雄": "#9270CA"}
camps = list(CAMP)

nodes = [{
    "name": n["name"],
    "category": camps.index(n["camp"]),
    "value": n["camp"],
    "symbolSize": 34 + n["degree"] * 8,
} for n in kg["nodes"]]
links = [{"source": l["source"], "target": l["target"], "value": l["rel"]} for l in kg["links"]]

deg = sorted(((n["name"], n["degree"]) for n in kg["nodes"]), key=lambda x: x[1])
deg_names = [d[0] for d in deg]
deg_vals = [d[1] for d in deg]

camp_cnt = Counter(n["camp"] for n in kg["nodes"])
rel_cnt = Counter(l["rel"] for l in kg["links"])

html = """<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<title>三国人物关系 · ECharts</title>
<script src="echarts.min.js"></script>
<style>
 body{margin:0;background:#f6f8fb;font-family:"Microsoft YaHei",sans-serif}
 .grid{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:14px}
 .card{background:#fff;border-radius:10px;box-shadow:0 2px 10px rgba(0,0,0,.06)}
 .chart{width:100%;height:420px}
 h2{font-size:15px;margin:10px 0 0 14px;color:#334}
 p.sub{margin:2px 0 0 14px;font-size:12px;color:#8a94a6}
</style></head><body>
<div class="grid">
 <div class="card"><h2>图一 · 三国人物关系（人工读出来的关系）</h2>
  <p class="sub">13 人、17 条关系；颜色分阵营，大小按连接数</p><div id="g1" class="chart"></div></div>
 <div class="card"><h2>图二 · 谁的关系最多</h2>
  <p class="sub">按连接数排序，刘备 10 条居首</p><div id="g2" class="chart"></div></div>
 <div class="card"><h2>图三 · 各阵营人数</h2>
  <p class="sub">蜀 7、魏 2、吴 2、群雄 2</p><div id="g3" class="chart"></div></div>
 <div class="card"><h2>图四 · 关系类型</h2>
  <p class="sub">部下最多，其次义兄弟</p><div id="g4" class="chart"></div></div>
</div>
<script>
const N = __NODES__, L = __LINKS__;
const g1 = echarts.init(document.getElementById('g1'));
g1.setOption({
 tooltip:{},
 legend:[{data:__CAMPS__,bottom:6,itemWidth:10}],
 series:[{type:'graph',layout:'force',roam:true,label:{show:true,fontSize:12,color:'#fff',fontWeight:'bold'},
  force:{repulsion:420,edgeLength:[80,150],gravity:0.1},
  edgeLabel:{show:true,fontSize:10,color:'#6b7687',formatter:p=>p.data.value},
  lineStyle:{color:'#aab4c4',width:1.5,curveness:0.1},
  categories:[{name:'蜀'},{name:'魏'},{name:'吴'},{name:'群雄'}],
  data:N, links:L}],
 color:['#E8684A','#5B8FF9','#5AD8A6','#9270CA']});
const g2 = echarts.init(document.getElementById('g2'));
g2.setOption({
 grid:{left:60,right:30,top:20,bottom:30},
 xAxis:{type:'value',name:'连接数',splitLine:{lineStyle:{color:'#eef1f6'}}},
 yAxis:{type:'category',data:__DEGN__,axisLabel:{fontSize:11}},
 series:[{type:'bar',data:__DEGV__,itemStyle:{color:'#5B8FF9',borderRadius:[0,4,4,0]},barWidth:14}]});
const g3 = echarts.init(document.getElementById('g3'));
g3.setOption({
 grid:{left:50,right:30,top:30,bottom:30},
 xAxis:{type:'category',data:__CAMPK__},
 yAxis:{type:'value',name:'人数',splitLine:{lineStyle:{color:'#eef1f6'}}},
 series:[{type:'bar',data:__CAMPV__,barWidth:40,
   itemStyle:{color:p=>['#E8684A','#5B8FF9','#5AD8A6','#9270CA'][p.dataIndex],borderRadius:[4,4,0,0]},label:{show:true,position:'top'}}]});
const g4 = echarts.init(document.getElementById('g4'));
g4.setOption({
 tooltip:{trigger:'item',formatter:'{b}：{c} 条（{d}%）'},
 legend:{bottom:6},
 series:[{type:'pie',radius:['35%','62%'],center:['50%','46%'],label:{fontSize:11},
  data:__REL__}]});
</script></body></html>
"""

html = (html.replace("__NODES__", json.dumps(nodes, ensure_ascii=False))
            .replace("__LINKS__", json.dumps(links, ensure_ascii=False))
            .replace("__CAMPS__", json.dumps(camps, ensure_ascii=False))
            .replace("__DEGN__", json.dumps(deg_names, ensure_ascii=False))
            .replace("__DEGV__", json.dumps(deg_vals, ensure_ascii=False))
            .replace("__CAMPK__", json.dumps(list(camp_cnt.keys()), ensure_ascii=False))
            .replace("__CAMPV__", json.dumps(list(camp_cnt.values()), ensure_ascii=False))
            .replace("__REL__", json.dumps([{"name": k, "value": v} for k, v in rel_cnt.items()], ensure_ascii=False)))

(OUT / "02_echarts图谱.html").write_text(html, encoding="utf-8")
print("已生成 02_echarts图谱.html")
