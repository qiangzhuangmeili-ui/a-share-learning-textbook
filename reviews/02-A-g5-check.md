# 02-A G5练习与自检卡交付自查｜2026-11-19

- 课程：02-A《股票代表什么：从持有股票到股东身份》
- 稳定节点：K-02-A-01、K-02-A-02、K-02-A-03
- 正式题号：Q-02-A-01、Q-02-A-02、Q-02-A-03
- 关联Issue/PR：#77 / G4 PR #78（已合并）/ G5 PR #79（Open / Draft）
- 工作分支：lesson/02-A
- 使用角色：05练习与自检卡设计师
- 记录性质：G5作者交付与静态自查；不是独立G6审稿、真人试测或自动阅卷验证。

## 1. 当前结论

**G5学生侧题目、自检卡、题目证据映射，以及独立私有教师答案/评分合同和虚构回归样例均已创建；作者静态自查通过。G5作者侧交付完成，独立评分合同审阅仍待进行。**

## 2. 本轮实际读取的关键输入

| 文件 | Ref | SHA |
|---|---|---|
| `prompts/roles/05_ASSESSMENT_DESIGNER.md` | main | 8d94873c4b7040c5137bac1cccdf87d7f8cff3b1 |
| `PROJECT_PLAN.md` | main | 8877f16243e9e34e26df0918132cc415778d286c |
| `README.md` | main | 592d3089f0a71ea0dfb7862998a8a9af1398d226 |
| `docs/PROJECT_WORKFLOW.md` | main | 9c9baebe518aa527d95372ecd98e059bde667093 |
| `docs/CONTENT_STANDARD.md` | main | 3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f |
| `docs/SOURCE_POLICY.md` | main | 4fed7b2841fe9034f953b455667c0907a05509ea |
| `templates/ASSESSMENT_ITEM.md` | main | b90aeb09f0bee9b801f4b264f79176d723c00d2c |
| `templates/SELF_CHECK_CARD.md` | main | 94757ef9abcf7863292b1ed2a4582cfbcba4444f |
| `templates/HANDOFF.md` | main | caaea651fb131f9c02a5214b39abdaa017573b88 |
| `assessment/README.md` | main | dadb95eeaf8f222eca0cb1812543261c7e562c8d |
| `blueprints/02-A-g3.md` | lesson/02-A | 5f13c246549cb768565e342d33546d03d9ba1377 |
| `lessons/unit-02/02-A.md` | lesson/02-A | ef507d30f225945b514dc3916b0dcfb74fa0074a |
| `curriculum/nodes-02.csv` | main | 8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23 |
| `reviews/02-A-g4-source-map.csv` | lesson/02-A | f5354a3f33fbcb7596fa78598e5fa8baae8c2912 |
| `sources/claim-ledgers/02-A.csv` | lesson/02-A | 4dc307a70db5c11011fd98592aec66c70dda9530 |
| `sources/sources.csv` | lesson/02-A | d4e4c026faad0cf431246342b9db659a214360e2 |
| `reviews/01-F-g5-check.md` | main | cfa3e53a30db9379f7eda5265e9ae89d0187b488 |
| `assessment/unit-01/01-F.md` | main | 8612a8442e5f12b431c28d09dea20429e4d4d021 |
| `cards/unit-01/01-F.json` | main | a6f9ea37414f6a056bbd67d891be78c783dd6367 |

## 3. 学生侧交付物

1. `assessment/unit-02/02-A.md`
   - blob SHA：`f4ef44d21cf03bbc878b25123ae69ff23fb7d834`
   - 覆盖既定题号Q-02-A-01至Q-02-A-03。
   - Q-01区分公司财产、普通股股份及股东权利、公司债券持有人的债权请求。
   - Q-02明确考查“一股”的数量单位含义，并在同一类别股份、总数分母明确的简化条件下计算比例。
   - Q-03使用新公司、新人物、新数字，整合身份关系、同类股份比例、估算市值变化、公司债务与待核实股东行为，构成独立迁移任务。
   - 学生版仅含题干、作答要求和提交前自检，不含标准答案或评分rubric。

2. `cards/unit-02/02-A.json`
   - blob SHA：`854dbd9fd73295753e842265952b94fdebf90652`
   - 6张学生自检卡；card_id唯一。
   - 覆盖三个稳定节点，包含recall、compare、apply、connect四类。
   - 卡片答案与评分引用均为空值，答案状态为not_embedded；无待填私有位置占位符。
   - 每张卡都有难度、答题形式、提示、估时、反馈策略、重学链接和来源ID。

