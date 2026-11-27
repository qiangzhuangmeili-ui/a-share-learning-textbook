# 02-B G4作者自查记录｜2026-11-26

- 角色：04_TEXTBOOK_AUTHOR
- 课程/节点：02-B｜K-02-B-01/02/03
- 题号：Q-02-B-01/02/03（保持稳定，不在学生正文显示机器ID）
- 仓库/分支/Issue/PR：`qiangzhuangmeili-ui/a-share-learning-textbook`｜`lesson/02-B`｜Issue #81｜PR #82（Open/Draft）。
- G3：课程负责人于2026-11-26批准，见`reviews/02-B-g3-signoff-20261126.md`。
- 交付：`lessons/unit-02/02-B.md`（2026-11-27采用用户提供的Gemini编辑稿，当前SHA `21518bfa896a04f8314277c9921f55df223260a0`）及`figures/unit-02/02-B-shareholder-rights.svg`（SHA `2267546d4a349f3322cee77e21db6eea0edda160`，本次未修改）。
- 本记录是作者自查，不是G6独立审稿，不是持证法律专业人士意见，也不是真实学员试学结果。

## 1. 本轮实际读取输入

- `README.md`（main，SHA `c969ea013f53b5b8740a4d89c6a678c09211c7c4`）
- `PROJECT_PLAN.md`（main，SHA `8877f16243e9e34e26df0918132cc415778d286c`）
- `docs/CONTENT_STANDARD.md`（main，SHA `3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f`）
- `docs/SOURCE_POLICY.md`（main，SHA `4fed7b2841fe9034f953b455667c0907a05509ea`）
- `docs/G6_ACCEPTANCE_SCOPE.md`（main，SHA `d47e630bdd7f494c7e01d0a00a41ccd89732dffb`）
- `docs/GRAPH_SPEC.md`（main，SHA `c17d171a8267b0cb8a7a95bba0859608d102dfad`）
- `curriculum/lesson-map-02-10.csv`（curriculum/phase-01-architecture，SHA `53c58bc13dc0ecb341e12284dba7a717bd7b79a7`）
- `prompts/roles/04_TEXTBOOK_AUTHOR.md`（main，SHA `d520211695a66314f4b95b3ca4d741d9807c01b1`）
- `prompts/roles/05_ASSESSMENT_DESIGNER.md`（main，SHA `8d94873c4b7040c5137bac1cccdf87d7f8cff3b1`）
- `templates/HANDOFF.md`（main，SHA `caaea651fb131f9c02a5214b39abdaa017573b88`）
- `blueprints/02-B-g0.md`（lesson/02-B，SHA `e1cedcbb748f8a9e11191b3f312ab95d47905a00`）
- `blueprints/02-B-g3.md`（lesson/02-B，SHA `8b4ee8f89e495d0ecb6881c49ad2d038300ff9be`）
- `sources/02-B-g1.md`（lesson/02-B，SHA `616323828264538fafded1dfb570bbe1c5103bff`）
- `sources/claim-ledgers/02-B.csv`（lesson/02-B，SHA `e6733b579d577391f8b88976d00fa7d9fa8c61b9`）
- `reviews/02-B-source-review.md`（lesson/02-B，SHA `76d565b6bbdda9254c72a26f6a923a7a31c0f61b`）
- `curriculum/nodes-02.csv`（lesson/02-B，SHA `373fe97d6c1a5c80994fa621ebb4315633e10e7f`）
- `curriculum/edges-02.csv`（lesson/02-B，SHA `d22194dc5cf34482940a02e8cd865e7c48470f4a`）
- `sources/sources.csv`（lesson/02-B，SHA `00289a00dacffcfa0e041b011dc9657e986e0f6e`）
- `lessons/unit-02/02-A.md`（main，SHA `b4f03f5d1f8eac21c8baaa6ab6e22c72c9fd24aa`）
- `finished-lessons/01-A/教材.md`（main，SHA `15bd21468eba2d37bd0571d878f42052db1e6a5e`）
- `finished-lessons/01-F/教材.html`（main，SHA `477b7f0a5db8daf3cb0baf2409de11551dda540a`）

## 2. 教材结构与G3对齐

- 保留三个稳定知识目标和章节锚点：`node-K-02-B-01`、`node-K-02-B-02`、`node-K-02-B-03`。
- 教学主线：股东权利类别 → 股东会与表决 → 权利适用条件和义务边界。
- 贯穿式青禾食品案例全部明确为虚构假设，不复用真实上市公司会议的具体日期、投票时段或章程条款。
- 三个节点均包含解释、完整示范/情境应用、引导练习和独立应用。
- 60分钟保持G0/G3预算；正文标明时间为建议，不声称真实学员实测。
- 保留7天/30天复习提示，并明确不是经过真实学员实验验证的最佳间隔。

