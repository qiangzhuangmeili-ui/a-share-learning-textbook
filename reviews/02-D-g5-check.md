# 02-D G5作者自查报告｜2026-12-10

- 课程：02-D《股价变化与价格收益》
- 阶段：G5练习与自检卡设计。
- 当前结论：**G5学生侧交付完成；教师私有评分合同已创建；独立审阅待进行。**
- 学生仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`
- 学生分支：`lesson/02-D`
- 学生主PR：[#88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)，Open / Draft / 未合并。
- 关联Issue：[#87](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/87)，Open。
- 教师仓库：`qiangzhuangmeili-ui/a-share-learning-instructor-vault`，已通过GitHub仓库元数据确认 `private=true`。
- 教师分支：`lesson/02-D-g5-private-rubric`
- 教师PR：[#6](https://github.com/qiangzhuangmeili-ui/a-share-learning-instructor-vault/pull/6)，Open / Draft / 未合并。
- 本报告不是G6独立审稿、持证金融/法律专业意见、真实学员试学或评分门槛校准结果。

## 1. 本轮实际读取输入及SHA

### 项目标准与角色
- `README.md`：`1d763d6bca85117d3f7f6c83c9ddcbd4f3308cf8`
- `PROJECT_PLAN.md`：`f8b8a5b35bcd1a0f2ebe3d675ad3f0345c713a97`
- `docs/CONTENT_STANDARD.md`：`3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f`
- `docs/CHINESE_STUDENT_STYLE.md`：`5d2fbd937c940f3c4c471af37fe7bc49459550ca`
- `docs/SOURCE_POLICY.md`：`4fed7b2841fe9034f953b455667c0907a05509ea`
- `docs/PROJECT_WORKFLOW.md`：`49ff635c599599ffb136818df76e65f006b100c6`
- `docs/G6_ACCEPTANCE_SCOPE.md`：`cd1346c2f908b47d7aa6ba33f8f39816bebf5815`
- `docs/GRAPH_SPEC.md`：`c17d171a8267b0cb8a7a95bba0859608d102dfad`
- `prompts/roles/05_ASSESSMENT_DESIGNER.md`：`8d94873c4b7040c5137bac1cccdf87d7f8cff3b1`
- `prompts/roles/07_INDEPENDENT_REVIEWER.md`：`d73143153e819d0f5e06a8d1a8db21491268c6e5`
- `templates/ASSESSMENT_ITEM.md`：`b90aeb09f0bee9b801f4b264f79176d723c00d2c`
- `templates/SELF_CHECK_CARD.md`：`94757ef9abcf7863292b1ed2a4582cfbcba4444f`
- `assessment/README.md`：`dadb95eeaf8f222eca0cb1812543261c7e562c8d`

### 02-D课程输入
- `blueprints/02-D-g3.md`：`fde07070703b2e13df7f1b2c808054f8a0594620`
- `lessons/unit-02/02-D.md`：`765faf535762642d042bef54974c5deba3282e78`
- `sources/claim-ledgers/02-D.csv`：`564927c8dbdd5f2adc005cf319dc9c514f270b01`
- `sources/sources.csv`：`b9cf3f33e616b4947570f8d4dea1dd7137167d00`
- `curriculum/nodes-02.csv`：`5db498372cafba9d5b934b8f9b9ad8b188425d67`
- `curriculum/edges-02.csv`：`5c3c74bb82d8b7433c5be1804a4ad12eb8c5223e`
- `reviews/02-D-g4-check.md`：`85b011a4a831c9ea0510fc36fc0c13af6381b8a7`
- `reviews/02-D-g4-handoff.md`：`88702ed5459da7e32d94260fa997767dbde645d2`
- 对照样例：02-C正式题与卡片、02-C G5公开摘要/审稿任务单、02-B G5自查/题目映射、02-A G5题目映射均已读取。

### 教师Private仓库
- 教师库README：`f36801be6a8f3006cfe9faf5dd40b595eff098fd`；已核对禁止公开教师答案的隔离约定。
- 教师评分合同 `rubrics/02-D.md`：`9a2dd35fa08e1b99c1634498def368691c7f7888`。
- 虚构答卷回归文件 `tests/02-D-rubric-regression.json`：`6e106b214cb5481e01321cd4f516ee59751c8e9d`。
- 教师库元数据确认Private；教师PR #6为Open / Draft。

## 2. G5学生侧交付

| 文件 | 当前Blob SHA | 用途 |
|---|---|---|
| `assessment/unit-02/02-D.md` | `46768f545495b932f2702a819b20941ced284850` | 三道正式学生练习 |
| `cards/unit-02/02-D.json` | `e936fa11647fd12734997cf5a6c7e2d42ce80ebb` | 六张学生自检卡 |
| `reviews/02-D-g5-item-map.csv` | `75abfd63e040afae85bb9d9f356e38d68a0684de` | 正式题—节点—G2证据—关键错误映射 |
| `reviews/02-D-g5-assessment-contract-summary.md` | `e0f84c570659d1e8f8c0ac6a1f1fc98ff94b5c9f` | 不含答案的公开测评合同摘要 |
| `reviews/02-D-g5-public-review-brief.md` | `3569bbb53ff37f4435d174191a002c80ee0af402` | G6独立AI审稿任务单 |

### 题目与节点对齐
- Q-02-D-01 → K-02-D-01：每股价格变动额、上涨/下跌方向、观察报价与实际卖出成交价；4分钟。
- Q-02-D-02 → K-02-D-02：简单价格收益率、初始价格分母、正负百分比、价格收益的范围边界；5分钟。
- Q-02-D-03 → K-02-D-03：多因素解释、事实与推断区分、基本面推断边界；6分钟。
- 正式练习共30分，建议用时15分钟，分布在三个节点应用环节，计入60分钟课程，不增加课时。

### 自检卡覆盖
- CARD-02-D-01/02：K-02-D-01，recall + apply。
- CARD-02-D-03/04：K-02-D-02，compare + apply。
- CARD-02-D-05/06：K-02-D-03，recall + connect；CARD-02-D-06关联K-02-D-01。
- 共6张，2张/节点，建议合计20分钟，作为课后补充，不计入60分钟。
- 每张卡均有唯一card_id、node_id、难度、答题形式、提示、评分方式、pass_criteria、common_errors、反馈释放条件和重学链接。
- 所有学生卡的 `answer_ref` 与 `rubric_ref` 均为null；学生侧没有标准答案或教师评分密钥。

## 3. 教师侧私有交付

- 私有文件：`rubrics/02-D.md`
- 私有回归文件：`tests/02-D-rubric-regression.json`
- 私有PR：#6，Open / Draft / 未合并。
- 教师仓库经GitHub元数据复核为Private。
- 评分合同含三题参考答案、30分评分项、初始掌握门槛、六类关键错误及G2证据映射。
- 私有回归样例含10份虚构答卷/组合案例，包含高分但因未纠正关键错误而不得mastered的反例。
- 教师答案、评分密钥和回归样例没有写入学生仓库、学生练习、学生卡片或学生PR。

## 4. 初始评分合同
- 总分30分；Q1/Q2/Q3各10分。
- 初始建议通过门槛：总分≥24/30、每题≥8/10、无未纠正关键错误；题间不得补偿。
- 六类关键错误覆盖方向符号、观察价/成交价、收益率分母、价格收益/总回报、价格/基本面同比例推断、无证据的唯一原因或确定性预测。
- 门槛属于教学设计初值，未经过真实学员样本校准；不能声称信度、效度或区分度已验证。

## 5. 已执行静态校验
- 学生卡JSON成功解析；共6张卡，card_id唯一，三个节点各2张。
- 卡片类型覆盖recall、apply、compare、connect。
- 所有卡片的answer_ref/rubric_ref均为空；所有重学锚点均能在当前02-D教材中找到。
- 正式练习中Q-02-D-01/02/03三个assessment_id均存在；学生题面不含参考答案或评分rubric。
- item-map中的全部source_claim_ids均存在于02-D claim ledger；全部source_ids及卡片source_ids均存在于sources.csv。
- 手工复核计算：Q1 +0.60/−0.90元/股；Q2 +12%/−6%；Q3 −8%；CARD-02-D-03 +12%/+1.2%；CARD-02-D-04 −5%；CARD-02-D-06 −6%。
- nodes-02.csv、edges-02.csv、三个稳定node_id、正式题号、目标、60分钟预算和G2证据边界均未修改。
- 私有评分合同与学生材料SHA绑定一致；教师库Private属性与PR #6状态已复核。

## 6. 未完成验证与边界
- G5作者静态检查不是独立G6审稿；教师评分合同独立审查仍待进行。
- 24/30、每题8/10及关键错误掌握门槛尚未用真实学员样本校准。
- 10份虚构答卷只作人工评分合同一致性检查；没有运行CI、GitHub Actions、单元测试、集成测试或其他程序测试。
- 尚未开展真实学员试学、真实答题计时、评分者一致性研究或学习平台反馈门控测试。
- 不合并PR、不创建Release、不部署公网；仓库可见性保持原状。

## 7. G5结论与下一步

**G5作者交付：完成。独立审阅：待进行。**

下一角色：07独立质量审稿人（G6），依据本报告、公开测评合同摘要、G6任务单、学生正文、正式练习、自检卡、G3蓝图、G2 claim ledger、来源索引、节点和图谱关系开展独立审读。教师Private评分合同若不可访问，必须在G6报告中披露未直接审阅，不得猜测其内容。

G6不得把本作者自查当成独立通过；不得合并PR、发布Release或更改仓库可见性。

## 8. Git分支操作更正记录
本轮两份G5检查/交接文件首次调用时未显式传入目标分支，短暂写入学生仓库默认分支main。发现后，核对这两次提交的父子关系与main当前HEAD，使用带expected_sha的force-with-lease将main引用恢复至原父提交 `645675bd0e4f2ba7b94a4948b747a5e730a61cf9`。随后将两份文件显式写入 `lesson/02-D` 分支。复核要求：main当前HEAD应为上述原父提交，且main目录下不存在这两份G5文件；G5正式交付仅存在于lesson/02-D分支。
