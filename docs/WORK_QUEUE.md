# 教材编辑工作队列（按课号、质量关卡分线）

> 核查日期 2026-10-20｜本文件为**编辑工作台账**，不是出版许可。来源：GitHub当前Private仓库、Draft PR #37与Issue #17/#18/#30–#32；01-B Issue #38。

## A线：01-A《金融体系为什么存在？》— G6审稿收尾，不进入下一课任务

|工作项|GitHub跟踪|已有证据|仍需做的事|允许关闭/放行条件|
|---|---|---|---|---|
|事实、金融概念与中文独立审稿|Issue #17、PR #33|结构化审查75/100；记录问题与整改建议|非主笔事实审核人和中文审核人真实逐条审阅、签署日期、指出修改项|重评≥90且无阻断；不可用同一AI自评替代独立审查|
|G3教材目标与学生材料对齐|Issue #30、PR #34|三节点对齐改动已在堆叠PR|复核修改、依赖PR和CI后按流程处理|审阅认可并按依赖处理|
|G5掌握门槛与误判回归|Issue #31、PR #35|17组合成测试、双门槛量规|核查GitHub CI和独立开放题判分有效性|核心能力不因总分掩盖；经人工审阅|
|教师答案隔离、Git历史|Issue #32、PR #36|教师Vault与学生预览仓库已分离且保持private|确保原编纂历史永不直接公开；对拟公开副本全面审计|无答案泄露与授权缺口，发布流程独立核查|
|PDF/HTML与真实读者体验|Issue #17、PR #37|`reviews/01-A-visual-preflight.md`记录Edge、320/390px、9页PDF和2页练习PDF|真实母语零基础计时试读、真实手机/纸质打印/读屏器及PDF/UA缺口|实际完成、记录匿名反馈，回归测试|
|正式发布|Issue #18|内部HTML/PDF仅预览|G6通过后G7复核授权、链接、版本和公开权限|用户明确许可；不得自动合并或发布|

**依赖备注**：PR #19–#37为堆叠的待审改动，不把其存在等同于main已收录教材；上游审阅顺序需尊重PR实际base/head关系。A线剩余任务同步记录在Issue #17的2026-10-20总编辑备注。

## B线：01-B《资金如何流向企业？》— 从G0依序推进，不跨用A线审稿结论

|关卡|对应角色|预定可审核文件|实际状态|
|---|---|---|---|
|G0立项|00总编辑|`blueprints/01-B.md`、`reviews/01-B-g0-check.md`、`reviews/01-B-g0-handoff.md`、Issue #38 / Draft PR|**已有范围与自检草案，待PR审阅**|
|G1采集|01来源研究员|`sources/cards/01-B-*.md`、`sources/sources.csv`增量、来源审查记录、独立Draft PR|未开始正式验收；G0只有候选来源扫描|
|G2核证|02事实核验员|`sources/claim-ledgers/01-B.csv`、`reviews/01-B-source-review.md`、PR|未开始|
|G3蓝图和图谱|03/06|`blueprints/01-B.md`审定版、课程图谱审查记录、PR|未开始|
|G4教材与原创图|04|`lessons/unit-01/01-B.md`及原创图、写作/术语审查记录、PR|未开始|
|G5题卡测评|05|`cards/unit-01/01-B.json`、`assessment/unit-01/01-B.md`、独立教师库存储、审查记录、PR|未开始|
|G6独立审稿|07|`reviews/01-B.md`、整改追踪、PR|未开始|
|G7发布|08|审定HTML/PDF、CHANGELOG、发行审查、PR|未开始且不得发布|

## 公共约束与下一步

- 01-B 的工作分支从最新待审PR #37之head派生，是为了继承已经确认的中文规范和图谱；**不意味着PR #37或其前置PR已经被批准或合并**。
- G0 PR使用`review/01-A-html-pdf-preflight`作base，避免把整条01-A未合并差异作为01-B本次变更；新一轮G1应接在01-B G0审定的分支之后。
- G1先补中国官方发行人/股票与公司债/银行贷款来源；G2未核的法条、数字、制度不得写成现行权威结论。
- 学生材料不包含教师答案或内部审稿编号；学生真实答卷和个人状态不进入教材仓库。
- A/B两线都不直接操作main、不公开private仓库、不自动合并或未经G6/G7出正式HTML/PDF。

## 本轮外部链接
- 01-A独立审稿：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/17>
- 01-A发行阻断：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/18>
- 01-A最近预检：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/37>
- 01-B立项：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/38>
