// 第6讲（2）知识图谱工具：Neo4j 建图脚本
// 在 Neo4j Browser 里整体粘贴执行即可复现

MERGE (:人物 {name: "大卫", desc: "夜之城边缘行者，主角"})
MERGE (:人物 {name: "露西", desc: "网络黑客，大卫的恋人"})
MERGE (:人物 {name: "曼恩", desc: "边缘行者小队队长"})
MERGE (:人物 {name: "多莉欧", desc: "曼恩的搭档与恋人"})
MERGE (:人物 {name: "琦薇", desc: "小队黑客，后出卖团队"})
MERGE (:人物 {name: "皮拉", desc: "小队成员"})
MERGE (:人物 {name: "丽贝卡", desc: "小队枪手"})
MERGE (:人物 {name: "法尔科", desc: "小队司机"})
MERGE (:人物 {name: "法拉第", desc: "中间人，替荒坂办事"})
MERGE (:人物 {name: "葛洛丽亚", desc: "大卫的母亲"})
MERGE (:组织 {name: "荒坂", desc: "巨型企业"})
MERGE (:地点 {name: "夜之城", desc: "故事发生地"})
MERGE (:地点 {name: "月球", desc: "露西的梦想之地"})

MATCH (a {name: "大卫"}), (b {name: "露西"}) MERGE (a)-[:恋人 {weight: 3}]->(b)
MATCH (a {name: "大卫"}), (b {name: "曼恩"}) MERGE (a)-[:师徒 {weight: 3}]->(b)
MATCH (a {name: "大卫"}), (b {name: "荒坂"}) MERGE (a)-[:对抗 {weight: 3}]->(b)
MATCH (a {name: "大卫"}), (b {name: "夜之城"}) MERGE (a)-[:生活在 {weight: 1}]->(b)
MATCH (a {name: "露西"}), (b {name: "荒坂"}) MERGE (a)-[:出身 {weight: 2}]->(b)
MATCH (a {name: "露西"}), (b {name: "月球"}) MERGE (a)-[:向往 {weight: 2}]->(b)
MATCH (a {name: "曼恩"}), (b {name: "多莉欧"}) MERGE (a)-[:恋人 {weight: 2}]->(b)
MATCH (a {name: "曼恩"}), (b {name: "琦薇"}) MERGE (a)-[:队长 {weight: 2}]->(b)
MATCH (a {name: "曼恩"}), (b {name: "皮拉"}) MERGE (a)-[:队长 {weight: 1}]->(b)
MATCH (a {name: "曼恩"}), (b {name: "丽贝卡"}) MERGE (a)-[:队长 {weight: 2}]->(b)
MATCH (a {name: "曼恩"}), (b {name: "法尔科"}) MERGE (a)-[:队长 {weight: 1}]->(b)
MATCH (a {name: "曼恩"}), (b {name: "夜之城"}) MERGE (a)-[:生活在 {weight: 1}]->(b)
MATCH (a {name: "琦薇"}), (b {name: "曼恩"}) MERGE (a)-[:出卖 {weight: 3}]->(b)
MATCH (a {name: "法拉第"}), (b {name: "琦薇"}) MERGE (a)-[:雇佣 {weight: 2}]->(b)
MATCH (a {name: "法拉第"}), (b {name: "荒坂"}) MERGE (a)-[:服务 {weight: 2}]->(b)
MATCH (a {name: "葛洛丽亚"}), (b {name: "大卫"}) MERGE (a)-[:母子 {weight: 3}]->(b)

// 查询：大卫的两跳关系
MATCH p=(a {name: "大卫"})-[*1..2]-(b) RETURN p LIMIT 50