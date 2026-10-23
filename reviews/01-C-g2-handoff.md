# 01-C｜G2→G3事实核验交接（2026-10-23）

## 一、角色、课号、关卡
- 当前角色：`prompts/roles/02_FACT_CHECKER.md`（事实核查：同一AI对话执行，**非外部人类或独立G6身份**）；下一角色：`prompts/roles/03_INSTRUCTIONAL_DESIGNER.md`，涉及图谱时协同`prompts/roles/06_GRAPH_ARCHITECT.md`。
- 课程：01-C《股票与债券的本质》；`K-01-C-01/02/03`，`Q-01-C-01/02/03`；60分钟设计假设，独立作品“股债六维对照表”。
- Private仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`；唯一单课Issue <https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/64>；唯一单课Draft PR <https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65>；branch `lesson/01-C`，base `main`。本轮不新建PR、不合并、不公开、不发布。

## 二、本轮输入与实际查验
- G0、G1：`blueprints/01-C.md`、`reviews/01-C-g0-check.md`、`reviews/01-C-g1-handoff.md`、`sources/cards/01-C-equity.md`、`01-C-bonds.md`、`01-C-liquidation.md`、`sources/sources.csv`、`docs/SOURCE_POLICY.md` V0.1、`docs/CONTENT_STANDARD.md` V0.6、`docs/PROJECT_WORKFLOW.md` V0.5、`docs/HANDOFF_PROTOCOL.md`、`README.md`、`PROJECT_PLAN.md`、`curriculum/lesson-map-01.csv`和课程节点。
- 本次从[2023修订公司法（商务部转载原法）](https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=98771)实际复读第3/4/116/117/142—147/157—159/194—195/200/202/210—212/236—237/242条。
- [2019修订证券法（北京政府官方转载）](https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202111/t20211124_2544351.html)实际核第2条、第9条及第三章目录。
- [证监会第222号令公告](https://www.csrc.gov.cn/csrc/c101953/c7438204/content.shtml)及其**26页附件PDF**：真正打开，截图目视复核**PDF第1—2页**及第1/2/3/5/8条；未宣称全部26页检验完成。
- [企业破产法（审计署转载）](https://www.audit.gov.cn/n7/n34/n58/c109660/content.html)实际复读第2/7/41—46/109/110/113/132/136条；2007-06-01施行由第136条证实，2017是转载日期。
- [截至2026-08-28现行有效法律目录](https://www.samr.gov.cn/fgs/sjdt/art/2026/art_93a4fbac2ce14ab6baab60b0cd452ef4.html)及[2026-08-25人大系统修法二审报道](https://www.cqrd.gov.cn/web/article/1544659356449861632/web/content_1544659356449861632.html)只读取官方检索摘要，原页打开cache miss，**不等于2026-10-23法律现行性穷尽核证**。

## 三、本轮实际GitHub产出（按提交顺序）
1. `sources/sources.csv`：从G1的16条来源增补至18条，新增两个**明确搜索摘要访问限制**的法规版本观察来源，commit `d9a987f5cec2d23c04403ee1ab50f6f20e3d7dc6`。此前16条索引保留。
2. `sources/claim-ledgers/01-C.csv`：30条事实主张，12列含精确条号、支持级别、法域、时效、限制与核验日期，commit `11fffd1da5cda19db9b93a85ba477a82f2225ce0`。
3. `reviews/01-C-source-review.md`：条号与访问级别、23条可附限定采用、5条矛盾驳回、1条缺证阻断、1条2026时效观察，commit `e23836dd44dbd310ae2f93e7c0e586be9ea69758`。
4. `docs/WORK_QUEUE.md`：双队列保留历史工作，01-C下一步改为G3目标/证据对齐，commit `ef8d0e92c3915aa50670347e274e4457639b52ce`。
5. 本 `reviews/01-C-g2-handoff.md` 作为G2交接最后提交；最终commit SHA以GitHub远端回读为准。

## 四、检查结论
- GitHub远端回读 `sources/claim-ledgers/01-C.csv`：30行记录/30个唯一claim_id/12字段，无字段缺漏；三个节点均有覆盖；引用source_id都已包含在18条来源索引里（缺失0）。
- 判定结构：`verified_direct` 12、`verified_scope_limited` 9、`verified_inference_flagged` 2、`rejected_contradicted` 5、`blocked_missing_evidence` 1、`currentness_watch` 1。
- 这是GitHub远端CSV的**内存JS结构检验及人工法律条文选段核读**，不是GitHub Actions或Python CI，不是全部证券法或第222号令PDF全文审校，也不是独立持证律师法律意见。没有真实学生测试。

## 五、G3可以做什么、不得做什么
- 可使用23条`verified_direct / verified_scope_limited / verified_inference_flagged`主张，并把所有限定条件写进目标/示例映射；尤其将公司独立财产与股权区分、股息与价差、公司债约定与偿债结果、普通清算与法院破产清算区分。
- 对5条`rejected_contradicted`主张，**绝对不能作为正面教材结论**；对`C-01-C-016`所有债券固定票息的普遍断言不得擅自补写；可采用“明确假设为固定票息的普通公司债”的原创案例，不将假设推广为一般事实。
- `C-01-C-030`涉及**2026年8月破产法修订草案二审、清偿顺位拟调整**。本轮仍依据2006年现行法的可读条文，但出版前必须由G7按最新正式生效立法核对；若法规生效调整则回访G2并定向重审相关claim，不可以直接引用草案作为法律。
- 新增外部金融/法律事实应先增补G2 ledger与精确来源；学生教学案例金额可假设，必须清晰注明，不得假造真实公司发行数据。
- G3专属目标：`blueprints/01-C-g3-alignment.md`（学习目标—知识点—案例—可观察证据—题号映射）及必要`reviews/01-C-g3-graph-check.md`，避免重复01-B，不直接写G4全文；若更新节点/边要重新运行实际无环校验。
- 不输出`Q-01-C-01/02/03`标准答案，不将教师答案写入本repo或其Git历史；仓库始终Private。

## 六、门禁
**`G2-evidence-committed / self-check-complete / editorial-approval-pending`**。核心论断有证据可供下一工序设计，但审查仍有例外条件、2026修法时效动态及两个网页无法直开等不足。阶段提交不等于外部独立签字，不构成正式出版资格。G3仅在记录这些限制并经编辑签收后推进，所有学员成果与G6/G7仍未发生。
