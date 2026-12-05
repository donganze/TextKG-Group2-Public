# 文本数据采集与知识图谱 · 课程作业仓库

> 本仓库用于提交《文本数据采集与知识图谱》课程作业，**按讲次建立文件夹**归档。

- **姓名**：董安泽
- **学号**：202521054070
- **班级**：信管2503
- **课程**：文本数据采集与知识图谱
- **任课老师**：吴志祥

## 作业清单

| 序号 | 讲次与主题 | 完成日期 | 目录 |
| ---- | ---------- | -------- | ---- |
| 01 | 第1讲 感知世界：课程导言与分词 | 2026-12-04 | [第1讲-课程导言与分词/](第1讲-课程导言与分词/) |
| 02 | 第2讲 感知世界：词频统计与分析 | 2026-10-24 | [第2讲-词频统计与分析/](第2讲-词频统计与分析/) |
| 03 | 第3讲 感知世界：词云与可视化 | 2026-10-24 | [第3讲-词云与可视化/](第3讲-词云与可视化/) |
| 04 | 第4讲 感知世界：情感分析 | 2026-11-01 | [第4讲-情感分析/](第4讲-情感分析/) |
| 06 | 第6讲 组织世界：知识图谱 | 2026-11-30 | [第6讲-知识图谱/](第6讲-知识图谱/) |

## 结课作业（个人汇总）

| 内容 | 文件 |
| --- | --- |
| 结课汇报（网页版，21 页，方向键翻页） | `结课作业/汇报网页/index.html` |
| 提交用的 PDF（由网页版导出） | `结课作业/202521054070董安泽.pdf` |
| 生成脚本 | `结课作业/汇报网页/_build2.py`（改文案重跑即可） |

## 目录说明

```
.
├── README.md                  # 本说明文件
├── .gitignore                 # 告诉 git 哪些文件不用上传
├── .gitattributes             # 统一换行符，保证脚本跨平台可执行
├── push.sh                    # 一键提交脚本（可选）
├── 第1讲-课程导言与分词/       # 已提交
│   ├── README.md              # 本次作业说明与结论
│   ├── 001-word_cut_基本分词.ipynb
│   ├── 002-word_cut_科学家文本.ipynb
│   ├── 003-NER-企业年报-数字技术-安全管理.ipynb
│   ├── 004_使用大语言模型提取科技文献中的实体.ipynb
│   ├── dict.txt               # 用户词典（notebook 运行依赖）
│   └── stop_words.txt         # 停用词表（notebook 运行依赖）
├── 第2讲-词频统计与分析/       # 已提交
│   ├── README.md
│   ├── tf1_full_text_huangxuhua.ipynb
│   ├── tf1_full_text_sanguo.ipynb
│   ├── tf2_the_huangxuhua.ipynb
│   ├── tf2_the_three_kingdoms.ipynb
│   ├── tf3_cnki_keyword_trend.ipynb
│   ├── 论文阅读总结_LongLiveTheScientists.pptx
│   ├── fig1~fig4*.png         # 主题趋势四张成品图
│   └── *.txt / *.xlsx         # 文本、词表与 CNKI 导出数据（运行依赖）
├── 第3讲-词云与可视化/         # 已提交
│   ├── README.md
│   ├── wordcloud_huangxuhua.ipynb
│   ├── wordcloud_cn.ipynb
│   ├── 黄旭华词云_高清矩形版.png
│   ├── 黄旭华词云_头像剪影版.png
│   ├── echarts_三国人物.html   # 作业② ECharts 四图（含关系图）
│   ├── echarts_四图总览.png
│   ├── 三国人物网络_共现.net/.gml  # 作业③ 供 VOSviewer/Gephi 打开
│   └── *.txt / *.jpg           # 文本与遮罩图（运行依赖）
└── 第4讲-情感分析/             # 已提交
    ├── README.md
    ├── sentiment_analysis_1_chuji.ipynb
    ├── sentiment_analysis_2_timeline.ipynb
    ├── sentiment_analysis_3_大模型_健康文本细粒度情感抽取.ipynb
    ├── sentiment_analysis_4_大模型_朱自清_背影.ipynb
    ├── beijing_sentiment_timeline.png
    ├── timeline_ggplot.png
    ├── 第4讲-HanLP情感分析截图.png
    └── restaurant-comments.xlsx / 背影.txt   # 运行依赖
```

> 第 3 讲所需的 `simsun.ttf`（约 10MB 中文字体）**未入库**，运行前请自行放到对应目录，详见该讲 README。

## 归档约定

每讲一个文件夹，命名格式统一为 `第N讲-主题简称`，例如：

- `第1讲-课程导言与分词`
- `第2讲-词频统计与分析`
- `第3讲-词云与可视化`

每个讲次目录下放：该讲的全部 notebook、运行所依赖的数据文件（如 `dict.txt`、`stop_words.txt`），以及一份 `README.md` 说明本次作业完成情况。新增讲次时，同步更新上表的「作业清单」。
