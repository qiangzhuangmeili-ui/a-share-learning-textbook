# 02-A G3知识图谱复核记录｜2026-11-19

> **文件性质：编辑工作记录，不是学生教材。**
> 角色：06知识图谱建模师（本轮在G3阶段执行图谱审查）。
> 结论：**图谱候选关系复核通过；关系状态保持planned。** 本记录不代表课程负责人已采纳整份G3蓝图，也不把尚未创建的G4正文锚点或G5题目文件标记为已验证。

## 1. 审查输入

| 文件 | 分支/版本 | SHA |
|---|---|---|
| prompts/roles/06_GRAPH_ARCHITECT.md | main | 39e80273a384298a4ebe66bd6d8af6739df24236 |
| docs/GRAPH_SPEC.md | main | c17d171a8267b0cb8a7a95bba0859608d102dfad |
| curriculum/nodes-01.csv | main | ef484b9e63c20ba872b70686226ec64d7a78cdb2 |
| curriculum/edges-01.csv | main | 6fdaab5bf4bffa77b0e42ed8049464a8a75f5832 |
| curriculum/nodes-02.csv | lesson/02-A | 8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23 |
| curriculum/lesson-map-02-10.csv | curriculum/phase-01-architecture | 53c58bc13dc0ecb341e12284dba7a717bd7b79a7 |
| blueprints/02-A-g3.md | lesson/02-A | a13714d42020c0e9a1939847fd53fd34a5b6f38a |

## 2. 节点稳定性与目标/题号/锚点覆盖

- nodes-01.csv包含21个节点；nodes-02.csv包含3个节点；合计24个节点ID，未发现重复ID。
- 02-A仍为K-02-A-01、K-02-A-02、K-02-A-03；其目标、估时、作品、教材锚点、assessment_id与G0基线一致。
- 三个节点均有非空objective、lesson_anchor和assessment_id；题号分别为Q-02-A-01、Q-02-A-02、Q-02-A-03。
- 三个节点的source_ids均能在当前sources/sources.csv中找到。
- **尚未完成的链接：** lessons/unit-02/02-A.md尚未由G4创建，因此三个lesson_anchor是预定锚点，不能声称已解析；G5尚未创建正式题面/评分合同，因此assessment_id当前只验证了映射字段存在，不能声称题目文件已存在。

## 3. 候选关系及教学判断

本轮创建curriculum/edges-02.csv，新增4条planned关系：

| source → target | relation | 判断 |
|---|---|---|
| K-01-C-01 → K-02-A-01 | related_to | 01-C普通股权益属性是02-A股东身份与公司法人财产关系的直接回顾；符合G0建议回顾，不设硬性门槛 |
| K-01-C-02 → K-02-A-01 | contrasts_with | 01-C一般公司债券债权属性与02-A股东权益身份形成对照；只用于辨析，不设硬性门槛 |
| K-02-A-01 → K-02-A-02 | requires | 先理解股份/股东身份，再解释股份数量和同类股份比例 |
| K-02-A-01 → K-02-A-03 | requires | 先理解股东与公司的基本关系，再解释股东责任边界 |

**不新增的关系：**
- 不将K-01-C-01或K-01-C-02连到K-02-A-01的requires边；G0明确它们是建议回顾，不是强制解锁。
- 不将K-01-C-03、K-01-B-03或K-01-E-03设为02-A硬性先修；它们不是三个既定目标的必要最低条件。
- 不新增K-02-A-02 → K-02-A-03的requires边；有限责任的基础解释不依赖先完成比例计算。

## 4. 结构化校验结果

| 检查项 | 方法/结果 | 结论 |
|---|---|---|
| 节点ID唯一 | 合并nodes-01与nodes-02检查24个ID | 通过 |
| 边端点存在 | 检查edges-01与edges-02全部source/target均在24节点集合内 | 通过 |
| 关系类型 | 新增边仅使用GRAPH_SPEC定义的related_to、contrasts_with、requires | 通过 |
| requires有向无环 | 合并现有35条边与新增4条边；32条requires；拓扑排序访问24/24节点 | 通过 |
| 02-A节点目标 | 三个节点均有objective | 通过 |
| 02-A教材锚点 | 三个节点均有预定lesson_anchor，但G4正文尚未创建 | 字段通过；目标解析待G4 |
| 02-A题号 | 三个节点均有assessment_id | 字段通过；正式题目待G5 |
| 02-A来源关联 | 三节点所有source_ids均存在于sources.csv | 通过 |
| 稳定ID/课程目标 | 未修改nodes-01、edges-01或nodes-02；未改节点ID/目标/题号/估时 | 通过 |

## 5. 交付与限制

- 新建curriculum/edges-02.csv，4条关系均保持planned，供后续课程负责人采纳和正式图谱导入。
- 未修改curriculum/nodes-01.csv、curriculum/edges-01.csv或curriculum/nodes-02.csv。
- 未修改任何稳定node_id、objective、assessment_id或估时。
- 本次拓扑检查是对当前CSV集合执行的结构校验，不等于生产图谱前端已导入或可运行。
- 未执行CI；不宣称CI通过。
- G4创建正文后必须解析三个教材锚点；G5创建题目后必须检查三个assessment_id的实际文件/链接。

## 6. 图谱复核结论

**G3图谱子任务通过（候选边复核通过，状态planned）。** 关系语义与G0的先修边界一致；新增requires边构成有向无环图；所有节点端点存在。图谱子任务通过不等于整份G3蓝图已经负责人采纳，也不等于G4/G5链接已完成。
