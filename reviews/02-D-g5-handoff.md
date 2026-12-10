# 02-D G5交接记录｜2026-12-10

- 对话角色/本次任务：05练习与自检卡设计师｜G5学生练习与自检资源设计
- 日期/课号/节点ID：2026-12-10｜02-D｜K-02-D-01 / K-02-D-02 / K-02-D-03
- 学生仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`
- 学生分支：`lesson/02-D`
- 学生Issue/PR：[#87](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/87) / [#88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)，均Open；PR #88为Draft、未合并。
- 教师仓库：`qiangzhuangmeili-ui/a-share-learning-instructor-vault`（已核实Private）
- 教师分支/PR：`lesson/02-D-g5-private-rubric` / [PR #6](https://github.com/qiangzhuangmeili-ui/a-share-learning-instructor-vault/pull/6)，Open / Draft / 未合并。

## 1. 实际读取输入及SHA
- `blueprints/02-D-g3.md`：`fde07070703b2e13df7f1b2c808054f8a0594620`
- `lessons/unit-02/02-D.md`：`765faf535762642d042bef54974c5deba3282e78`
- `sources/claim-ledgers/02-D.csv`：`564927c8dbdd5f2adc005cf319dc9c514f270b01`
- `sources/sources.csv`：`b9cf3f33e616b4947570f8d4dea1dd7137167d00`
- `curriculum/nodes-02.csv`：`5db498372cafba9d5b934b8f9b9ad8b188425d67`
- `reviews/02-D-g4-handoff.md`：`88702ed5459da7e32d94260fa997767dbde645d2`
- 项目标准、角色、G6范围和对照课程文件SHA详见 `reviews/02-D-g5-check.md`。

## 2. 本次实际创建文件

学生仓库：
- `assessment/unit-02/02-D.md`：`46768f545495b932f2702a819b20941ced284850`
- `cards/unit-02/02-D.json`：`e936fa11647fd12734997cf5a6c7e2d42ce80ebb`
- `reviews/02-D-g5-item-map.csv`：`75abfd63e040afae85bb9d9f356e38d68a0684de`
- `reviews/02-D-g5-assessment-contract-summary.md`：`e0f84c570659d1e8f8c0ac6a1f1fc98ff94b5c9f`
- `reviews/02-D-g5-public-review-brief.md`：`3569bbb53ff37f4435d174191a002c80ee0af402`
- `reviews/02-D-g5-check.md`：`7371c03530bc57a06527e6502bf3dae01f68b859`。
- `reviews/02-D-g5-handoff.md`：本交接记录。

教师Private仓库：
- `rubrics/02-D.md`：`9a2dd35fa08e1b99c1634498def368691c7f7888`
- `tests/02-D-rubric-regression.json`：`6e106b214cb5481e01321cd4f516ee59751c8e9d`

## 3. 已证实事实及来源编号
- Q-02-D-01：CLM-02-D-001/002/006/010/012；SRC-TUP-01、SRC-INVESTOR-01。
- Q-02-D-02：CLM-02-D-003/004/005/006/007/008/009；SRC-TUP-01、SRC-FJBU-01、SRC-NCEPU-01。
- Q-02-D-03：CLM-02-D-011/014/015/016/017/018/019/020/021；SRC-INVESTOR-01、SRC-CSRC-16/17/18、SRC-SZSE-14。
- CLM-02-D-022为excluded-from-teaching，不得将“经营状况好则股价必然上涨”等表述作为普遍预测规则。
- 所有题目公司、人物和价格均为教学假设；未引入真实个股建议。

## 4. 未核问题/假设/阻断错误
- 24/30、每题8/10及关键错误掌握门槛尚未用真实学员样本校准。
- 教师评分合同尚未接受独立评估者复核；10份虚构答卷仅用于人工一致性推演。
- 实际学习平台是否执行“先作答后反馈”尚未测试。
- 没有进行真实学员试学、计时、评分者一致性研究或程序测试。
- 教师答案与评分合同只保存在Private教师库，严禁复制到学生仓库、学生卡片、网页或PDF。

## 5. 校验命令及结果
- 成功读取GitHub实际提交文件并取得Blob SHA。
- 学生卡JSON成功解析：6张卡、6个唯一card_id、每个节点2张，类型覆盖recall/apply/compare/connect。
- 所有answer_ref/rubric_ref为空；重学锚点均能在教材中定位。
- 三道正式题题号与三个稳定节点一一映射。
- item-map和卡片所用source_id均存在于sources.csv；source_claim_ids均存在于02-D claim ledger。
- 手工复核主要计算：Q1 +0.60/−0.90元每股；Q2 +12%/−6%；Q3 −8%；应用卡分别为+12%/+1.2%、−5%、−6%。
- 已确认教师仓库visibility为Private；教师PR #6为Open/Draft。
- 未运行CI、GitHub Actions、单元测试、集成测试或其他程序测试。

## 6. 任务门禁
**G5作者交付完成；独立审阅待进行。**
这不代表G6-content-pass、editor-approved或G7发布批准。学生PR #88继续Open/Draft，教师PR #6继续Open/Draft；不合并、不发布、不部署。

## 7. 下一角色、必读输入、仅允许完成的工作
**下一角色：07独立质量审稿人（G6）。**

必读：
1. `reviews/02-D-g5-check.md`；
2. `reviews/02-D-g5-assessment-contract-summary.md`；
3. `reviews/02-D-g5-public-review-brief.md`；
4. G3蓝图、G4正文、G2 claim ledger与来源索引；
5. 正式练习、自检卡、题目映射、节点与边数据；
6. 若获授权，读取Private教师PR #6中的评分合同和虚构回归样例。

仅允许：
- 独立复核金融事实、教学结构、中文表达、题目与节点/来源对齐、关键错误、评分门槛、图示语义和版权；
- 按G6_ACCEPTANCE_SCOPE.md给出五维评分、Critical/Major/Minor清单及冻结SHA；
- 若无法访问教师Private评分合同，明确披露未直接审阅；
- 不得将作者自查冒充独立审稿，不得修改稳定节点或正式题号，不得合并PR、发布Release或改变仓库可见性。