3. `reviews/02-A-g5-item-map.csv`
   - blob SHA：`fe6838c2693150e2907246e0a29c641f61749a1f`
   - 3条正式题目映射，记录题号、对齐节点、目标动词、题型、答题形式、估时、关键错误门槛、证据主张与来源。
   - Q-02-A-03作为综合迁移题，除主映射节点K-02-A-03外，显式关联K-02-A-01和K-02-A-02。
   - 私有评分合同状态记录为`created_in_private_vault_independent_review_pending`。

## 4. 教师答案与评分rubric隔离

- 已使用项目现有专用教师库：`qiangzhuangmeili-ui/a-share-learning-instructor-vault`。已安装仓库搜索结果标示其visibility为Private；库内README明确要求永久保持私有。
- 教师参考答案与评分合同：`rubrics/02-A.md`，blob SHA `baa6a5bc63b9d92db5f45b10e4019519e788805b`。
- 虚构评分回归材料：`tests/02-A-rubric-regression.json`，blob SHA `7fde05f6e353e3362719069eb7090ddb09199182`；共9个虚构案例。
- 教师库索引README：blob SHA `2858678b329ccfbcc9a48730da2df1a3263489a9`。
- 回归样例中每个案例的分项分数之和与expected_score一致，且不超过对应题目分值上限；这只是静态一致性检查，不是独立评分者认证或自动阅卷。
- 学生卡片仍保持answer_ref与rubric_ref为null，避免把教师文件路径暴露给学生端。教师答案、评分细则和合成作答没有复制进学生仓库。
- 未完成教师库所有协作者、第三方App和备份访问面的全面安全审计；不声称已完成权限安全审计。

## 5. 静态自查与复算

| 检查项 | 结果 |
|---|---|
| 3个正式题号与nodes-02.csv中的assessment_id一致 | 通过 |
| 三个稳定节点均有学生卡覆盖 | 通过 |
| 6个card_id唯一 | 通过 |
| recall / compare / apply / connect四类齐全 | 通过 |
| 独立迁移题使用新公司、新人物和新数字 | 通过 |
| Q-02明确覆盖“一股”作为数量单位 | 通过 |
| 所有卡片answer_ref与rubric_ref均为null | 通过 |
| 学生题目和卡片无标准答案/评分密钥文本 | 通过 |
| 所有卡片retry_link均对应教材实际HTML锚点 | 通过 |
| 卡片source_ids均存在于sources.csv | 通过 |
| 题目映射中的claim_id均存在于claim ledger | 通过 |
| 题目映射中的source_id均存在于sources.csv | 通过 |
| 题目映射中的node_id均存在于nodes-02.csv | 通过 |
| nodes-02.csv原文件未修改 | 通过 |
| 9个虚构回归案例的分项分数之和及题目上限检查 | 通过 |
| 自动阅卷、真人学员测试、评分者一致性测试 | 未执行 |

数字复核：
- Q-02-A-02：25,200 ÷ 840,000 = 3%。
- Q-02-A-03：30,000 × 12 = 360,000元；30,000 × 8 = 240,000元；两个报价下估算市值相差120,000元。
- CARD-02-A-04：28,800 ÷ 960,000 = 3%。
- CARD-02-A-06：18,000 ÷ 900,000 = 2%；18,000 × 9 = 162,000元；18,000 × 6 = 108,000元；两个报价下估算市值相差54,000元。

以上是静态文件和算术检查；题目估时属于设计估计，不是实际学员计时结果。

## 6. 课程范围与版本边界

- 未修改K-02-A-01/02/03的node_id、学习目标、15分钟估时或Q-02-A-01/02/03正式题号。
- 未修改`curriculum/nodes-02.csv`，其blob SHA仍为`8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23`。
- 学生题目沿用G2核查边界：不将二级市场成交金额写成法定责任上限，不把股价下跌解释成股东个人责任，不作绝对免责或当然连带责任结论。
- G4教材和证据映射没有修改。
- PR #78已按负责人授权合并。G5文件是在合并后的`lesson/02-A`工作分支继续形成；由于G4主PR已合并，G5学生文件通过后续PR #79审阅。这是负责人明确要求“先合并再进入G5”所导致的阶段性PR拆分。

## 7. G5门禁状态

**G5作者侧交付：完成；学生侧静态自查：通过；教师答案与评分合同：已存入专用Private教师库；独立评分合同复核：待进行。G5学生侧PR #79已建立并保持Draft；本轮未执行G6。**

本记录不代表G6独立内容审查通过、G7发布批准、自动阅卷通过或真实学习效果验证。

## 8. 下一步

- 由未参与本轮G5撰写的独立评估者，对教师评分合同、关键错误门槛、节点掌握判定及9例虚构回归材料做定向复核。
- 独立评估者不得将教师答案复制进学生仓库或学生文件。
- 复核完成后由课程负责人决定是否采纳G5，并进入G6独立教材审稿。