## 3. G2证据与边界检查

- 原始G4作者稿的主要法律主张曾映射至G2 claim ledger。2026-11-27用户提供的Gemini编辑稿作为表达版本采纳；本轮未逐句重新核验其中每一处法律表述，需由G6独立审稿对照G2 claim ledger及现行规则复核。
- 累积投票制强制适用门槛未写成全国统一百分比；明确提示不同规则存在文字差异。
- 未将资产收益权写成固定现金分红保证；02-C继续负责分红机制。
- 未将会计账簿/凭证的180日、3%条件错误套用到所有法定可查阅资料。
- 未将股东信息权写成无条件获取所有非公开重大信息。
- 未将控股股东、实际控制人和特定知情人员义务全部套给普通股东。
- 未将股东参与治理误写为个人直接指挥日常经营。
- 未引用未完整解析的上交所2026年DOCX附件作为具体条文依据。
- 学生版使用自然语言来源清单和官方链接，不暴露内部source_id/claim_id。

## 4. 中文可读性与版权自查

- 继承01-A先情境后定义、02-A法律主体/权利对象/条件限定、01-F对照解释的风格。
- 学生版不含G0—G7、Issue/PR、角色名、source_id或claim_id等编辑术语。
- 公司、人物、日期和通知内容均为原创教学假设。
- 图示为原创SVG；正文包含完整文字替代说明。
- 未复制第三方长篇文本或图片。
- 正文包含术语速查、练习提示、参考资料及非法律意见说明。

## 5. 未完成及阻断

- G4作者自查不能代替独立G6审稿。
- 尚未创建正式G5题卡、学生版测评资源和私有教师评分密钥。
- 尚未进行G6独立内容评分；未开展真实学员试学。
- 尚未运行静态HTML/PDF构建、链接解析或G7安全/版权发布验收。
- PR #82保持Draft/Open/未合并；仓库Private，不发布。

## 6. 提交后复读与结构校验

- 学生正文复读确认存在且SHA为`21518bfa896a04f8314277c9921f55df223260a0`，共10,277字符；正文主要表达已切换为用户提供的Gemini编辑稿。
- 原创SVG复读确认存在且SHA为`2267546d4a349f3322cee77e21db6eea0edda160`；SVG文件具有完整根元素包围。
- 三个正文锚点与nodes-02.csv中的lesson_anchor逐一匹配：`node-K-02-B-01`、`node-K-02-B-02`、`node-K-02-B-03`。
- 图示相对路径存在，Markdown提供完整文字替代说明。
- 正文使用的[1]—[6]参考编号均有对应参考资料条目；第[7]项为公告样本目录说明。原教材官方参考资料清单完整保留，未新增外部来源。
- 学生正文未出现内部claim_id/source_id、G0—G7、Issue/PR或AI角色等编辑工作术语。
- 三个assessment_id仍为Q-02-B-01/02/03；三个节点估时仍为15分钟；未修改节点目标。
- 新增6条图谱关系已标记approved；edges-02.csv总计10条，原有4条状态未因本次签收改变。
- 以上为仓库内容和静态结构检查；未运行CI、HTML/PDF构建、自动链接检查或真实设备测试。

## 7. 结论

**G4作者稿已提交；作者自查通过；待G5补齐正式测评，再进入G6独立审稿。**

## 8. 2026-11-27用户编辑稿整合记录

- 用户明确要求以其提供的Gemini优化表达替换主要文字内容；本次按该文本重排标题、段落和Markdown表格，没有自行改写其核心表达。
- 保留原有原创SVG图示及相对路径`../../figures/unit-02/02-B-shareholder-rights.svg`；保留三个知识节点锚点、现有表格内容、练习、独立应用、常见误区、复习安排及原有官方参考资料清单。
- 本轮属于用户指定的编辑整合，不等于法律事实复核。尤其“一股一票与类别股例外”、股东会现场/网络投票规则、查阅权范围、累积投票制适用条件等表述，必须由G6对照G2 claim ledger和届时现行规则逐项审查；发现冲突时先提交审稿意见，不得静默改写用户版本。
- 正文SHA：`21518bfa896a04f8314277c9921f55df223260a0`；原创SVG SHA不变：`2267546d4a349f3322cee77e21db6eea0edda160`。
- 本次静态检查确认：3个节点锚点存在；正文图示路径存在；表格语法保留；参考编号[1]—[6]有对应官方资料；稳定节点ID、题号和15分钟节点预算未改动。
