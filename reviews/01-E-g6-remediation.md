# 01-E G6独立审查整改记录

- 日期：2026-10-27
- 关联：Issue #68；PR #69；分支 lesson/01-E
- 原审查：[G6独立内容审查](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/69#pullrequestreview-5655579827)
- 原始受审候选版本：PR head `7d6fb4affd34a4fb22631b3d04b27560e5531d85`
- 原始结果：90/100；Critical=0；Major=1；Minor=4；不记录 `G6-content-pass`。
- 四项Minor修订后的当前候选版本：PR head `c9ba1f24a20475b0b17c79f188cb37efab76aa41`。
  - 教材：`f98aa13643f900dfed93d855352048b5af628745`
  - SVG：`8c0e62efd954051e00fc07aa53df28aa5e04b22b`
  - 正式题面：`6d0f00c285218518474fcffee0dbd3b070ceee4c`
  - 自检卡：`bd2180c3ec42c03519b12da4bc40a9f68865e013`

## M1｜评分合同未能独立核验（仍为阻断项）

本地受控文件 `01-E-G5-teacher-key-private.md` 已存在，包含Q-01-E-01/02/03参考要点、100分评分合同、分项给分规则、关键错误门槛和反馈/重学策略。原审查上下文无法访问该文件，因此不能把“本地存在”视为“审稿人已核验”。

- 本地详细答案文件SHA-256：`4485a97e1c951af24905167e5f4054940ef3bd8f0f01a4cbc22bed71a66974f4`
- 已建立受控私有审稿副本：[rubrics/01-E.md](https://github.com/qiangzhuangmeili-ui/a-share-learning-instructor-vault/blob/review/01-E-rubric-g6-2026-10-27/rubrics/01-E.md)，blob SHA `2c86df5ef9db6eed44f602ad44abc91d4293c891`；[tests/01-E-rubric-regression.json](https://github.com/qiangzhuangmeili-ui/a-share-learning-instructor-vault/blob/review/01-E-rubric-g6-2026-10-27/tests/01-E-rubric-regression.json)，blob SHA `23b6df1ccce091943b486dd2d122df83a875db48`。
- 私有审稿副本与本地详细答案文件分别维护；学生仓库没有存入答案。私有rubric已明确映射三张学生卡的answer_ref到对应正式题目、节点和评分章节；审稿人仍须确认其对私有教师库有访问权限并实际读取文件。
- 文件必须存放于独立私有教师库或作为受控附件交给授权审稿人；不得复制到 `a-share-learning-textbook` 学生仓库、学生预览仓库、学生网页/PDF或PR评论正文。
- 后续动作：授权审稿人读取该文件并对照冻结的学生题面/卡片blob SHA，定向核验权重合计、部分分规则、关键错误与掌握门槛、答案与题面的一致性；不需要无故重做全文审查。

## Minor修订

- m1｜机构名称映射：学生正文首次定义处补充“中国证券登记结算有限责任公司（中国结算）”及官方公司概况链接。来源索引对官方概况页面的直接访问限制仍保留；核心职责仍以现行法律法规为准。
- m2｜箭头方向：交易所到登记结算处理的路径改为单向箭头；登记结算机构与结算参与人的关系仍按图示保持双向。
- m3｜基金角色：SVG中基金管理人与基金托管人拆分为独立框，分别标明管理基金财产与基金托管职责；替代文本同步更新。
- m4｜银行情境：正式测评明确题干没有确认指定存管银行是否对应周宁账户，要求学生用条件判断并指出信息不足，不得假定其必然直接参与本次买入。

## 验证状态

- [x] 学生教材/测评/SVG的四项Minor定向修订已写入候选分支。
- [x] 教师评分合同保持在独立本地文件，不写入学生仓库。
- [x] 完整评分合同及五个虚构评分回归案例已存入独立私有教师库，且学生仓库未包含答案。
- [x] 三个学生卡answer_ref已在私有rubric和回归测试中建立明确映射。
- [ ] 授权独立审稿人已确认可访问并实际读取私有评分合同。
- [ ] 独立审稿人已完成评分合同及受影响题目的定向复审。
- [ ] Critical=0、Major=0且最终分数≥90；目前不得标记G6通过。
- [ ] 项目负责人确认是否记录 `editor-approved`；G7仍未开始。
