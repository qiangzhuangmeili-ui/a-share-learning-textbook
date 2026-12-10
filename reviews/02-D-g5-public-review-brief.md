# 02-D G6独立AI审稿任务单

> 本任务单供未参与02-D教材撰写与G5题目设计的独立AI审稿上下文使用。请先实际打开并读取所列文件；无法访问的文件必须明确列出，不得声称已审阅。

## 审稿入口
- 主PR：[02-D主PR #88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)
- 仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`
- 分支：`lesson/02-D`
- 课程：02-D《股价变化与价格收益》
- 关卡：G6独立内容审稿。

主教材仓库当前Public是项目负责人授权的临时状态，供外部AI审稿人读取教材、来源与学生测评材料。当前Public不代表正式发行、G6通过或负责人批准。教师答案和评分密钥保存在独立Private教师仓库。

## 必须实际读取的文件

1. `README.md`
2. `PROJECT_PLAN.md`
3. `docs/CONTENT_STANDARD.md`
4. `docs/CHINESE_STUDENT_STYLE.md`
5. `docs/SOURCE_POLICY.md`
6. `docs/G6_ACCEPTANCE_SCOPE.md`
7. `docs/GRAPH_SPEC.md`
8. `prompts/roles/07_INDEPENDENT_REVIEWER.md`
9. `blueprints/02-D-g3.md`
10. `lessons/unit-02/02-D.md`
11. `figures/unit-02/02-D-price-change-framework.svg`
12. `assessment/unit-02/02-D.md`
13. `cards/unit-02/02-D.json`
14. `reviews/02-D-g5-item-map.csv`
15. `reviews/02-D-g5-assessment-contract-summary.md`
16. `sources/sources.csv`
17. `sources/claim-ledgers/02-D.csv`
18. `curriculum/nodes-02.csv`
19. `curriculum/edges-02.csv`（若存在，请核对三个D节点相关边；若不存在，应说明实际发现的边文件路径）
20. `reviews/02-D-g4-check.md`
21. `reviews/02-D-g4-handoff.md`
22. `reviews/02-D-g5-check.md`

如获授权可访问Private教师仓库，请读取 `rubrics/02-D.md` 与 `tests/02-D-rubric-regression.json`。若无法访问，必须写明“教师私有评分细目未直接审阅”，不能猜测答案或评分细节。

## 审稿任务

严格按照 `docs/G6_ACCEPTANCE_SCOPE.md` 的五项权重审查，总分100：

- 金融知识准确性与来源：20分；
- 教学结构与知识完整性：30分；
- 中文可读性与零基础适配：20分；
- 练习、验收及知识图谱：20分；
- 静态图示、资料与版权：10分。

重点检查：
- 关键公式、价格变动方向、初始价格分母、观察报价/实际成交价边界；
- 价格收益与含股息总回报、费用税费及公司行动的范围边界；
- 公司、行业/宏观、供求和投资者预期等多因素解释是否严格保留“可能”边界；
- 三个节点、三个正式题、六张卡片、题目映射和评分技能是否逐一对齐；
- 题目是否有歧义、答案是否泄漏、关键错误与节点掌握门槛是否合理；
- 所有来源ID/claim ID是否真实存在且支持对应题目；排除项是否被误用；
- 图示箭头是否仅表示可能相关/影响，文字替代是否完整；
- `requires`关系是否存在自指或成环。

## 严格边界

- 你是独立AI内容审读，不得自称持证金融/法律专家或真人审稿人。
- 不得因缺少真实学员试学、真实计时、手机真机或读屏器实测而阻断G6；这些属于后续使用场景验证。
- 不配置、不运行GitHub Actions/CI、单元测试、集成测试或其他GitHub自动化程序测试；它们不是本项目G6/G7门槛。
- 不要因Minor重新启动整轮审稿。总分≥90、Critical=0、Major=0时，记录 `G6-content-pass` 并停止本轮常规审稿；Minor单列为非阻断待办。
- 新发现的重大事实、法律适用、关键证据、学习目标或评分技能问题，只对受影响部分定向复审。
- 不要合并PR、不要发布Release、不要改仓库可见性。
- 不要把教师答案复制到学生仓库、公开评论、学生卡片或发布文件。

## 输出要求

请提交独立审稿报告，至少包括：
1. 实际读取的文件、分支和冻结SHA；
2. 五维分项分数及总分；
3. Critical / Major / Minor问题清单，每项包含具体文件/段落、证据和修复建议；
4. 未能核实的主张及所需证据；
5. 节点—教材—练习—卡片—评分技能对齐结果；
6. 图谱环检测结果（注明实际检查的文件/边）；
7. 答案泄露及版权检查结果；
8. 是否满足G6-content-pass及理由；
9. 明确说明教师私有评分细目是否直接审阅；
10. 身份标记：`independent-AI-review`。

审稿报告写入 `reviews/02-D-g6-independent-review.md`，或在PR #88提交等价审稿记录。未经负责人确认，不得把G6-content-pass自动升级为editor-approved。
