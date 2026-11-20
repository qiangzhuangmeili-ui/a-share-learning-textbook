# 02-A G5修订交接记录｜2026-11-19

- **本轮角色/任务：** 05练习与自检卡设计师；按独立审稿M1–M4修订正式题目、学生自检卡、题目映射、教师评分合同和虚构评分回归。
- **课程/稳定节点：** 02-A；K-02-A-01、K-02-A-02、K-02-A-03（未修改）。
- **仓库/分支/PR：** 学生仓库`qiangzhuangmeili-ui/a-share-learning-textbook`；`lesson/02-A`；Issue #77；G4 PR #78已合并；G5 PR #79保持Open / Draft。
- **教师库：** `qiangzhuangmeili-ui/a-share-learning-instructor-vault`，Private；教师答案与评分材料不得复制到学生仓库。
- **本轮依据：** 项目角色Prompt 05；学生教材与蓝图；G2 claim ledger；G4 source map；自检卡模板；项目内容标准与工作流程；独立审稿M1–M4意见。
- **学生仓库本轮修订文件：**
  1. `assessment/unit-02/02-A.md`，blob SHA `eadf0d9fbd395f25754a86c5802b3918f597de5f`。
  2. `cards/unit-02/02-A.json`，blob SHA `144e0215d8c0da4319e299cc4782226c154f997d`。
  3. `reviews/02-A-g5-item-map.csv`，blob SHA `d0e56204d43c9bc763d0438f06261158656b45fb`。
  4. `reviews/02-A-g5-check.md`，本轮修订自查。
  5. 本交接文件。
- **教师Private库本轮修订文件：**
  1. `rubrics/02-A.md`，blob SHA `1f72339eb23aff17657b0eee8dea0e0ca79f13fe`。
  2. `tests/02-A-rubric-regression.json`，blob SHA `b77157df870e2851e46a6a94988c7dd8673d62d5`。
  3. `README.md`索引，blob SHA `c2ccd20fd9325061e9a57047e51a5456461b2a16`。
- **M1修订：** 原9份虚构答卷均逐项重新判分，每项有earned/max/rationale；新增10份边界答卷；4个组合profile验证32/40、31.5/40、总分达标但存在关键错误、40/40完整掌握。19个案例的评分轨迹、分项加总和expected_score静态一致。GitHub Actions的curriculum graph工作流虽为success，但执行步骤仅验证unit-01节点和边，不验证02-A测评/评分。
- **盲评限制：** 上述重评分由本轮作者完成，不能称为盲法独立评分。独立评估者必须重新逐项盲评，确认分值和理由。
- **M2修订：** Q3删除直接告诉学生两种错误结论的句子；新增要求学生独立说明股份有限公司股东对公司承担责任的基础规则，并写明适用主体、责任范围和责任对象；明确考查抽逃出资返还、第21条赔偿与第23条连带责任及其条件。
- **M3修订：** Q3映射增加`CL-02-A-03-003`及`CL-02-A-03-001/002/004/007/016`；关键错误列出未经核实的出资转回和第21/23条责任混同。
- **M4修订：** 六张卡增加pass_criteria、feedback_release_condition、common_errors；CARD-02-A-06增加K-02-A-01/02/03三条retry_links。字段定义不代表前端已强制执行反馈门控。
- **时间口径：** 正式题4+4+12=20分钟，计入课程60分钟的回顾与练习；自检卡合计28分钟，课后补充，不计入60分钟。
- **法律证据边界：** 本轮依照现有G2 claim ledger和G4 source map修订，没有修改法律主张台账或教材正文；第21/23/53/107条责任性质保留现有经核查边界。
- **未解决事项：** 独立盲法重评分、评分合同独立复核、前端反馈门控运行测试、真实学员试用均未完成；教师库协作者/第三方App/备份访问面仍未做全面安全审计。
- **当前门禁：** G5作者修订完成；PR #79仍Open / Draft；独立评分合同审查待进行；G6/G7未启动。
- **下一角色：** 07独立质量审稿人，在独立上下文读取冻结学生SHA、G2/G4证据映射、G5题目映射及Private教师评分合同；对16份答卷重新盲评，核查分项给分、边界profile、评分门槛、节点掌握规则和题目—证据—评分追踪。不得把教师答案复制到学生仓库；不得将作者复核冒充独立盲评。


## 2026-11-20 G5评分修订v3交接补充

- **M1 Q1资产错误：** `A02-Q1-asset-ownership-error`的A1=0.5/2，总分=4.5/10。给分严格依据“只说公司有设备而未说明归属，第一项最多0.5；直接共有主张使财产分离项为0”。
- **M1 Q3计算：** 四份指定虚构答卷已补显式算式：`A02-Q3-price-as-liability`、`A02-Q3-limited-liability-only`、`A02-Q3-article21-23-conflation`、`A02-Q3-threshold-16`。其C3满分现在有可见计算证据；各自其他错误保持不变。
- **组合profile：** 原4个profile均重新计算；新增`PROFILE-02-A-AGGREGATE-PASS-Q3-BELOW-MIN`，总分35.5但Q3=15.5，故总体不通过，验证32分线不能补偿分题最低线。
- **Q1 A3：** `A02-Q1-threshold-8`的理由已修正，答卷确实写出乙持有公司债券并依据条款享有债权请求。
- **32分规则：** 8+8+16=32；总分≥32且每道题最低线都达到、无未纠正关键错误才通过。题间不得补偿。
- **K03 C5：** 新增C5=2/2掌握要求。32分边界答卷Q3=16，但C5=1/2，因此K03不掌握；C4、C6、C7及C7子项达到其余门槛，便于隔离验证C5条件。
- **三个新增关键错误答卷：** `A02-Q1-bondholder-as-shareholder`覆盖`KE-A1-BONDHOLDER-SHAREHOLDER`；`A02-Q2-rights-proportion`覆盖`KE-A2-RIGHTS-PROPORTION`；`A02-Q3-ratio-as-asset`覆盖`KE-A3-RATIO-ASSET`。第三项已加入K03阻断门槛。
- **C7c边界：** `A02-Q3-article21-23-conflation`中，识别滥用股东权利及损害事实得0.5；将第21条责任误写为公司全部债务连带责任，责任类型子项得0，并触发`KE-A3-ART21-23-CONFLATION`。
- **当前教师材料：** 评分合同v3 SHA `1f72339eb23aff17657b0eee8dea0e0ca79f13fe`；回归文件19份答卷/5个profile SHA `b77157df870e2851e46a6a94988c7dd8673d62d5`。学生映射SHA `d0e56204d43c9bc763d0438f06261158656b45fb`。
- **限制：** 本轮所有新评分和组合计算均由作者执行。独立盲评、真实学员校准、前端行为测试及教师库权限安全审计仍未完成；不得标记`rubric-independently-reviewed`或声称G6通过。
