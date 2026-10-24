# 01-D G0总编辑范围签收记录

- 日期：2026-10-24
- 主Issue：[ #66 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66)
- 主PR：[ #67（Draft）](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)
- 分支：`lesson/01-D`；基线：`main@b7c697161194cf9a53a51a8dd85bcabe661c8781`
- 角色：项目总编辑/协调者（G0范围验收）；**本记录不是G6独立审稿，也不是对G1来源或G2事实的确认。**

## 已复核材料
- `docs/PROJECT_WORKFLOW.md` V0.5：每课一个主Issue/分支/PR，G0—G5阶段增量提交；G6独立评审与G7发布审批分开。
- `docs/CONTENT_STANDARD.md` V0.6、`docs/SOURCE_POLICY.md` V0.1、`docs/HANDOFF_PROTOCOL.md`。
- `blueprints/01-D.md`、`reviews/01-D-g0-source-scout.md`、`reviews/01-D-g0-check.md`、`curriculum/nodes-01.csv`、`curriculum/edges-01.csv`、`curriculum/lesson-map-01.csv`。
- 对照 `finished-lessons/01-A/教材.md` 与 `finished-lessons/01-B/教材.md` 的中文定义/解释/案例风格；对照01-C PR #65所记录的私有发行与未合并状态。

## G0审查结论

**G0范围准入：通过。** 课程顺序正确，三个节点与三个题号映射明确，学习成果可观察，60分钟作为教学设计估计合理，主线聚焦资产权利、基金/ETF载体、风险收益与流动性；已明确中国法域优先、外国SEC仅作一般概念对照、正式题答案与教师参考答案分离、不得自动合并或公开。已有图谱自检记录可作为结构性证据，但不能代替CI或内容审稿。

### 进入G1前的具体修订与执行条件
1. 在来源索引/蓝图中显式纳入人民币现钞示例，以对应K-01-D-01中的“现金”；银行存款不能完全替代现钞这个例子。
2. 继续把ETF作为基金/产品形式与底层投资敞口分轴表达。上交所投教文章中存在“ETF风险较小”“相当于同时交易绩优股票”等容易被初学者理解为保证的宣传式概括；G4不能直接照搬，G2应标注范围与风险。
3. 不将美国SEC资产配置文章作为中国法规、存款保障、产品交易或适当性规则的证据。
4. 2026-10-09证监会征求意见公告明确写明待意见反馈和后续程序后发布实施；G1/G2/G7必须将其标作草案，发布前复核是否已有最终文本。
5. 任何具体ETF持仓、申赎、交易时段或流动性结论需使用产品法律文件/交易所规则的对应版本，不能由“ETF”名称泛化。

## 放行边界
- G0现在可标为 `G0-editor-approved`；允许在同一PR启动G1正式来源采集。
- G1只能产出来源卡、`sources/sources.csv`增量及G1记录；不撰写学生教材，不编制题目答案，不提前创建G2 claim ledger或宣布事实核证完成。
- G2、G3、G4、G5、G6、G7仍全部未通过。主PR保持Draft，仓库保持Private，不合并、不发行。
