# 01-C｜G3→G4跨角色标准交接（2026-10-23）

## 1. 课号、节点、角色与状态
- 课程：`01-C`《股票与债券的本质》；节点 `K-01-C-01`、`K-01-C-02`、`K-01-C-03`；题号 `Q-01-C-01/02/03`；60分钟为设计估计。
- 本轮角色：`prompts/roles/03_INSTRUCTIONAL_DESIGNER.md`及`prompts/roles/06_GRAPH_ARCHITECT.md`；下一角色：`prompts/roles/04_TEXTBOOK_AUTHOR.md`。
- 仓库（Private）：`qiangzhuangmeili-ui/a-share-learning-textbook`；分支 `lesson/01-C`；base `main`。
- 唯一Issue：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/64>；原有唯一Draft PR：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65>。
- 状态：`G3-design-and-graph-self-check-committed / editorial-review-pending`。用户授权进入下一阶段使本轮实际提交G3文件，但**不是独立编辑签名**。未合并、未发布、未变更仓库可见性。

## 2. 实际输入与版本
- G2输入：`sources/claim-ledgers/01-C.csv`（blob `79930a62f83bc737b2ba8e1d959927ea7eb19d12`），`reviews/01-C-source-review.md`、`reviews/01-C-g2-handoff.md`、`sources/sources.csv`。
- 图谱输入：`curriculum/nodes-01.csv`（G3修正后blob `dcf2d2a37b47cd1959e541a005691111a87d7f5a`）、`curriculum/edges-01.csv`（`6fdaab5bf4bffa77b0e42ed8049464a8a75f5832`）、`curriculum/lesson-map-01.csv`，`docs/GRAPH_SPEC.md` V0.2。
- 风格与工作流：`docs/CONTENT_STANDARD.md` V0.6、`docs/PROJECT_WORKFLOW.md` V0.5、`docs/SOURCE_POLICY.md`、`templates/HANDOFF.md`；以及G0 `blueprints/01-C.md`。
- 实际读取`finished-lessons/01-B/教材.md`（blob `d26adc34440d83474cae2fe747e87b35b2e646b1`），其第三部分已有普通股/公司债/银行贷款总览，不应在01-C重复。
- 外部资料有效性不在G3重做；仅继承G2已经标注的法条证据与2026破产法修订动态风险。

## 3. 本轮已经实写GitHub的文件及commit
1. `curriculum/nodes-01.csv`：把三个01-C节点source ID改为实际G2可追溯中国法律，第一次变更commit `7f548775aab3576ee4fee5df925cbca725b974e1`；发现`K-01-C-03`多出的证券法标签无本节点对应G2 claim，修正commit `0bc4e965e8982057e0a763d03b03b2000c820f2f`。保留全部节点ID、目标、题号、锚点与时间；全图边表未修改。
2. `blueprints/01-C-g3-alignment.md`：完整教学对齐蓝图首commit `d7820b80a4bce0b2e86ef4514623ddf715ee61a1`；针对图谱source标签一致性改正commit `e154dd632d98c172ed61c32ae5f678f181f3572d`。
3. `reviews/01-C-g3-graph-check.md`：结构、来源与课程映射实际复验记录，commit `d2220e24871e33a98244c7f75bea06b9c3ea0fd7`。
4. `docs/WORK_QUEUE.md`：双队列保留历史01-A/01-B遗留，01-C下一步调至G4原创教材，commit `8f3e1aded9b6ecff9d59b7632649724d8fc97484`。
5. 本交接文件`reviews/01-C-g3-handoff.md`：提交commit请以本轮实际工具返回与PR再次回读为准。

## 4. 实际校验结果（不能冒称CI或专业审核）
- 从GitHub原始CSV执行内存JS：21节点、35条关系，其中`requires`30；端点缺失0、重复节点0、重复边0、先修环0；涉及01-C边10条。比对`main`：edge文件字节相同，node表仅三个01-C行`source_ids`字段改变。
- G2允许采用的主张为23条（12 direct＋9 scope-limited＋2 explicitly flagged inference），**蓝图全部映射23/23**。5个`rejected_contradicted`不作正面结论；1个`blocked_missing_evidence`“所有债券票息固定”只作为被阻断说法；1个`currentness_watch`为2026《企业破产法》修订动态。
- 对三节点源与G2 claim逐一匹配，所有当前`source_ids`都存在于source索引、且在相应节点至少一条允许主张中出现；题号`Q-01-C-01/02/03`与三个node一一对应；没有修改`curriculum/edges-01.csv`。
- 正式`lessons/unit-01/01-C.md`未制作；规划锚点尚不能实际打开。没有学生正式试题、教师答案、HTML/PDF，也未实际计时、无GitHub CI日志或G6审稿结论。

## 5. 交给G4的文件、准入限制和交付契约
- 下一角色必须先读：`blueprints/01-C-g3-alignment.md`（**G4直接写作唯一详细主线**）、`blueprints/01-C.md`（G0范围）、`sources/claim-ledgers/01-C.csv`、`reviews/01-C-source-review.md`、`reviews/01-C-g3-graph-check.md`、`docs/CONTENT_STANDARD.md`及`prompts/roles/04_TEXTBOOK_AUTHOR.md`。
- G4可按三个读者问句小节写出**可脱离ChatGPT阅读的完整中文教材**，必须写情境、规范定义、逐步演示、合法风险例外和原创图文；将3个稳定锚点实写在对应正文段落，再留独立练习入口。图中“公司拥有财产”与“股东持股份”、债券合同义务与实际偿付、担保物优先和一般破产债权分开画；务必有纯文字替代说明。
- 明确假设数字（如虚构1000元、约定4%固定、两年期限，以及在普通债权池中按比例分配）只用于**与正式题目不同的原创示范**，不得包装成真实市场债券、保证收益或G5题目答案。
- 学生正文不出现`G2/G3`、`SRC-`、`C-01-C-`、编辑PR/Issue/角色；正文末尾用普通中文列中国现行法律权威出处URL，具体内部映射只保留编辑文件。
- G2的5条错误结论、1条固息泛化缺证不得直接进入学生正面结论；`C-01-C-030`破产法修订草案仅能当内部时效风险，必须在G7发布前重新查**届时生效的**最新法，必要时返回G2定向复核。
- G4不写正式独立题`Q-01-C-01/02/03`的教师答案，也不把任何教师答案放进本教材仓库的Git历史。未经编辑许可不merge、改Private或发布。
- 本阶段验收只表示**目标—证据—案例—题号与图谱自检完成**；独立编辑复核、正式书稿、G5/G6/G7均待执行。

**门禁说明**：G3文件已推送并自检；编辑签收待完成。下一角色不得把这份交接伪装成已存在的学生教材。
