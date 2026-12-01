# 02-C G6独立AI审稿任务单

> 本任务单用于未参与本课撰稿与精修的独立AI审稿上下文。请先实际打开并读取所列文件；不能访问的文件必须明确列出，不得声称已审阅。

## 审稿入口
- 主PR：[02-C主PR #86](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/86)
- 仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`
- 分支：`lesson/02-C`
- 课程：02-C《公司赚了钱，为什么不一定分红》
- 关卡：G6独立内容审稿。

本仓库当前Public是项目负责人明确授权的临时状态，目的是让外部AI审稿人访问教材及学生测评材料。整本教材完成后由负责人改回Private。当前Public状态不代表正式公开发行、G6通过或负责人批准。

## 必须实际读取的文件
1. `README.md`
2. `PROJECT_PLAN.md`
3. `docs/CONTENT_STANDARD.md`
4. `docs/SOURCE_POLICY.md`
5. `docs/G6_ACCEPTANCE_SCOPE.md`
6. `prompts/roles/07_INDEPENDENT_REVIEWER.md`
7. `blueprints/02-C-g3.md`
8. `lessons/unit-02/02-C.md`
9. `figures/unit-02/02-C-profit-cash-dividend.svg`
10. `assessment/unit-02/02-C.md`
11. `cards/unit-02/02-C.json`
12. `sources/sources.csv)
13. `sources/claim-ledgers/02-C.csv)
14. `curriculum/nodes-02.csv)
15. 本目录下的 `02-C-g5-assessment-contract-summary.md)。

若`curriculum/edges-02.csv`存在，也请检查K-02-C-01/02/03涉及的requires/related边；若该路径不存在，应说明实际发现的边文件路径，不得虚构。

## 审稿任务
按`docs/G6_ACCEPTANCE_SCOPE.md`的五项权重审查，总分100：
- 金融知识准确性与来源：20分；
- 教学结构与知识完整性：30分；
- 中文可读性与零基础适配：20分；
- 练习、验收及知识图谱：20分；
- 静态图示、资料与版权：10分。

逐条核验重要金融与法律主张的原始证据、法域、现行效力和适用范围；检查三个知识节点、教材锚点、三道正式练习与六张卡片的对应关系；检查题目歧义、答案泄露、关键错误覆盖、图示箭头语义和文字替代；检查requires边是否成环。

## 严格边界
- 你是独立AI内容审读，不得自称持证金融/法律专家或真人审稿人。
- 本课教师完整答案与逐项评分rubric位于独立Private教师仓库。你无法访问时，必须写明“教师私有评分细目未直接审阅”；不得猜测或声称已审阅。
- 不要求CI、GitHub Actions、单元测试、集成测试或其他程序测试。
- 不要求真人学员试学、真实作答计时、手机真机或读屏器实测；这些是后续专项验证，不作为G6硬门槛。
- 不要因Minor重新启动整轮审稿。总分≥90、Critical=0、Major=0时，记录`G6-content-pass`并停止本轮常规审稿；Minor单独列为非阻断待办。
- 事实、法律适用、关键来源、学习目标、测评技能或评分合同发生实质变化时，只对受影响部分定向复审。
- 不要合并PR、不要发布Release、不要改仓库可见性。

## 输出要求
请提交一份独立审稿报告，至少包括：
1. 实际读取的文件、分支和冻结SHA；
2. 五维分项分数及总分；
3. Critical / Major / Minor问题清单，每项包含具体文件/段落、证据和修复建议；
4. 未能核实的主张及所需证据；
5. 节点—教材—练习—卡片对齐结果；
6. 图谱环检测结果（注明实际检查的文件/边）；
7. 答案泄露及版权检查结果；
8. 是否满足G6-content-pass及理由；
9. 明确说明教师私有评分细目是否直接审阅；
10. 你的身份标记：`independent-AI-review`。

审稿报告建议写入`reviews/02-C-g6-independent-review.md`，或在PR #86提交等价审稿记录。未经负责人确认，不得把G6-content-pass自动升级为editor-approved。
