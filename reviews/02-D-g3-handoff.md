# 02-D G3→G4交接记录｜2026-12-10

- **课程：** 02-D《股价变化与价格收益》
- **节点/题号：** K-02-D-01/02/03；Q-02-D-01/02/03
- **仓库/分支：** `qiangzhuangmeili-ui/a-share-learning-textbook` / `lesson/02-D`
- **Issue / PR：** [#87](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/87) / [#88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)
- **G0：** 负责人已签收，PR #88评论ID 7574635491。
- **G1：** 来源收集通过，附明确排除项。
- **G2：** G2-pass-with-scope-restrictions。
- **G3：** 03教学设计和06图谱复核完成；负责人已于2026-12-10签收蓝图及三条图谱关系；**G4已获准启动，正文尚未创建**。

## 1. G3交付文件
- `blueprints/02-D-g3.md`：唯一核心问题、冻结范围、目标—活动—证据映射、先修激活、60分钟流程、G4阅读路径、原创案例、完整示例→引导练习→独立应用、三种误解、自检、7/30天复习、G2 claim映射及已签收图谱关系。
- `reviews/02-D-g3-graph-review.md`：06图谱角色复核、关系处理、端点/重复/自指/requires无环检查及节点—题号覆盖。
- `reviews/02-D-g3-check.md`：G3自检与门禁结论。
- `reviews/02-D-g3-handoff.md`：G3→G4交接。

## 2. 图谱变更
新增三条经负责人签收的`approved`关系：
- K-02-C-03 → K-02-D-02（related_to）：现金分红与价格变化收益口径的概念关联。
- K-02-D-01 → K-02-D-02（requires）：先理解价格差额，再学习简单价格收益率。
- K-02-D-01 → K-02-D-03（related_to）：价格变化现象与多因素解释边界的关联。

未修改nodes-02.csv中的稳定ID、目标、题号、教材锚点、assessment_id、source_ids或status。三条边通过结构检查，且已获负责人签收；`curriculum/edges-02.csv`中三条边均已改为`approved`。

## 3. G4获准执行的工作
04中文教材作者现已获准依据本蓝图与G2 claim ledger撰写`lessons/unit-02/02-D.md`原创学生正文，并按蓝图规划原创图示/文字替代。学生正文必须可脱离ChatGPT独立阅读。

## 4. G4必须遵守的限制
- 不将价格收益写成含股息总回报；02-E负责含息收益。
- 不把上一期价格无条件等同个人买入成交价；不把观察报价写成已实现卖出收入。
- 价格收益率分母必须是初始价格；每股价格变动额与百分比收益率分开。
- 不把股价多因素解释写成单因果规律、定量权重、未来预测或个股建议。
- 不复制、截图、翻译或改编未获许可的第三方资料。
- 不在学生正文出现claim_id、source_id、G0—G7、Issue/PR或编辑角色术语。
- 不创建教师答案、评分密钥或私有rubric；不将本蓝图中的示例误当正式Q题答案。
- 负责人已签收G3并授权G4；04中文教材作者现在可以启动G4。

## 5. 仍然有效的限制
- G2来源元数据缺口和SRC-PKU-01排除状态保持不变。
- 所有第三方来源均未取得本项目再利用许可；版权与发行授权由G7另行核查。
- 02-C PR #86的G7阻断仍由Issue #85/PR #86单独跟踪。
- PR #88保持Open/Draft；不合并、不创建Release、不部署公网。

**下一步：** 由04中文教材作者依据已签收蓝图与G2 claim ledger编写`lessons/unit-02/02-D.md`原创学生正文及必要原创图示；本次签收只授权G4启动，不代表G4已完成，也不授权G5—G7。
