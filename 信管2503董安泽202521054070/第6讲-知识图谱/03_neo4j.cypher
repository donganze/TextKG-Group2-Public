// 第6讲（2）知识图谱工具：三国人物关系，Neo4j 建图脚本
// 在 Neo4j Browser 里整体粘贴执行即可复现

MERGE (:人物 {name: "刘备", camp: "蜀"})
MERGE (:人物 {name: "关羽", camp: "蜀"})
MERGE (:人物 {name: "张飞", camp: "蜀"})
MERGE (:人物 {name: "诸葛亮", camp: "蜀"})
MERGE (:人物 {name: "赵云", camp: "蜀"})
MERGE (:人物 {name: "马超", camp: "蜀"})
MERGE (:人物 {name: "黄忠", camp: "蜀"})
MERGE (:人物 {name: "曹操", camp: "魏"})
MERGE (:人物 {name: "司马懿", camp: "魏"})
MERGE (:人物 {name: "孙权", camp: "吴"})
MERGE (:人物 {name: "周瑜", camp: "吴"})
MERGE (:人物 {name: "董卓", camp: "群雄"})
MERGE (:人物 {name: "吕布", camp: "群雄"})

MATCH (a {name: "刘备"}), (b {name: "关羽"}) MERGE (a)-[:义兄弟]->(b)
MATCH (a {name: "刘备"}), (b {name: "张飞"}) MERGE (a)-[:义兄弟]->(b)
MATCH (a {name: "刘备"}), (b {name: "诸葛亮"}) MERGE (a)-[:三顾]->(b)
MATCH (a {name: "刘备"}), (b {name: "赵云"}) MERGE (a)-[:部下]->(b)
MATCH (a {name: "刘备"}), (b {name: "马超"}) MERGE (a)-[:部下]->(b)
MATCH (a {name: "刘备"}), (b {name: "黄忠"}) MERGE (a)-[:部下]->(b)
MATCH (a {name: "关羽"}), (b {name: "张飞"}) MERGE (a)-[:义兄弟]->(b)
MATCH (a {name: "诸葛亮"}), (b {name: "刘备"}) MERGE (a)-[:辅佐]->(b)
MATCH (a {name: "诸葛亮"}), (b {name: "孙权"}) MERGE (a)-[:联吴]->(b)
MATCH (a {name: "诸葛亮"}), (b {name: "司马懿"}) MERGE (a)-[:北伐]->(b)
MATCH (a {name: "曹操"}), (b {name: "刘备"}) MERGE (a)-[:敌对]->(b)
MATCH (a {name: "曹操"}), (b {name: "吕布"}) MERGE (a)-[:杀]->(b)
MATCH (a {name: "曹操"}), (b {name: "司马懿"}) MERGE (a)-[:部下]->(b)
MATCH (a {name: "孙权"}), (b {name: "周瑜"}) MERGE (a)-[:部下]->(b)
MATCH (a {name: "周瑜"}), (b {name: "曹操"}) MERGE (a)-[:火攻]->(b)
MATCH (a {name: "董卓"}), (b {name: "吕布"}) MERGE (a)-[:义父]->(b)
MATCH (a {name: "吕布"}), (b {name: "董卓"}) MERGE (a)-[:弑]->(b)

// 查询：刘备的两跳关系
MATCH p=(a {name: "刘备"})-[*1..2]-(b) RETURN p LIMIT 50