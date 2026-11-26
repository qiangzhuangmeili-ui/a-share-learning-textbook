# 02-B G3教学设计自查记录｜2026-11-26

- 课程：02-B《股东能做什么：权利、义务与治理基础》
- 节点：K-02-B-01/02/03；题号Q-02-B-01/02/03。
- 分支：`lesson/02-B`；Issue #81；主PR #82。
- 审查对象：`blueprints/02-B-g3.md`、`curriculum/edges-02.csv`。
- 审查性质：03教学设计师与06图谱建模师在本轮上下文中的内部一致性自查；不是独立G6审稿、真实零基础学习者试学或持证法律专业意见。
- 结论：**G3内部自查通过；课程负责人签收待办。**

## 1. 实际读取输入

- `prompts/roles/03_INSTRUCTIONAL_DESIGNER.md`（main，SHA `7f9ed8ca216cb4104d589d4861dd5ee29e5bbcb0`）
- `prompts/roles/06_GRAPH_ARCHITECT.md`（main，SHA `39e80273a384298a4ebe66bd6d8af6739df24236`）
- `docs/GRAPH_SPEC.md`（main，SHA `c17d171a8267b0cb8a7a95bba0859608d102dfad`）
- `templates/HANDOFF.md`（main，SHA `caaea651fb131f9c02a5214b39abdaa017573b88`）
- `blueprints/02-B-g0.md`（lesson/02-B，SHA `e1cedcbb748f8a9e11191b3f312ab95d47905a00`）
- `sources/02-B-g1.md`（lesson/02-B，SHA `616323828264538fafded1dfb570bbe1c5103bff`）
- `sources/claim-ledgers/02-B.csv`（lesson/02-B，SHA `e6733b579d577391f8b88976d00fa7d9fa8c61b9`）
- `reviews/02-B-source-review.md`（lesson/02-B，SHA `76d565b6bbdda9254c72a26f6a923a7a31c0f61b`）
- `curriculum/nodes-02.csv`（lesson/02-B，SHA `373fe97d6c1a5c80994fa621ebb4315633e10e7f`）
- `curriculum/edges-02.csv`（lesson/02-B，SHA `d22194dc5cf34482940a02e8cd865e7c48470f4a`）
- `curriculum/nodes-01.csv`（main，SHA `ef484b9e63c20ba872b70686226ec64d7a78cdb2`）
- `curriculum/edges-01.csv`（main，SHA `6fdaab5bf4bffa77b0e42ed8049464a8a75f5832`）
- `curriculum/lesson-map-02-10.csv`（curriculum/phase-01-architecture，SHA `53c58bc13dc0ecb341e12284dba7a717bd7b79a7`）
- `finished-lessons/01-A/教材.md`（main，SHA `15bd21468eba2d37bd0571d878f42052db1e6a5e`）
- `finished-lessons/01-F/教材.html`（main，SHA `477b7f0a5db8daf3cb0baf2409de11551dda540a`）
- `lessons/unit-02/02-A.md`（main，SHA `b4f03f5d1f8eac21c8baaa6ab6e22c72c9fd24aa`）

## 2. 教学设计检查

| 检查项 | 结果 | 结论 |
|---|---|---|
| G0目标与稳定ID | 保留3个既定目标、K-ID和Q-ID | 通过 |
| 时间预算 | 5+15+15+15+10=60分钟 | 通过 |
| 目标可观察性 | 每节点均规定作品字段和可检查表现 | 通过 |
| 先修激活 | 直接回顾02-A股东身份；有限责任只辅助回顾 | 通过 |
| 阅读路径 | 7个段落按权利类别→治理参与→适用条件递进 | 通过 |
| 完整示例→引导练习→独立应用 | 三节点均分别规划完整示范、引导任务和新情境Q题 | 通过 |
| 典型误解 | 直接资产/经营控制误解；一股一票绝对化；权利无条件/义务同一化 | 通过 |
| G2证据映射 | 关键段落均映射claim_id；blocked累积投票门槛明确排除 | 通过 |
| 7/30天复习 | 提供官方公告阅读和迁移任务；未宣称经实验验证 | 通过 |
| 无ChatGPT可学 | 阅读、例子、自检和复习均可独立完成 | 通过 |
| 中文表达风格 | 继承01-A先情境后定义、01-F情境对照与权利关系明确表达 | 通过 |
| 版权/案例 | 全部人物公司均为原创假设；真实公告仅作编辑参考 | 通过 |
| 答案隔离 | 蓝图未提供Q题标准答案、教师rubric或学员记录 | 通过 |

## 3. G2边界复核

- 只使用已核证的法律主张；对累积投票制门槛冲突保留blocked状态。
- 不将股东资产收益权写成固定分红承诺；分红细节交02-C。
- 不将信息权写成可无限查阅内部账簿；会计账簿/凭证的复杂条件只作边界提示。
- 不把控股股东/实际控制人/知情人员的特殊义务全部套给普通小股东。
- 不把股东会参与写成个人直接指挥日常经营。
- 不将某一板块、某一家公司的会议投票平台或章程条款泛化为全A股统一规则。

## 4. 图谱检查

详细结构结果见`reviews/02-B-g3-graph-check.md`：
- 27个唯一节点；
- 45条边；
- 所有边端点有效；
- requires边拓扑排序访问27/27节点，无环；
- 新增6条02-B候选边全部planned；
- 未修改任何稳定node_id、objective、assessment_id或estimate_minutes。

## 5. 未完成事项

- 课程负责人尚未签收G3蓝图及候选图谱边。
- G4学生正文未创建；三个lesson_anchor尚未解析。
- G5正式练习、学生自检卡及教师答案隔离尚未执行。
- G6、G7未开始；未运行CI；未声称完成真实学员试学或独立审稿。

## 6. G3门禁

**G3内部自查通过；图谱子任务通过；owner signoff pending。**

课程负责人签收后，才允许04_TEXTBOOK_AUTHOR开始G4学生正文。签收不授权PR合并、仓库公开或教材发布。
