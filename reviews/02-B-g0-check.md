# 02-B G0范围与立项核查记录｜2026-11-26

- 课程：02-B《股东能做什么：权利、义务与治理基础》
- 节点：K-02-B-01/02/03（已批准）
- 题号：Q-02-B-01/02/03（已批准）
- 仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`（Private）
- 分支：`lesson/02-B`\n- 主PR：[ #82 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/82)，Open/Draft，base=`main`，head=`lesson/02-B`。
- Issue：[ #81 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/81)
- 历史审稿队列：[Issue #80](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/80)
- 课程架构依据：[PR #71](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/71)，02-B行及单元02蓝图；PR仍Open/Draft，内容签收记录为2026-11-18。
- 审查性质：00总编辑G0范围自检；课程负责人已另于2026-11-26正式签收，见`reviews/02-B-g0-signoff-20261126.md`。本记录不是独立G6审稿或法律专业意见。

## 1. 实际读取的基线文件与SHA

| 文件/来源 | SHA或标识 | 本轮用途 |
|---|---|---|
| `PROJECT_PLAN.md` | `8877f16243e9e34e26df0918132cc415778d286c` | G0定义、G0—G7流程和答案隔离 |
| `docs/PROJECT_WORKFLOW.md` | `9c9baebe518aa527d95372ecd98e059bde667093` | 单课主PR与阶段门禁 |
| `docs/CONTENT_STANDARD.md` | `3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f` | 中文表达、读者版/编辑版分离 |
| `docs/SOURCE_POLICY.md` | `4fed7b2841fe9034f953b455667c0907a05509ea` | 中国官方来源优先、精确定位和版权 |
| `docs/HANDOFF_PROTOCOL.md` | `44090d51a18b9cfd82d342f740e53ea58038731e` | 跨阶段交接字段 |
| `prompts/roles/00_COORDINATOR.md` | `c23d0b5ae5a13751024d115b15e238316bffd46e` | 总编辑职责与单阶段工作边界 |
| `prompts/roles/01_SOURCE_RESEARCHER.md` | `e5b877fdc56d9a1fef417a97a8f63e85c960b70e` | G1只采集来源、不写教材 |
| `prompts/roles/02_FACT_CHECKER.md` | `ea6459e24e796d205780c193d6ae9c7fc4ef1a22` | G2逐条claim/source核验 |
| `prompts/roles/03_INSTRUCTIONAL_DESIGNER.md` | `7f9ed8ca216cb4104d589d4861dd5ee29e5bbcb0` | G3目标—证据—活动对齐 |
| `prompts/roles/04_TEXTBOOK_AUTHOR.md` | `d520211695a66314f4b95b3ca4d741d9807c01b1` | G4仅依据已核证据写作 |
| `prompts/roles/06_GRAPH_ARCHITECT.md` | `39e80273a384298a4ebe66bd6d8af6739df24236` | G3图谱关系语义与DAG |
| `curriculum/lesson-map-02-10.csv`（PR #71分支） | `53c58bc13dc0ecb341e12284dba7a717bd7b79a7` | 02-B标题、60分钟、主题、目标、产出和边界 |
| `curriculum/phase-01-architecture.md`（PR #71分支） | `48d591fe2452a0a715e8cf56094ed4bcf6213748` | 单元02总体目标、知识清单和相邻课程边界 |
| `curriculum/unit-dependencies-phase-01.csv`（PR #71分支） | `6a0d0ee3551be8513f275ee5ade52607dc39e843` | 单元级建议先修关系 |
| `blueprints/02-A-g0.md` | `bef09dad0b1a9d21dbf2b0ba820f1dd525f6da15` | 02-A已签收范围及02-B边界 |
| `blueprints/02-A-g3.md` | `5f13c246549cb768565e342d33546d03d9ba1377` | 前课教学结构、先修激活和法律边界 |
| `lessons/unit-02/02-A.md` | `b4f03f5d1f8eac21c8baaa6ab6e22c72c9fd24aa` | 直接承接前课概念和已发布表达风格 |
| `finished-lessons/01-A/教材.md` | `15bd21468eba2d37bd0571d878f42052db1e6a5e` | 生活化导入、先例子后术语 |
| `finished-lessons/01-F/教材.html` | `477b7f0a5db8daf3cb0baf2409de11551dda540a` | 情境对照、规范定义、关系边界和图示说明 |
| `curriculum/nodes-02.csv`（main基线） | `df89f7ee1a9ce81d102cedc99e96936e4fa6743e` | 延续02-A节点表字段与ID规则 |\n| `scripts/validate_curriculum.py` | `f2ee9f11a7fe4f6c5222b346b2eaad8a8f4252bd` | 确认现有脚本仅验证unit-01，不把它误报为unit-02校验 |
| `curriculum/edges-02.csv`（main基线） | `d22194dc5cf34482940a02e8cd865e7c48470f4a` | 后续G3再增边，不在G0改动 |

## 2. 课程地图对齐

PR #71的02-B行规定：60分钟；标题“股东能做什么：权利、义务与治理基础”；主题包括股东常见权利类别、股东会与表决权基础概念、权利适用条件；目标为在简化情境中识别相关股东权利并指出权利受法律和公司章程等条件约束；产出为股东权利辨析表。

本轮G0候选范围保留上述主题、目标方向、时长和产出，没有擅自扩大到分红计算、交易制度、估值或具体法律程序教学。

## 3. 目标—证据—题号核对

| 节点 | 可观察表现 | 学习证据 | 题号 | 结果 |
|---|---|---|---|---|
| K-02-B-01 | 区分参与治理、获取信息和经济利益等权利类别及其对象 | 权利类别/对象/用途辨析表 | Q-02-B-01 | 字段与映射已建立 |
| K-02-B-02 | 解释股东会与表决权基础概念，在简化情境中识别治理参与事项 | 治理参与/表决情境辨析 | Q-02-B-02 | 字段与映射已建立 |
| K-02-B-03 | 识别权利适用条件、基本义务与行使边界 | 适用条件/限制辨析表 | Q-02-B-03 | 字段与映射已建立 |

三个节点各15分钟，另有5分钟导入和10分钟整合，合计60分钟。学习时间为设计估计。

## 4. 课程边界与风险检查

- 02-A已处理股东身份、股份数量/比例和有限责任基础；02-B不重复。
- 02-C处理利润、现金流、分红和留存收益；02-B仅把经济利益列为权利类别之一，不展开分红条件和计算。
- 02-D/02-E处理价格收益和总回报；02-B不讲收益计算。
- 02-F处理增发、稀释和拆股；02-B不讲公司行动。
- G0不把“一股一票”、特定持股比例门槛、查阅会计账簿条件、股东会程序、股东责任例外等具体法律命题写成已核实结论；全部留待G1/G2按现行中国法源核验。
- 不将外国公司治理制度作为中国A股规则，不将某一家上市公司章程条款泛化到所有公司。
- 学生题目与教师答案分离；本轮只登记assessment_id，不生成题面答案或评分密钥。

## 5. 节点表与图谱处理

- `curriculum/nodes-02.csv`在原有3个02-A节点基础上新增3个02-B候选节点。
- 新增ID：K-02-B-01/02/03；新增题号：Q-02-B-01/02/03；每节点15分钟。
- `source_ids`留空，因为G1尚未启动；状态为`planned`，不代表学习者掌握状态。
- `curriculum/edges-02.csv`本轮不修改。G3再由图谱角色根据目标与证据决定requires/related_to等边；不得仅因课程先后就自动添加硬性先修边。

## 6. CSV结构核验\n\n对分支上的`curriculum/nodes-02.csv`远端回读后进行字段级检查：6个节点行；每行11列；节点ID和assessment_id均无重复；新增3个02-B节点各15分钟，source_ids为空，status为planned。新增节点锚点与02-B预定正文路径一致。当前仓库的`validate_curriculum.py`只读取nodes-01/edges-01并断言21个01节点，因此本轮没有将其错误地报告为unit-02验证通过。\n\n检查摘要：`{"rows":6,"columnCounts":[11],"nodeIds":["K-02-A-01","K-02-A-02","K-02-A-03","K-02-B-01","K-02-B-02","K-02-B-03"],"assessmentIds":["Q-02-A-01","Q-02-A-02","Q-02-A-03","Q-02-B-01","Q-02-B-02","Q-02-B-03"],"duplicateNodeIds":[],"duplicateAssessmentIds":[],"newNodes":[{"id":"K-02-B-01","assessment":"Q-02-B-01","minutes":"15","sourceIds":"","status":"planned"},{"id":"K-02-B-02","assessment":"Q-02-B-02","minutes":"15","sourceIds":"","status":"planned"},{"id":"K-02-B-03","assessment":"Q-02-B-03","minutes":"15","sourceIds":"","status":"planned"}],"minutes":45}`。\n\n## 7. G0自检结论与待签收项

**总编辑自检：完成。G0课程负责人签收：PASS / APPROVED（2026-11-26）。**

已完成：
- 对齐PR #71已签收的02-B课程地图行；
- 建立三个候选节点及题号；
- 明确60分钟预算、学习产出、02-A先修激活和02-C至02-G边界；
- 明确G1/G2法律核验方向和不得提前写入正文的事项；
- 将历史审稿收尾另建Issue #80，与02-B生产Issue #81分离。

尚未完成：
- 课程负责人签收G0节点、题号、目标、课时和边界；
- G1资料采集、G2事实核验、G3教学蓝图、G4学生教材、G5学生练习/G6/G7均未开始或未通过；
- 本轮未运行GitHub Actions，也未声称CI通过。

## 8. PR与分支状态复核

PR #82已创建，当前Open/Draft、未合并。PR base SHA为`eff6d915a0319c1509d3216099a0db23e41d849b`。在分支快照`719fa53eea743cf16fcf59a35fc75cc77186313d`时，远端compare为ahead 7、behind 0，4个文件变更。此后仅新增本审查记录和交接记录的元数据修订提交，没有改变G0课程范围或节点内容。GitHub PR接口在创建时返回mergeable=false；本轮不尝试合并，也不将其解释为已解决的冲突。后续如需合并，必须重新检查GitHub最终mergeability并取得明确授权。

## 9. G0门禁判断

当前状态：`G0-editor-self-check-complete / owner-signoff-pending`。
在负责人明确签收前，不启动G1正式资料采集，不撰写学生正文，不创建教师答案，不合并PR或发布。


## 9. 课程负责人签收后的门禁更新｜2026-11-26

课程负责人已明确批准G0，节点ID、题号、60分钟预算和课程边界冻结。G1来源研究已提交并通过G1自检（带明确排除项）；G2法律主张核证尚未开始。签收记录见`reviews/02-B-g0-signoff-20261126.md`，G1核查见`reviews/02-B-g1-check.md`。
