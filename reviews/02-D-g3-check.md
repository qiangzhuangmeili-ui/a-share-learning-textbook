# 02-D G3教学设计自检｜2026-12-10

- 课程：02-D《股价变化与价格收益》
- 节点/题号：K-02-D-01/02/03；Q-02-D-01/02/03
- Issue / PR：[#87](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/87) / [#88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)
- 分支：`lesson/02-D`
- 角色：03教学设计师 + 06知识图谱建模师
- 状态：**G3设计、06图谱复核及负责人签收均已完成；G4已获准启动。**

## 1. 已读取的直接依赖
- `prompts/roles/03_INSTRUCTIONAL_DESIGNER.md`、`prompts/roles/06_GRAPH_ARCHITECT.md`；
- `docs/PROJECT_WORKFLOW.md`、`docs/CONTENT_STANDARD.md`、`docs/GRAPH_SPEC.md`、`docs/SOURCE_POLICY.md`、`docs/SOURCE_STANDARD.md`；
- `blueprints/02-D-g0.md`、`reviews/02-D-g2-handoff.md`、`reviews/02-D-source-review.md`、`sources/claim-ledgers/02-D.csv`；
- `curriculum/nodes-02.csv`、`curriculum/edges-02.csv`；
- PR #71分支`curriculum/phase-01-architecture`中的`curriculum/lesson-map-02-10.csv`之02-D行；
- `templates/HANDOFF.md`及02-A/02-B既有G3蓝图，作为格式和深度参考。

## 2. 教学设计核查
- 保持G0签收的三个稳定节点、三个正式题号、每节点15分钟和整课60分钟预算。
- 每个节点均对应可观察目标、教学活动、完整示例、引导练习、独立应用和达成证据。
- 先修只激活02-C现金分红与价格变化的区别；未重复教授利润、现金流、可分配利润。
- 设计原创虚构案例；价格和经营情境均明确为教学假设。
- 将观察价与实际卖出成交价区分；把价格变动额与价格收益率区分；公式分母明确为初始价格。
- 将本课口径限定为价格变化部分；股息、费用税费、公司行动、年化复利和估值等按G0边界交由后续课程。
- 股价变化原因只按多因素可能性解释；不提供定量权重、因果预测或个股建议。
- 三类典型误解、纠正反馈、自检策略和7/30天复习任务均已设计；未宣称真实学员实测。
- 未写正式Q题标准答案、教师评分rubric或学生版教材正文。

## 3. 图谱核查
- 06角色复核了三个D节点及其教材锚点、assessment_id和source_ids。
- 新增并获负责人签收的三条approved边：K-02-C-03→K-02-D-02 related_to；K-02-D-01→K-02-D-02 requires；K-02-D-01→K-02-D-03 related_to。
- 三条边端点均存在、无重复、无自指；全表requires有向图无环。
- nodes-02.csv的稳定节点字段未修改。
- 教材锚点是规划字段，G4尚未创建正文，因此未宣称锚点解析通过。
- 负责人已签收三条关系，edges-02.csv中三条边均已更新为approved。

## 4. 未解决问题
- G3蓝图已于2026-12-10由负责人签收；G4已获准启动，学生正文尚未创建。
- 课程地图PR #71仍Open/Draft；本轮只继承其02-D行所列主题/目标，并以PR #88已签收G0作为本课冻结基线。
- G2已标记的来源元数据和版权限制继续有效；第三方再利用许可未取得，G7仍需另行核查。
- 02-C的PR #86及其G7阻断保持独立，不因本课G3完成而改变。

**结论：** G3教学设计、06图谱复核及负责人签收均已完成；三条关系状态approved，G4已获准启动。此结论不是G4完成、G5通过、G6审稿通过或G7发布批准。
