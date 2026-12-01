# Changelog｜02-B

## v1.0.0 — 2026-11-27（G7 build candidate）
- 基于G6冻结版本构建静态教材、练习、自检卡HTML。
- 生成四份ReportLab Platypus PDF。
- 生成27节点/45边知识图谱JSON与CSV快照、34条来源元数据登记。
- 保留原始SVG；生成PNG仅用于PDF嵌入。
- 加入学生侧答案隔离与静态反馈门控限制说明。
- 本版本是私有构建候选，不是已发布版本；没有修改课程正文、正式题目或自检卡内容。

## 2026-12-01 — 负责人批准私有发布
- 负责人明确批准02-B学生教材私有发布；学生仓库继续保持Private。
- 02-B内容与G6结论不变：98/100，Critical=0，Major=0，Minor=2。
- 官方来源仅以链接和元数据形式列示；未将第三方法规PDF或网页全文复制进学生包。
- sources.csv中的license字段仍未逐项确定，因此本次范围仅限Private分发；公开分发仍待许可审计。
- 教师答案与评分合同继续留在独立Private教师仓库。
- HTML/PDF/ZIP五项资产已上传至私有GitHub Release `02-B-v1.0.0`，GitHub返回的SHA-256与G7构建清单完全一致。
- 不配置、不运行GitHub Actions/CI或单元、集成及自动化程序测试。


## 2026-12-01 — v1.0.0 私有GitHub Release发布完成
- Release/tag：[`02-B-v1.0.0`](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/releases/tag/02-B-v1.0.0)。
- 五项学生版资产已上传并核验；ZIP在GitHub上使用ASCII文件名`02-B-web-study-package.zip`，显示标签为`Web study package`。
- 仓库保持Private；本次仅限私有分发，不公开仓库或公网部署。
- Issue #84在资产核验与Release发布完成后关闭。
