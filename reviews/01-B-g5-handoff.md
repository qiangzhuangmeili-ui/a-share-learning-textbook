# 01-B G5→G6 交接单（2026-10-21）

- **对话角色/本次任务**：05测评及自检卡设计师。对用户原则认可的G4中文阅读教材V0.1进行三个稳定知识节点的独立正式题与七张自检卡设计；制定必须有真实答题证据的掌握规则；完整参考答案仅存独立私有教师库。
- **日期/课号/节点ID**：2026-10-21；`01-B`；`K-01-B-01`、`K-01-B-02`、`K-01-B-03`；三正式题`Q-01-B-01`/`02`/`03`，补充综合题`Q-01-B-X01`。
- **仓库/分支/关联Issue或PR**：私有编纂仓库`qiangzhuangmeili-ui/a-share-learning-textbook`；G5 Issue #48 `https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/48`；学生题工作分支`assessment/01-B-g5-student-cards`基于 G4 PR #47 head `5ca0f55c98dc98b8fef7a6d243e9983525478841`。G0/G1/G2/G3/G4对应PR #39/#41/#43/#45/#47均未合并。另一个受控私有库`qiangzhuangmeili-ui/a-share-learning-instructor-vault`：`instructor/01-B-g5-rubric`，Private **Draft PR #1**：`https://github.com/qiangzhuangmeili-ui/a-share-learning-instructor-vault/pull/1`；任何答案只停留在那里，未经批准不合并或发布。
- **实际已读取文件及SHA**：`prompts/roles/05_ASSESSMENT_DESIGNER.md` blob `8d94873c4b7040c5137bac1cccdf87d7f8cff3b1`；`cards/unit-01/01-A.json` blob `a30128ebf927d229dfa2c005497f573b1e33f3b6`；`assessment/unit-01/01-A.md` blob `d252eb5b29a6d23d3fdb76e465e146c668ace0aa`；`reviews/01-A-assessment-review.md` blob `1722f162579251d8eb95480d28736cfd6a00705d`；`lessons/unit-01/01-B.md`（基准G4教材；具体blob在G4交接中）；`blueprints/01-B-alignment.csv`；`reviews/01-B-g4-preflight.md`；`docs/STUDENT_EXPORT_POLICY.md`；`reviews/01-A-grading-contract.json`；`scripts/validate_assessment.py`、`scripts/validate_mastery_gates.py`；`.github/workflows/validate-curriculum.yml`；`schemas/progress.schema.json`。私有教师库`README.md`、`rubrics/01-A.md`只读结构和标题；不可将其答案复制到编纂库。未取得的SHA不编造。
- **本次实际创建与修改文件（编纂库）**：
  1. `cards/unit-01/01-B.json`：7卡/三个节点2+2+3，题型recall、compare、apply、connect；commit `008b353ff560e96c8ad257be000362037edd7ea4`。
  2. `assessment/unit-01/01-B.md`：3正式新情境独立题与X01课外综合题，10分钟+课外另计；commit `ce58c7be96271d500e66abb559b1c13a8bdcc3cb`。
  3. `reviews/01-B-grading-contract.json`：4分制、≥3分＋必备技能全部出现＋零严重概念错误，安全可机器解析，**无正确答案**；commit `8326e15e77589de2866add0dc9822aca23d47d66`。
  4. `reviews/01-B-mastery-regression.json`：18套纯合成能力分值与标注（6个预期pass、12个fail），未含学生信息；commit `29cf39f93c91f18cade19023b4aec175e8e3bf11`。
  5. `scripts/validate_01_b_assessment.py`：课程节点关联、七卡、题号、禁止教师答案、合成评分边界检查；commit `6c7ab6ba60071bd469dd9b92fcda3f2d4c5186cb`。**不会读取教师答案、评估自然语言答卷或验证真实试学成绩。**
  6. `reviews/01-B-assessment-review.md`：教学行为—独立题—教师隔离—错因分类与G6待办；commit `5258e4a5d935af9ef13cf8d2fe85ae893dc89105`。
  7. `.github/workflows/validate-curriculum.yml`：增加01-B评分结构CI步骤，保持原01-A结构与安全工作流；commit `bc452dc6b066ad348728a4025a23b1a8a3e5955e`。
  8. `reviews/01-B-g5-handoff.md`：本交接文件，GitHub commit SHA待实际返回。
