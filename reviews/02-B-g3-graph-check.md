# 02-B G3知识图谱复核记录｜2026-11-26

- 角色：06_GRAPH_ARCHITECT（G3图谱建模复核）
- 仓库/分支/Issue/PR：`qiangzhuangmeili-ui/a-share-learning-textbook` / `lesson/02-B` / #81 / #82。
- 输入：`docs/GRAPH_SPEC.md`；`curriculum/nodes-01.csv`；`curriculum/edges-01.csv`；`curriculum/nodes-02.csv`；原有`curriculum/edges-02.csv`；G0/G2蓝图和核查记录。
- 结论：**G3图谱子任务通过；课程负责人已签收6条新增边，状态为approved。**

## 1. 节点稳定性

- nodes-01.csv：21个节点。
- nodes-02.csv：6个节点（02-A 3个、02-B 3个）。
- 合计27个唯一node_id；未发现重复。
- 02-B三个节点保持K-02-B-01/02/03；目标、估时15分钟、作品、lesson_anchor、assessment_id及source_ids均未改变。
- 三个assessment_id仍为Q-02-B-01/02/03。
- 三个节点均有非空目标、锚点字段、assessment_id和source_ids；所有source_ids均在sources.csv中存在。

## 2. 新增候选边

| source → target | relation | 教学理由 |
|---|---|---|
| K-02-A-01 → K-02-B-01 | requires | 先理解股东身份，再识别股东权利类别 |
| K-02-A-01 → K-02-B-02 | requires | 先理解股东身份，再理解股东会参与渠道 |
| K-02-A-03 → K-02-B-03 | related_to | 有限责任概念有助于理解义务边界，但不构成硬性先修 |
| K-02-B-01 → K-02-B-02 | requires | 先识别权利类别，再理解治理参与和表决 |
| K-02-B-01 → K-02-B-03 | requires | 先识别权利对象，再分析条件与限制 |
| K-02-B-02 → K-02-B-03 | requires | 先理解股东会与表决，再分析程序条件和义务边界 |

原有4条02号单元边完整保留；新增6条边全部使用GRAPH_SPEC允许的关系类型。新增6条边状态均为approved；此前已有的4条边状态保持不变。

## 3. 结构化校验

- 节点总数：27；node_id唯一：PASS。
- 边总数：`edges-01.csv` 35条 + `edges-02.csv` 10条 = 45条。
- 边端点：全部source_id/target_id均存在于27节点集合。
- 关系类型：仅使用requires、related_to、contrasts_with、applies_to。
- requires边有向无环：通过拓扑排序访问全部27个节点，无环。
- 02-B三个节点均有目标、估时、作品、预定教材锚点、正式题号及source_ids。
- 学生教材`lessons/unit-02/02-B.md`已创建；三个lesson_anchor均与正文HTML锚点匹配。
- 正式练习文件尚未创建，因此Q题链接解析留待G5。
- 不修改nodes-01.csv、edges-01.csv、稳定node_id、objective、assessment_id或估时。

## 4. 设计边界

- 01-C的股债对照不直接设为02-B的requires；02-A是本课直接先修。
- 02-A有限责任只与02-B义务边界related_to，不要求重修02-A。
- 不设置K-02-B-03 → 02-C的边；课程顺序由课程地图决定，分红内容由02-C负责。
- 图谱是教学模型，不是学员掌握度或认知能力的诊断工具。

## 5. 未完成与限制

- 本轮仅验证静态CSV结构，不表示前端图谱已经导入或运行。
- 6条新增边已由课程负责人签收并标记为approved。
- G4已验证三个lesson_anchor实际存在；G5后须验证Q-02-B-01/02/03正式题目文件存在。
- 未运行GitHub Actions；不声称CI通过。

**图谱子任务结论：PASS（6 new edges owner-approved）。**
