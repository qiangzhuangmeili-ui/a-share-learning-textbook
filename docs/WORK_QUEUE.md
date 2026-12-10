# WORK_QUEUE｜历史审稿收尾与新课生产双队列

 > 更新日期：2026-12-09。此文件是编辑管理台账，不是学生教材。历史审稿/安全/发布事项与新课编写分别管理；台账不替代原Issue、PR、审稿报告或G7记录。**主教材仓库目前按负责人明确授权临时Public，供外部AI审稿；整本教材完成后由负责人改回Private。教师答案仓库继续Private。**

## A队列：既有教材审稿、历史安全与发布收尾

**主跟踪Issue：** [#80 历史教材审稿与发布收尾队列](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/80)。本队列不承接02-C正文写作，也不因新课启动自动关闭旧事项。

| 课程/事项 | 最新核验状态 | 尚待处理 | 跟踪入口 |
|---|---|---|---|
| 01-A | G6历史主审Issue #17及整改Issue #30/#31/#32仍Open；PR #37 Open/Draft。原G6未通过结论未被新证据覆盖 | 复核旧Major整改、独立审稿有效性、学生导出白名单与教师答案历史隔离；原仓库历史不得公开 | [#17](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/17) · [#30](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/30) · [#31](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/31) · [#32](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/32) · [PR #37](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/37) |
| 01-B | 独立AI G6报告93/100、Critical=0、Major=0、Minor=3；PR #61仍Open/Draft，G7候选报告称PDF未实际生成 | 完成真实PDF构建与逐页核对、manifest哈希、发布白名单/版权/授权复核；不得把旧脚本或JS检查当作已构建 | [#50](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/50) · [#60](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/60) · [PR #58](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/58) · [PR #61](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/61) |
| 01-G | G6通过；G7本地构建与验证记录已提交；PR #75 Open且非Draft，未合并 | 按PR实际状态继续审阅和归档；不擅自合并或发行 | [#74](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/74) · [PR #75](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/75) |
| 01-C历史源码PR | 原源码PR #65仍Open/Draft；另有私有学生版交付记录；主教材仓库当前经负责人授权临时Public供外部AI审稿 | 旧历史内容仍须做答案泄露与版权范围检查；整本教材完成后改回Private；临时Public不代表该历史PR获批或可合并 | [#64](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/64) · [PR #65](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65) |
| 01-D/01-E及其他旧课 | 各自Issue/PR继续独立维护；本轮未逐项重审其内容门禁 | 按原Issue记录处理，不并入02-C | 各自原Issue/PR |
| 第一阶段课程架构 | PR #71内容有2026-11-18负责人签收记录，但仍Open/Draft；当前head相对main ahead 10 / behind 388 | 合并前需另行同步/重建差异并重新核验；签收内容不等于工程合并授权 | [Issue #70](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/70) · [PR #71](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/71) |

### 已完成的历史事项（不要重复打开常规内容审稿）
- 02-A：PR #79已合并，Private Release 02-A-v1.0.0已发布。
- 02-B：PR #82于2026-12-01合并；G6 98/100、Critical=0、Major=0、Minor=2；G7 Private Release 02-B-v1.0.0已发布，Issue #84已关闭。
- PR #83已合并：不配置、不运行GitHub Actions/CI、单元测试、集成测试或其他GitHub自动化程序测试。G7保留本地静态构建和人工交付物核对。
- 02-B教师答案和rubric仍在独立Private教师仓库；教师PR #4仍待独立复审，不复制到学生仓库。
- 02-A/02-B来源license字段仍有未确定项；这不影响既有Private使用授权，但公开分发前必须完成许可审计。

## B队列：后续课程教材生产（按课程顺序）

**管理原则：** 每课独立Issue、lesson/<课号>分支和一个单课主PR；G0—G7阶段在同一主PR内增量提交文件与审查记录。不得用课程地图提案替代课程级G0—G7。

| 顺序 | 课程 | 当前状态 | 下一步 | 管理入口 |
|---:|---|---|---|---|
| 1 | 02-A 股票代表什么：从持有股票到股东身份 | Private v1.0.0已发布 | 不重开常规内容审稿 | [PR #79](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/79) |
| 2 | 02-B 股东能做什么：权利、义务与治理基础 | Private v1.0.0已发布 | 不重开常规内容审稿；教师Vault复审属于A队列 | [Issue #81](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/81) |
| 3 | **02-C 公司赚了钱，为什么不一定分红** | **G0—G6完成；G6 92/100、Critical=0、Major=0、Minor=7；负责人已批准editor-approved并于2026-12-09授权公开发行。20条claim ledger来源完成公开使用范围审计；北交所链接已更换为稳定官方PDF；CAS31状态已用财政部目录及2026版CAS30交叉核验。G7本地静态构建、34页PDF人工版面核对及学生/教师隔离检查完成。PR #86已于2026-12-09合并至main，合并SHA：cdf049c2b07ce9b0bd3d1382edb2cad27868eca6。** | 尚需创建GitHub Release tag并上传PDF/ZIP二进制资产，回读并核对SHA-256；完成后才标记G7-released。真实学员/设备测试未完成，不冒充已通过；教师答案与rubric继续Private | [Issue #85](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/85) · [PR #86（已合并）](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/86) · [来源审计](reviews/02-C-source-audit.md) · [发行授权](reviews/02-C-release-authorization.md) · [G7交接](reviews/02-C-g7-handoff.md) |
| 4 | **02-D 股价变化与价格收益** | **G0—G5完成；首次G6独立AI审查为82/100、Critical=0、Major=3、Minor=5，结论G6-not-passed。G6-R1作者整改已完成：教材公式改为Unicode文本；正式练习与自检卡更换重复情境/数值；教师评分合同和虚构回归样例同步修订；节点锚点、术语、图示替代、入口链接和项目台账已更新。当前等待独立定向复审；不记录G6-content-pass或editor-approved。PR #88仍Open/Draft，base已切换为main。** | 由未参与本轮整改的独立审稿上下文复核M-01/M-02/M-03是否清零，并检查新冻结SHA；真人学员校准、真机与读屏器测试仍属后续使用场景验证，不冒充已完成。复审通过前不合并、不创建Release、不部署；教师答案与rubric继续Private | [Issue #87](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/87) · [PR #88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88) · [G6初审报告](reviews/02-D-g6-independent-review.md) · [G6-R1交接](reviews/02-D-g6-r1-handoff.md) |
| 5 | 02-E 含分红的总回报 | 尚未立项 | 02-D完成后按课程地图立项 | 待创建 |
| 6 | 02-F 增发、稀释与拆股 | 尚未立项 | 02-E完成后按课程地图立项 | 待创建 |
| 7 | 02-G 股票所有权与回报综合练习 | 尚未立项 | 02-F完成后按课程地图立项 | 待创建 |

## 操作与安全纪律

1. A队列历史审稿事项与B队列新课生产不互相覆盖；启动02-C不关闭任何旧Issue/PR。
2. 不擅自合并PR或发布教材。主教材仓库当前Public是负责人明确授权的状态；02-C另有2026-12-09公开发行授权。其他课程仍按各自G0—G7门禁处理；仓库Public不自动授权其他课程发行。整本教材完成后是否改回Private由负责人决定。
3. G6-content-pass、editor-approved和G7-released是不同状态；不能互相替代。
4. 学生教材/练习/自检卡与教师答案、rubric、评分密钥继续隔离；不把真实学员个人数据写入仓库。
5. 主仓库临时Public期间只放原创学生教材、来源元数据和不含答案的测评材料；教师答案/评分密钥继续Private。02-C已完成20条实际引用来源的使用范围审计，限原创内容、必要事实性引用和来源链接，不复制第三方作品；其他课程公开分发前仍须分别审计。
6. 不运行CI或程序测试；人工检查只能称为人工交付物核对。
7. 若台账与原Issue/PR状态不一致，以最新GitHub实际文件、提交和审查记录为准，并先更新台账再继续。