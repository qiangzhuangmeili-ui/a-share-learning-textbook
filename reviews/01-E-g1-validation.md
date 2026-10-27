# 01-E G1远端文件与结构校验记录

- 日期：2026-10-26
- Issue：#68
- Draft PR：#69
- 分支：lesson/01-E
- 状态：G1结构预检通过；G2未启动。
- 执行方式：本轮从GitHub分支远端回读文件后执行脚本化CSV/ID/图结构检查。不是GitHub Actions运行，不声称CI通过。

## 1. 来源索引检查

- 文件：sources/sources.csv
- 当前blob SHA：5ed3d25f0e80b950258804696eebb9820e9445f1
- 来源记录数：18。
- source_id重复：0。
- 数据记录列数异常：0；所有记录均为11列。
- 本课来源卡：8/8可从lesson/01-E远端回读。
- 8张来源卡中的source_id均可在来源索引找到。
- 已更新SRC-SSE-01的访问日期、精确定位和核验状态。
- 已将SRC-CSDC-01从主页占位改为“中国结算公司概况”的精确URL，并明确标记直接访问超时。
- 新增6条source_id，均唯一：SRC-CSLAW-01、SRC-CSRC-ORG-01、SRC-CSRC-ISSUER-01、SRC-SZSE-ROLE-01、SRC-CSRC-CUSTODY-01、SRC-CSRC-INTERMEDIARY-01。

## 2. 图谱完整性复核

- curriculum/nodes-01.csv SHA：a529622920c82971872905db3591945a0f60b684。
- curriculum/edges-01.csv SHA：6fdaab5bf4bffa77b0e42ed8049464a8a75f5832。
- 节点数：21；关系数：35；requires关系数：30。
- 悬空边端点：0。
- requires子图成环：否。
- K-01-E-01/02/03与Q-01-E-01/02/03均已存在。
- 本阶段未改动节点ID、题号、节点状态或边文件。

## 3. 尚未完成的内容核验

- 来源元数据结构合格不等于每条教学论断已经被证据支持。
- 本课G2 claim ledger尚未创建；不得把G1 source card直接当作正文事实批准。
- 节点中仍引用部分旧种子source_id。G2形成论断—证据映射后，在G3再按实际证据更新节点来源关联；不在本轮擅自修改全课程图谱。
- 深交所本所简介、中国结算公司概况和证监会中介机构旧投教页面的直接访问超时，不能声称全文核读。
- PR #67也涉及全局来源文件；未来合并时可能需要按source_id去重并解决共享文件差异。本轮不合并任何PR。

## 4. 结论

G1来源卡、索引结构与当前课程图谱预检通过，可进入G2逐条核证。没有执行CI、PDF构建或G6独立审稿；没有创建教师答案。