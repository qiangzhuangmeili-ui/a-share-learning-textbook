# 02-A G5修订交接记录｜2026-11-19

- **本轮角色/任务：** 05练习与自检卡设计师；按独立审稿M1–M4修订正式题目、学生自检卡、题目映射、教师评分合同和虚构评分回归。
- **课程/稳定节点：** 02-A；K-02-A-01、K-02-A-02、K-02-A-03（未修改）。
- **仓库/分支/PR：** 学生仓库`qiangzhuangmeili-ui/a-share-learning-textbook`；`lesson/02-A`；Issue #77；G4 PR #78已合并；G5 PR #79保持Open / Draft。
- **教师库：** `qiangzhuangmeili-ui/a-share-learning-instructor-vault`，Private；教师答案与评分材料不得复制到学生仓库。
- **本轮依据：** 项目角色Prompt 05；学生教材与蓝图；G2 claim ledger；G4 source map；自检卡模板；项目内容标准与工作流程；独立审稿M1–M4意见。
- **学生仓库本轮修订文件：**
  1. `assessment/unit-02/02-A.md`，blob SHA `eadf0d9fbd395f25754a86c5802b3918f597de5f`。
  2. `cards/unit-02/02-A.json`，blob SHA `144e0215d8c0da4319e299cc4782226c154f997d`。
  3. `reviews/02-A-g5-item-map.csv`，blob SHA `1e4ca79529dbd4db284ae14f8b44f07c0edb6ec7`。
  4. `reviews/02-A-g5-check.md`，本轮修订自查。
  5. 本交接文件。
- **教师Private库本轮修订文件：**
  1. `rubrics/02-A.md`，blob SHA `0690f78ff8e5372c77f3a1c3533c0aeca69f51a2`。
  2. `tests/02-A-rubric-regression.json`，blob SHA `d29e5a8f7e980c0ece32ab6ed8a2657983266382`。
  3. `README.md`索引，blob SHA `c2ccd20fd9325061e9a57047e51a5456461b2a16`。
- **M1修订：** 原9份虚构答卷均逐项重新判分，每项有earned/max/rationale；新增7份边界答卷；4个组合profile验证32/40、31.5/40、总分达标但存在关键错误、40/40完整掌握。16个案例的评分轨迹、分项加总和expected_score静态一致。GitHub Actions的curriculum graph工作流虽为success，但执行步骤仅验证unit-01节点和边，不验证02-A测评/评分。
- **盲评限制：** 上述重评分由本轮作者完成，不能称为盲法独立评分。独立评估者必须重新逐项盲评，确认分值和理由。
- **M2修订：** Q3删除直接告诉学生两种错误结论的句子；新增要求学生独立说明股份有限公司股东对公司承担责任的基础规则，并写明适用主体、责任范围和责任对象；明确考查抽逃出资返还、第21条赔偿与第23条连带责任及其条件。
- **M3修订：** Q3映射增加`CL-02-A-03-003`及`CL-02-A-03-001/002/004/007/016`；关键错误列出未经核实的出资转回和第21/23条责任混同。
- **M4修订：** 六张卡增加pass_criteria、feedback_release_condition、common_errors；CARD-02-A-06增加K-02-A-01/02/03三条retry_links。字段定义不代表前端已强制执行反馈门控。
- **时间口径：** 正式题4+4+12=20分钟，计入课程60分钟的回顾与练习；自检卡合计28分钟，课后补充，不计入60分钟。
- **法律证据边界：** 本轮依照现有G2 claim ledger和G4 source map修订，没有修改法律主张台账或教材正文；第21/23/53/107条责任性质保留现有经核查边界。
- **未解决事项：** 独立盲法重评分、评分合同独立复核、前端反馈门控运行测试、真实学员试用均未完成；教师库协作者/第三方App/备份访问面仍未做全面安全审计。
- **当前门禁：** G5作者修订完成；PR #79仍Open / Draft；独立评分合同审查待进行；G6/G7未启动。
- **下一角色：** 07独立质量审稿人，在独立上下文读取冻结学生SHA、G2/G4证据映射、G5题目映射及Private教师评分合同；对16份答卷重新盲评，核查分项给分、边界profile、评分门槛、节点掌握规则和题目—证据—评分追踪。不得把教师答案复制到学生仓库；不得将作者复核冒充独立盲评。
