# 01-E G6独立审查整改记录

- 日期：2026-10-27
- 关联：Issue #68；PR #69；分支 lesson/01-E
- 原审查：[G6独立内容审查](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/69#pullrequestreview-5655579827)
- 原始受审候选版本：PR head `7d6fb4affd34a4fb22631b3d04b27560e5531d85`
- 原始结果：90/100；Critical=0；Major=1；Minor=4；不记录 `G6-content-pass`。
- 四项Minor修订后的学生内容候选提交：`c9ba1f24a20475b0b17c79f188cb37efab76aa41`。这是冻结学生内容版本的提交，不应再标记为当前PR head。后续提交 `8ef21c05bd3fc157163df414406af019e99c5078` 只更新审查、交接与整改文档，没有改变以下四个学生内容blob。
  - 教材：`f98aa13643f900dfed93d855352048b5af628745`
  - SVG：`8c0e62efd954051e00fc07aa53df28aa5e04b22b`
  - 正式题面：`6d0f00c285218518474fcffee0dbd3b070ceee4c`
  - 自检卡：`bd2180c3ec42c03519b12da4bc40a9f68865e013`

## M1｜评分合同独立核验（历史阻断项；不再是当前阻断项）

本地受控文件 `01-E-G5-teacher-key-private.md` 已存在，包含Q-01-E-01/02/03参考要点、100分评分合同、分项给分规则、关键错误门槛和反馈/重学策略。早期审稿上下文无法访问该文件，因此当时不能把“本地存在”视为“审稿人已核验”。根据本轮最新独立复审反馈，M1已不再列为当前阻断项；以下保留历史交付轨迹，不应覆盖最新复审结论。

- 本地详细答案文件SHA-256：`4485a97e1c951af24905167e5f4054940ef3bd8f0f01a4cbc22bed71a66974f4`
- 已建立受控私有审稿副本：[rubrics/01-E.md](https://github.com/qiangzhuangmeili-ui/a-share-learning-instructor-vault/blob/review/01-E-rubric-g6-2026-10-27/rubrics/01-E.md)，blob SHA `2c86df5ef9db6eed44f602ad44abc91d4293c891`；[tests/01-E-rubric-regression.json](https://github.com/qiangzhuangmeili-ui/a-share-learning-instructor-vault/blob/review/01-E-rubric-g6-2026-10-27/tests/01-E-rubric-regression.json)，blob SHA `23b6df1ccce091943b486dd2d122df83a875db48`。
- 私有审稿副本与本地详细答案文件分别维护；学生仓库没有存入答案。私有rubric已明确映射三张学生卡的answer_ref到对应正式题目、节点和评分章节。根据最新独立复审报告，评分合同核验不再是当前阻断项。
- 文件必须存放于独立私有教师库或作为受控附件交给授权审稿人；不得复制到 `a-share-learning-textbook` 学生仓库、学生预览仓库、学生网页/PDF或PR评论正文。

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
- [x] 授权独立审稿人已确认可访问并实际读取私有评分合同（按最新独立复审结论记录）。
- [x] 独立审稿人已完成评分合同及受影响题目的定向复审（按最新独立复审结论记录）。
- [x] Critical=0、Major=0且最终分数≥90；独立复审确认满足，已在PR #69审查评论记录 `G6-content-pass`（2026-10-27）。
- [ ] 项目负责人确认是否记录 `editor-approved`；G7仍未开始。


## M2｜E02回归案例语义矛盾（已修订并经独立复核关闭）

- 最新独立复审指出：原 `E02-high-score-institution-confusion` 的作答摘要只说“改写段落完整，但仍明确称两者是同一机构”，未说明关键错误陈述位于答卷的另一个部分，因此无法支持 `accurate_rewrite=7/7` 的评分理由。
- 已仅修改独立私有教师库中的 `tests/01-E-rubric-regression.json`；没有修改学生题面、学生教材、卡片或私有评分合同。
- 新版回归文件blob SHA：`1dc35c6172285ffd8a9f93f920b348d0dd2d737a`。私有rubric保持不变，blob SHA仍为 `2c86df5ef9db6eed44f602ad44abc91d4293c891`。
- E02作答摘要现明确区分：专门的“准确改写”部分正确写出两类机构不是同一机构、职责不同且不能互相替代，故该分项可得7/7；但答卷前面的结论句仍保留相反的旧表述，因此仍触发 `KE-01-E-02-EXCHANGE-CSRC-SAME`。分项 `5+11+7=23/25`，达到数值门槛，但 `K-01-E-02` 仍为不掌握。
- 回归核验：五个案例的分项和预期总分一致；含关键错误的案例均预期为不掌握；E02仍保持“高分但关键错误阻止掌握”的核心测试目的。其余四个案例未改动。
- 版本识别：四个学生内容文件仍以本记录顶部列出的blob SHA识别。候选提交 `c9ba1f24...` 冻结了学生内容；提交 `8ef21c05...` 是后续文档更新，不改变内容blob。当前PR head可能因本次审计记录更新而继续前进，不能用PR head代替学生内容blob SHA。
- 状态：M2修订已由独立复审确认；Critical=0、Major=0，沿用完整初审90/100，已记录 `G6-content-pass`。项目负责人仍需单独决定 `editor-approved`；G7仍未开始。
