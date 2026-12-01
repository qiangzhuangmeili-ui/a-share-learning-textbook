# 02-C G0范围与立项核查记录｜2026-12-01

- 课程：02-C《公司赚了钱，为什么不一定分红》
- Issue：[ #85 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/85)
- 分支：lesson/02-C
- 主PR：[ #86 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/86)，Open/Draft，base=main，head=lesson/02-C。
- G0提交head：4cdc47460ebb2fcf0ff5919bee0d811777b1476d。
- 仓库：qiangzhuangmeili-ui/a-share-learning-textbook（Private）
- 审查角色：00项目总编辑/G0范围自检
- 状态：G0-approved / owner-signed-2026-12-01；不是G2、G6或G7通过记录。

## 1. 实际读取的基线与版本

| 文件/来源 | SHA或标识 | 用途 |
|---|---|---|
| PROJECT_PLAN.md | f8b8a5b35bcd1a0f2ebe3d675ad3f0345c713a97 | G0—G7、单课主PR和发布门禁 |
| AGENTS.md | 8c15e2b42e60b0a5b6678d5e591ee126dabe2a15 | 仓库协作、分支、PR和交接规则 |
| docs/PROJECT_WORKFLOW.md | 3773b8eb75878b3d21ef149bb2cf6ac39c70afb5 | 当前八阶段流程与G7人工交付核对 |
| docs/CONTENT_STANDARD.md | 3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f | 学生版/编辑版分离和中文表达规范 |
| docs/SOURCE_POLICY.md | 4fed7b2841fe9034f953b455667c0907a05509ea | 中国一手来源优先、claim定位和版权纪律 |
| docs/G6_ACCEPTANCE_SCOPE.md | cd1346c2f908b47d7aa6ba33f8f39816bebf5815 | G6内容审查边界；不把CI/程序测试当门槛 |
| docs/HANDOFF_PROTOCOL.md | 44090d51a18b9cfd82d342f740e53ea58038731e | 跨阶段交接字段 |
| docs/GRAPH_SPEC.md | c17d171a8267b0cb8a7a95bba0859608d102dfad | 节点、关系和图谱验证约束 |
| prompts/roles/00_COORDINATOR.md | c23d0b5ae5a13751024d115b15e238316bffd46e | 总编辑职责 |
| prompts/roles/01_SOURCE_RESEARCHER.md | e5b877fdc56d9a1fef417a97a8f63e85c960b70e | G1来源研究角色边界 |
| prompts/roles/02_FACT_CHECKER.md | ea6459e24e796d205780c193d6ae9c7fc4ef1a22 | G2 claim-source核证角色边界 |
| prompts/roles/03_INSTRUCTIONAL_DESIGNER.md | 7f9ed8ca216cb4104d589d4861dd5ee29e5bbcb0 | G3教学设计角色边界 |
| prompts/roles/04_TEXTBOOK_AUTHOR.md | d520211695a66314f4b95b3ca4d741d9807c01b1 | G4学生教材撰写角色边界 |
| curriculum/lesson-map-02-10.csv | 53c58bc13dc0ecb341e12284dba7a717bd7b79a7；PR #71 head | 02-C原定标题、60分钟、主题、目标和产出 |
| curriculum/phase-01-architecture.md | 48d591fe2452a0a715e8cf56094ed4bcf6213748；PR #71 head | 单元02知识清单与课程边界 |
| curriculum/nodes-02.csv | a5fdcded0d6c53351befdc376b4cb8eacc9ec83f | 02-A/02-B节点字段、ID和题号规则 |
| curriculum/edges-02.csv | 33daebee6b59c32072fba27f724547b72e92a971 | 现有图谱关系；G0不改边 |
| blueprints/02-A-g0.md | bef09dad0b1a9d21dbf2b0ba820f1dd525f6da15 | 单元02课程顺序及前后课边界 |
| blueprints/02-B-g0.md | e1cedcbb748f8a9e11191b3f312ab95d47905a00 | 02-B已签收G0结构与课程边界 |
| lessons/unit-02/02-B.md | f40ee9fad00179e2c0ab3461992c04e4123737e9 | 02-B已发布学生教材与02-C衔接 |
| finished-lessons/01-A/教材.md | 15bd21468eba2d37bd0571d878f42052db1e6a5e | 已确认中文表达参照：生活情境先行、定义准确、概念边界清楚 |
| lessons/unit-01/01-F.md | b06f9e63aa4858e57bdd0756182b98b2b5308e55 | 已确认中文表达参照：双情境对照、资金关系解释、限定适用范围 |

## 2. 课程地图对齐

PR #71已签收架构版本的02-C行规定：
- 课程标题：公司赚了钱，为什么不一定分红；
- 所属单元：02；
- 顺序号：3；
- 时长：60分钟；
- 主题：利润、现金流与可分配利润的区别；分红与留存收益；分红政策；
- 目标：解释公司盈利、现金持有与现金分红不是同一概念；
- 产出：利润—现金—分红关系图；
- 范围排除：不讲具体分红登记日、除权除息或公告操作流程。

本轮G0候选范围保留上述课程主题、核心目标、时长和产出；把目标拆成三个可观察节点，没有扩大到估值、价格收益或交易操作。

## 3. 目标—证据—题号映射

| 节点 | 可观察目标 | 学习者证据 | 题号 | G0核查 |
|---|---|---|---|---|
| K-02-C-01 | 区分会计利润、经营活动现金流与期末现金余额 | 利润/现金/余额关系图及差异解释 | Q-02-C-01 | 目标可观察 |
| K-02-C-02 | 区分当期净利润、累计未分配利润与可分配利润，并识别待核法定条件 | 可分配利润判断所需信息清单 | Q-02-C-02 | 目标可观察；法定细节待G2 |
| K-02-C-03 | 解释现金分红与利润留存用途，避免从盈利推断必然分红 | 分红/留存对照情境及关系图 | Q-02-C-03 | 目标可观察 |

三个节点各15分钟，导入5分钟、整合10分钟，总计60分钟；时间仅为设计估计。

## 4. 边界、先修和图谱处理

- 02-B K-02-B-01用于激活股东依法取得经济利益的权利；K-02-B-03仅用于提示权利受法律/章程/程序约束。
- 本课不重复02-B股东会和表决权教学；不提前讲02-D价格收益、02-E含分红总回报或02-F公司行动。
- G0只在curriculum/nodes-02.csv新增候选节点，不修改curriculum/edges-02.csv。具体requires/related_to/contrasts_with关系由G3图谱角色结合目标和教学顺序审核后提出；requires必须无环。
- 不以“分红权”推断股东每年必然收到现金，不将利润留存等同于现金留存。

## 5. 风险与阻断项

1. 现行公司法下利润分配的法定顺序、亏损弥补、公积金提取及决策执行程序：未开展G1/G2，不能写为已核事实。
2. 上市公司现金分红监管指引、证监会规范及沪深交易所规则的现行版本：未开展G1/G2，须核发布日期、生效日期和适用范围。
3. 会计利润、经营现金流、期末货币资金及未分配利润的定义/列报：需以财政部现行企业会计准则及官方报表说明核验。
4. 留存收益与现金资产的区别：需以财务报表结构和会计准则说明，不能使用“留存收益就是公司账上的现金”之类说法。
5. 上市公司真实公告只作为文件样本，不把个别公司分红方案泛化为通用规则。
6. 来源许可未确认前，只能使用必要元数据和链接；学生正文以原创转述为主。

## 6. 质量与操作结论

- G0课程地图对齐：通过总编辑自检。
- 三个候选节点/题号映射：通过总编辑自检，待负责人冻结。
- 60分钟设计预算：一致。
- 学生/教师资料分离：本轮未创建任何答案、rubric或教师文件。
- 图谱：只扩展节点候选，不改关系边。
- G1来源研究：未启动，等待G0签收。
- G2事实核证、G3正式教学蓝图、G4学生正文、G5测评、G6独立审稿、G7构建：均未开始。
- 未运行GitHub Actions/CI或程序测试；按PR #83已合并的政策，这些不是项目门槛。
- 未合并PR、未改变Private可见性、未发布教材。

本记录是00总编辑的G0范围自检，不是独立审稿、法律意见或课程负责人签收。

## 7. 负责人签收补记

2026-12-01，课程负责人明确批准G0范围。三个节点ID、三个正式题号、60分钟预算和课程边界冻结。G1来源研究已完成，G1结果与排除项见sources/02-C-g1.md及reviews/02-C-g1-check.md。
