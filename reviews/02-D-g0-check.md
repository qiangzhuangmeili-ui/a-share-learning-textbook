# 02-D G0范围与立项核查记录｜2026-12-09

- 课程：02-D《股价变化与价格收益》
- Issue：[ #87 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/87)
- 工作分支：`lesson/02-D`
- 依赖分支：`lesson/02-C`
- 主PR：[ #88 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)，Open/Draft，base=`lesson/02-C`，head=`lesson/02-D`；依赖PR #86。
- 仓库当前可见性：Public（负责人于2026-12-01授权临时Public，供外部AI审稿）；本轮未改变可见性。
- 审查角色：00项目总编辑/G0范围自检
- 状态：G0-editor-self-check-complete / owner-signoff-pending；不是G1、G2、G6或G7通过记录。

## 1. 实际读取的项目基线与SHA

| 文件/来源 | Ref | Blob SHA | 用途 |
|---|---|---|---|
| AGENTS.md | main | 8c15e2b42e60b0a5b6678d5e591ee126dabe2a15 | 仓库协作、分支、PR及交接纪律 |
| PROJECT_PLAN.md | main | f8b8a5b35bcd1a0f2ebe3d675ad3f0345c713a97 | 项目定位、G0-G7、课程总体计划 |
| docs/PROJECT_WORKFLOW.md | main | 3773b8eb75878b3d21ef149bb2cf6ac39c70afb5 | 当前V0.5八关流程、单课主PR与G7人工交付核对 |
| docs/CONTENT_STANDARD.md | main | 3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f | 学生版/编辑版分离、中文表达及教学结构 |
| docs/SOURCE_POLICY.md | main | 4fed7b2841fe9034f953b455667c0907a05509ea | 中国一手来源优先、claim定位和版权纪律 |
| docs/G6_ACCEPTANCE_SCOPE.md | main | cd1346c2f908b47d7aa6ba33f8f39816bebf5815 | G6评分、停止条件与后续使用测试边界 |
| prompts/roles/00_COORDINATOR.md | main | c23d0b5ae5a13751024d115b15e238316bffd46e | 总编辑职责与单课任务调度 |
| prompts/roles/01_SOURCE_RESEARCHER.md | main | e5b877fdc56d9a1fef417a97a8f63e85c960b70e | G1来源研究职责与交付边界 |
| curriculum/lesson-map-02-10.csv | curriculum/phase-01-architecture | 53c58bc13dc0ecb341e12284dba7a717bd7b79a7 | 02-D课程地图原始行 |
| curriculum/phase-01-architecture.md | curriculum/phase-01-architecture | 48d591fe2452a0a715e8cf56094ed4bcf6213748 | 单元02课程架构与边界 |
| curriculum/nodes-02.csv | lesson/02-C | c404c1a983edd931acb5450913955d261566c5d9 | 02-A/B/C节点字段、稳定ID及题号规则 |
| curriculum/edges-02.csv | lesson/02-C | c6b724675f6fbefbc992e064948c2d57ebb41164 | 当前02单元图谱关系；G0不改边 |
| blueprints/02-C-g0.md | lesson/02-C | dedaf6645a4fd095d03c5d66183cf3843649fc16 | 02-C范围、相邻课程边界 |
| lessons/unit-02/02-C.md | lesson/02-C | 68b53cd6b292d758c1aa7661509dd22a24f84688 | 第二单元最新学生正文表达基准及先修语境 |
| lessons/unit-02/02-B.md | lesson/02-C | f40ee9fad00179e2c0ab3461992c04e4123737e9 | 已发布02-B学生教材及02-C衔接 |
| docs/CHINESE_STUDENT_STYLE.md | lesson/02-C | 5d2fbd937c940f3c4c471af37fe7bc49459550ca | 第二单元中文学生教材表达规范 |
| finished-lessons/01-A/教材.md | main | 15bd21468eba2d37bd0571d878f42052db1e6a5e | 已确认中文表达参照：日常问题、定义准确、概念边界清楚 |
| lessons/unit-01/01-F.md | main | b06f9e63aa4858e57bdd0756182b98b2b5308e55 | 已确认中文表达参照：情境对照、资金关系解释、适用范围限定 |
| docs/WORK_QUEUE.md | lesson/02-C | bf543bebcf7810dc936d011d357be16f1c21b30a | A/B双队列与02-C当前G7阻断状态 |

## 2. 课程地图对齐

课程地图来源为PR #71的已签收内容（分支`curriculum/phase-01-architecture`，head `1e1c3382a366cc352b541f38d613da1933b42d8b`）。该PR仍Open/Draft且相对main落后388个提交；本课只采用已签收的课程设计，不从该旧分支建立新分支或合并其余差异。

02-D行规定：
- 课程标题：股价变化与价格收益；
- 所属单元：02；
- 顺序号：4；
- 时长：60分钟；
- 主题：买入价、卖出价和价格变化；正价格收益与负价格收益；价格变动原因多元；
- 目标：根据假设买卖价格计算价格收益，并说明价格变化不等于公司基本面变化；
- 产出：价格收益计算卡；
- 排除：估值模型、择时策略和未来价格预测。

本轮G0候选范围保留原课程主题、目标、产出和时长，拆成三个可观察节点；没有扩展到估值、交易择时或收益预测。

## 3. 目标—证据—题号映射

| 节点 | 可观察目标 | 学习者证据 | 题号 | G0核查 |
|---|---|---|---|---|
| K-02-D-01 | 计算并解释每股价格变动额，识别方向 | 初始价格、结束价格、每股变动额与方向 | Q-02-D-01 | 可观察 |
| K-02-D-02 | 在限定条件下计算简单价格收益率并解释正负 | 公式、代入过程、初始价格分母与假设条件 | Q-02-D-02 | 可观察；总回报边界明确 |
| K-02-D-03 | 解释多种可能影响因素并识别价格不能单独证明的事项 | 已知事实/可能因素/不可推出结论的情境辨析 | Q-02-D-03 | 可观察 |

三个节点各15分钟，导入5分钟、整合10分钟，总计60分钟；时间仅为设计估计。

## 4. 先修、相邻课程与图谱处理

- 02-C只用于激活“现金分红与股价差价是不同收益来源”；不重复讲利润、现金流和可分配利润。
- 02-E负责含分红的总回报；02-F负责公司行动；单元06负责交易费用/流动性/合规；单元07负责年化与复利；单元21负责估值；单元25负责K线与行情数据。
- G0仅在`curriculum/nodes-02.csv`新增三个候选节点；不修改`curriculum/edges-02.csv`。图谱边留待G3设计时审核；requires必须无环。
- 本分支以`lesson/02-C`为基点，以保留02-C当前节点、图谱和来源索引。PR #88将依赖PR #86，不代表PR #86合并或G7阻断解除。

## 5. 风险与阻断项

1. 简单价格收益率公式及初始价格分母：G1需定位教材原文，G2逐条核证。
2. 本课价格收益与含分红总回报的边界：不得提前纳入分红、费用、税费或公司行动。
3. 价格变化原因：需要区分公司、行业、宏观、供求、预期和情绪等因素；不把可能影响因素写成单一因果定律。
4. 价格变化与基本面：既不能把每次股价变化解释为经营变化，也不能写成价格与基本面无关。
5. 中国投资者网《股票基础知识（社会人士）主题讲义》P32-P37可用于价格与因素概念；其其他章节含较早交易规则/费用信息，不得拿来证明现行规则。中国投资者网“关于我们”确认其为证监会管理的公益平台；G1仍需核对PDF版本、发布日期和使用条件。
6. CSRC《证券市场的各种风险类型》日期为2015-02-26，仅用于稳定概念交叉检查，不替代现行规则；宁夏证监局2021-09-29过度炒作投教材料只支持“过度炒作情形可能偏离基本面”，不能泛化。
7. TUP《金融计量学（第3版）》只用于一般简单收益率公式，不把对数收益率、多期收益率或预测模型带入本课。搜索结果中一份被索引为“深交所股票价格波动风险”的PDF，打开后实际为券商IPO保荐书；已排除，不作为本课来源。
8. G1来源许可未确认前，不复制第三方全文、图片或图表。

## 6. 质量与操作结论

- 课程地图对齐：通过总编辑G0自检。
- 三个候选节点/题号映射：通过总编辑G0自检，待负责人冻结。
- 60分钟设计预算：一致。
- 02-C/02-E/02-F及后续单元边界：已列明。
- 节点表：新增三行；source_ids留空、status=planned。
- 图谱关系边：未修改。
- G1来源研究：尚未启动；候选来源线索仅写入G0蓝图，不作为已核来源。
- G2 claim ledger、G3正式教学蓝图、G4学生正文、G5测评、G6独立审稿、G7构建：均未开始。
- 学生/教师资料：未创建答案、rubric或教师文件。
- 未运行GitHub Actions/CI或程序测试；按项目V0.5流程，这些不是G6/G7门槛。
- 未合并PR、未改变仓库可见性、未创建Release或发布教材。

本记录是00总编辑的G0范围自检，不是独立审稿、法律意见或课程负责人签收。

## 7. 负责人签收

待课程负责人确认：
- 三个稳定节点及正式题号；
- 60分钟结构；
- 价格收益与总回报、费用税费、公司行动的边界；
- 股价变化多因素解释的范围。

签收前G1不启动。
