# 01-C｜G5学生版交付至后续独立审读：标准交接（2026-10-23）

## 1. 任务与状态
- 当前角色：`prompts/roles/05_ASSESSMENT_DESIGNER.md`；本阶段为G5题目与自检卡设计，下一角色`prompts/roles/07_INDEPENDENT_REVIEWER.md`（但教师端完整评分资料受控存储尚未完成，不能据此宣布G6已正式启动）。
- 课程：01-C《股票与债券的本质》；`K-01-C-01/02/03`和`Q-01-C-01/02/03`稳定不变；课程60分钟及正式题10分钟为未经真实学员计时的设计估计。
- GitHub：Private仓库`qiangzhuangmeili-ui/a-share-learning-textbook`；唯一Issue <https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/64>；唯一Draft PR <https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65>；工作分支`lesson/01-C`，base`main`。无新PR或合并。
- 用户评价：“大体通过，请进入下一环节”——记录为授权开展G5、认可G4方向，**不冒充独立G6评价、完整编辑批准或发行审批**。

## 2. 实际读取的依据
- `lessons/unit-01/01-C.md`（学生教材）、`blueprints/01-C-g3-alignment.md`（三目标/三Q/60分钟）、`reviews/01-C-g4-handoff.md`与`reviews/01-C-g4-draft-check.md`、`sources/claim-ledgers/01-C.csv`、`curriculum/nodes-01.csv`。
- `docs/CONTENT_STANDARD.md` V0.6、`docs/PROJECT_WORKFLOW.md` V0.5、`docs/G6_ACCEPTANCE_SCOPE.md` V0.2、`assessment/README.md`、`cards/unit-01/README.md`、`cards/unit-01/01-A.sample.json`，参考`finished-lessons/01-B/课后练习.md`。
- 源自G2的事实边界沿用原台账：2023公司法公司/股权与债务、2006企业破产法109/110/113/132和证监会第222号令选段，不主动新增2026政策事实；2026年破产法修订草案的动态保留出版前重核。

## 3. G5实际GitHub文件/提交（按实际执行）
1. `assessment/unit-01/01-C.md`：3道新的独立开放题，`Q-01-C-01/02/03`，合同付款/价差、股份权利及两级破产债权情境均和G4原始完整示例区分；初建commit `03d5cebbb2665941fbc1cba19c674d87637889dd`，追加3个HTML隐藏稳定Q锚点commit `ef77bc6c5dd3210787c07814e79058824665f0d1`。
2. `cards/unit-01/01-C.json`：6张无答案卡；初建commit `df403b776651181927571e0045d4bdf947409f59`，增强单卡返回对应题号的链接commit `cc1a59c05abd2be4c2e17f905a0a0fb49ea92b3d`。
3. `lessons/unit-01/01-C.md`：说明随文练习不等于正式考核，添加[正式题链接](../../assessment/unit-01/01-C.md)和“六维表边学边填”提示；commit `46dd8072d50ac98880e5b0ec04f527623d7b999e`。
4. `blueprints/01-C-g3-alignment.md`：微调最后10分钟学习安排，不重新要求从空白制作整张表；commit `e2486dd56a80d7b04edc8dbd650dfd08141984f5`，课程核心目标与节点无变更。
5. `reviews/01-C-g5-assessment-audit.md`：真正远端G5核验、题号和技能证据映射、私有答案存储阻断清单；commit `f5c8b5b850bd27db50a892a359616c064222e219`。
6. `docs/WORK_QUEUE.md`：记录学生测评已经提交与下一步受控评分资料/独立G6任务；commit `0e14a593309aaa59d4b35f4ba21c483f9099d215`。
7. 本`reviews/01-C-g5-handoff.md`：最终commit以实际远端返回为准。

## 4. 真实验证与候选SHA
- **学生实质内容候选冻结commit**：`cc1a59c05abd2be4c2e17f905a0a0fb49ea92b3d`。该点已经包含三题、六卡、G4教材正式练习链接和G3时间说明；之后只提交审查记录、工作队列与交接，不改变学生内容。冻结仅为后续差异审查对象，不是G6批准。
- GitHub再次读取的blob SHA：正式题 `b8de7c000097e0c7f75b1054c37ead83b5e719b6`，自检卡 `41b2927e10f44d9b06c85f29c30ea9eb63c156fc`，教材 `a48322476cded9961922f42ba647773eff09f4e2`。
- 远端JS核验：3个正式Q锚点各唯一，6张卡ID唯一且三节点均各对应2张；recall/compare/apply/connect四类均覆盖；题卡Q锚点与返回教材的K锚点均存在；JSON经`JSON.parse`验证。
- 学生版新增3家虚构公司和数值均未与G4示范重复；没有在题面、知识卡里印出解题最终金额、排列或六维表填写结果；没有创建学员成绩与掌握度假数据。
- `answer_ref:null`、`rubric_ref:null`、`mastery_auto_award:false`对六卡均成立；学生正文与JSON中无内部claim/source ID、PR/Issue或“正确答案是”字段。**代码结构和内容静态扫描不能代替独立审稿人的通篇答案泄漏语义审查**。
- 本轮没有执行GitHub Actions/Python CI、真实浏览器或真实学员计时。未执行G6独立审读/评分。

## 5. 阻断问题和后续权限限制
- **教师完整答案及评分rubric：未生成、未存放**。尚未获得用户指定且授权的独立受控目的地，不能把受控资料写进本Private教材仓库任一分支、PR评论、隐藏目录或者Git历史；不能凭“本仓库是Private”就当成满足答案隔离。必须由授权负责方在**独立环境**建立保存与审查流程，然后记录验收结果（只写存放**状态或受控引用**，不泄露内容）。
- 具该条件后由**真正独立于G1—G5作者上下文**的审稿人或独立AI上下文按照`docs/G6_ACCEPTANCE_SCOPE.md`进行五维20/30/20/20/10评分，注明身份/范围/内容候选SHA、Critical/Major/Minor。独立AI不冒称持证专家。不能在同一写作上下文里给自己虚构G6分数。
- 若在G6前改动法律陈述、评分能力或题目金额，应重新固定候选SHA并做定向检查；排版Minor做diff检查即可。
- 2026企业破产法时效需在G7正式发布前重新核法；G7还须独立确认授权、动态现行性、全部学生链接、原图与PDF/HTML构建和答案历史安全。未经负责人批准，不合并、不发布、不切Public。

**交接结论：`G5-student-pack-frozen / student-side self-check-PASS / teacher-private-key-and-full-rubric-NOT DELIVERED / independent-G6-PENDING`。** 请不要把“已有学生题”和“完整可评分的教师测评方案”混淆。