- **独立受控教师答案的实际提交**：Private仓库新增`rubrics/01-B.md`（Q三题、X01、七卡完整答案与分层评分说明）commit `fd63076960a0899356a6876b472d888a97d0a936`，private Draft PR #1已实际建立。教师库`rubrics`内容**不可**复制进原编纂Git文件历史、学生题卡或公开HTML/PDF。该私有库已实际通过GitHub确认`visibility=private`，拥有当前账号读写权限。原编纂库旧历史仍含01-A教师答案，必须永久保持Private，不可直接public。
- **工具执行结果**：上面7份编纂文件及教师库答案文件的GitHub创建/更新均由工具返回commit SHA。本交接文件创建、学生题Draft PR、最后远端回读与Actions CI状态，需在此文件提交后再次核对并追加GitHub Issue评论；**不得提前写“测试通过”。**
- **已证实事实及来源编号**：G2 `C-01-B-001–006`银行两合同与一般货币机制边界；`C-01-B-008–014`融资分类和证券发行服务；`C-01-B-015–021/023–024`三种融资权利/偿还义务/发行资格范围。G2的`C-01-B-007/022/025/026/027/028`为已阻断反例，不能作为正确结论。2012证监会文章限概念历史说明，2023第205号令只适用沪深交易所IPO发行注册，第222号令2023版第80条废止2021第180号令，不保证收益；本轮未重新全面审核2026后续配套细则。
- **未核问题/假设/阻断错误**：G4用户认可仅为**初稿原则通过**，G0–G4均未正式合并、G6/G7未启动批准；真实零基础中文学员10分钟答题计时未知（特别是Q3表格的实际耗时），严谨事实与法域、教材图示与无障碍、题干歧义、合成成绩边界仍需非作者审阅；线上提示在首次回答后展示只是JSON策略，没有实际网页UI验证；任何读取学生真实答案的后端鉴权尚未建成；私有库不代表已获许可向学生提供答案。
- **校验命令及结果**：本轮新加`python scripts/validate_01_b_assessment.py`至`.github/workflows/validate-curriculum.yml`。它针对三节点7张卡+三正式题+18套合成评分案例建立静态断言，同时检查编纂工作树不存在本课教师答案。**运行结果要从新学生题PR head上的实际GitHub Actions回读**；该脚本无法判别自然语言回答正确程度。
- **任务门禁**：G5学生活动及独立教师量规已经编制成**两库待审草稿**；不把文件写入等同出版审定，不自动合并、不公开、不给用户伪造`mastered`。
- **下一角色、必读输入与仅允许工作**：建议先由G5编辑进行基本审阅，再交07独立审稿角色，必读`prompts/roles/07_INDEPENDENT_REVIEWER.md`、`lessons/unit-01/01-B.md`、`cards/unit-01/01-B.json`、`assessment/unit-01/01-B.md`、`reviews/01-B-grading-contract.json`、`reviews/01-B-mastery-regression.json`、`reviews/01-B-assessment-review.md`、`sources/claim-ledgers/01-B.csv`、`reviews/01-B-g4-preflight.md`与G3图谱。只对已有事实/中文/测试/答案隔离做真实独立检查并开整改Issue；如需阅卷参考必须由获授权者在独立Private Vault审查。至少完成独立中文、金融来源与真实试学/可访问性/版权要件后才可评≥90及G7。


## 最终GitHub追加核查（2026-10-21）

- 实际学生题**Draft PR #49** `https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/49`，首次head `cbd4fce174161fc053da97519e37af176efc4ee7`；base `draft/01-B-reader-textbook`，8个文件；最终head已包含题号全角括号兼容小修commit `18861c1d17b68e86921b64df85255e04932c8ca9`，后续文档更新以实际GitHub PR最新head为准。
- 本轮自动验证异常：Actions run `39529276683` failure，最新run `39529458725` failure，并重试同run attempt2仍failure。GitHub jobs显示 `steps=[]` 且 `runner_name=""`，未进入任何Python测试步骤，job log不可获得（BlobNotFound），**根因未定**；不得对外标注CI通过。
- 替代检查：通过GitHub实时读取7个核心学生/规则文件，独立JS遍历校验7张卡、3个知识点、3正式题、4类卡片及锚点，合成测试18例结果**6通过/12阻断、0结构违例**。这并不能替代缺失的真实GitHub Actions Python执行或授权人员的自然语言答卷评判。
- 教师Vault `rubrics/01-B.md`在独立Private仓库的Draft PR #1，已再次核查学生编纂和教师库二者 `visibility=private`；两库均未合并。
- **交接阻断**：后续AI审稿必须先排查CI未运行问题，真实运行新增Python验证，再检查金融与中文内容、用户试答耗时和评分公平；不能把上游G4初稿原则认可等同G6或G7通过。
