# 教材项目工作队列

> 更新日期：2026-11-15。此文件是管理快照，不代替GitHub Issue、PR和实际文件。PR状态以GitHub元数据为准；本文件不授权合并、公开或发行。

## 管理原则

- **A线：既有教材审稿、工程、安全与发行收尾。** 这些工作不会因为启动新课而自动关闭，也不应被新课生产任务覆盖。
- **B线：后续课程生产。** 按既定课程顺序推进，每课先完成G0，再按G1—G7逐关交付。
- 从01-C开始，原则上每课一个Issue、一条`lesson/<课号>`分支和一个主PR；G0—G5以阶段文件、审查记录和commit在同一主PR中迭代。G6审稿记录归档到`reviews/`或主PR审查，不另开堆叠PR；G7候选可以在主PR中更新，只有确有隔离构建候选的理由时才另设独立PR。
- `G6-content-pass`、`editor-approved`、G7候选构建、正式发行和公开发布是不同状态。不得混用。
- 任何来源可访问不代表获准全文翻译、复制或再分发。原编纂仓库继续Private；教师答案与个人学习记录不得进入学生资料。

## A线：既有审稿、工程、安全与发行任务

| 优先级 | 课程/项目 | 远端核查状态（2026-10-30） | 后续动作 |
|---|---|---|---|
| P0 | 01-G | 主PR [#75](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/75) Open/Draft；G6-content-pass（90/100，Critical=0、Major=0）；G7-in-progress。4个HTML、2张SVG、3份图谱CSV及11项离线ZIP候选已生成；15/15公开来源链接和静态结构检查通过 | 完成PDF生成及文本/视觉检查、ZIP外部解压兼容性抽测、Node构建脚本独立CLI复跑、最终版权/再分发权限核验与G7最终验收；CI仍为CI-not-executed。未完成前不合并、不归档为已发行、不公开 |
| P0 | 01-E | 原始编纂PR [#69](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/69) 仍为Open/Draft；但Private学生学习版v1.0.0已于2026-10-30批准并归档至`finished-lessons/01-E/`。G6为90/100、Critical=0、Major=0；8/8官方链接已核验，ZIP 13项CRC32检查通过；13页PDF结构检查通过，但最终阅读器视觉抽查待完成，HTML为主要阅读版 | 保留原始编纂PR状态与学生版发行状态的区分；补做PDF视觉抽查和真实设备测试；任何公开再分发前另行处理来源许可，不把未完成的可选PDF视觉检查误写成学生版未发行 |
| P0 | 01-F | 主PR [#72](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/72) 与归档PR [#73](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/73) 均已合并main；Private学生学习版v1.0.0已归档至`finished-lessons/01-F/`。G6为94/100、Critical=0、Major=0、Minor=1；manifest记录负责人已批准Private发行，但未找到单独G3签收评论 | 保留“PR合并、G3单独签收、Private发行批准”三个状态的区别；核对Minor取舍与G3签收记录是否需要补档；来源许可未确定项在任何公开再分发前处理；CI仍为CI-not-executed |
| P1 | 01-D | 原始编纂PR [#67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67) 仍为Open/Draft；Private学生学习版v1.0.0已批准并归档至`finished-lessons/01-D/`。G6为95/100、Critical=0、Major=0；HTML及离线ZIP已归档，17页PDF未上传GitHub，保留在原始构建会话 | 保持仓库Private；如需再次分发PDF，从原始构建会话取件并核对SHA；真实设备测试和来源授权仍需单独记录；不把原始PR Draft误写成学生版未发行 |
| P1 | 01-B | G7候选PR [#61](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/61) Open/Draft；PR描述明确PDF尚未实际生成 | 在授权环境执行可复现构建与安全检查，记录实际SHA和日志；不宣称CI通过 |
| P1 | 01-C | 原源码PR [#65](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65) Open/Draft；PR记录称获批准的Private学生版已单独发行并归档 | 保持编纂库Private；不得把历史PR或原Git历史直接公开；如需处理历史PR，先核对依赖与答案安全 |
| P1 | 第一阶段课程架构 | 架构PR [#71](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/71) Open/Draft | 独立审阅01—10课程边界、课时口径、前置关系及09单元REITs范围；不得把架构提案当成各课已核验教材 |
| P2 | 01-A历史审稿与安全 | 01-A学生版已归档；旧PR链仍有Open/Draft历史项 | 单独核对历史审稿、教师答案历史、安全白名单与PR依赖；归档不等于历史PR已合并或仓库可公开 |
| P1 | 项目状态摘要一致性 | README状态摘要和PR #75正文已在`lesson/01-G`分支按2026-11-15最新证据更新；修订尚未进入main，因为PR #75仍Open/Draft | 审阅该管理性diff；仅在G7与负责人批准条件满足后按授权处理PR，不提前合并或公开 |
| P2 | 真人试学与设备可用性 | 当前无可证实的真实学员计时或普遍学习效果数据 | 在真实试运行发生后另行记录；不得把60分钟计划写成实测 |

**A线纪律：** 不因B线启动而自动关闭、合并或修改上述Issue/PR。对旧PR的状态冲突，以GitHub实时元数据和最新文件为准，保留历史记录，不覆盖旧审查结论。

## B线：后续教材生产队列

| 顺序 | 课程 | 当前状态 | 下一步 |
|---|---|---|---|

| 1 | 02《股票所有权与投资回报》 | **02-A G0-pass（负责人2026-11-15已签收）**：Issue [#77](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/77)、分支 `lesson/02-A`、主PR [#78](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/78) Open/Draft、未合并；三个节点与题号已冻结；G1未启动 | G0签收记录：`reviews/02-A-g0-signoff-20261115.md`。**G1资料采集仍须等待01-G G7完成及PR #71课程架构审定**；若架构审定改变02-A范围，先按变更控制修订。G0通过不代表02-A学生教材已开始撰写或法律事实已核验 |
| 2 | 03—39 | 尚未启动或按各自Issue记录 | 逐课启动，不提前虚构整套图谱、来源核证或审稿通过状态 |

### 01-G阶段门禁跟踪

| 阶段 | 必须交付 | 当前状态 |
|---|---|---|
| G0 课程范围 | `blueprints/01-G-g0.md`、`reviews/01-G-g0-check.md`、双队列台账、交接记录 | **G0-pass：负责人2026-10-30已签收** |
| G1 资料采集 | 来源卡、来源索引增量、G1研究报告、自检与交接记录 | **G1-Pass with explicit exclusions：项目负责人2026-10-30已签收** |
| G2 证据核查 | `sources/claim-ledgers/01-G.csv`、逐条定位、来源审查、自检/交接与签收记录 | **G2-pass with explicit exclusions：49条映射、40个原子主张；2026-10-30完成** |
| G3 教学与图谱 | `blueprints/01-G-g3.md`、目标—证据—题号映射、图谱建议、自查与交接 | **G3-pass：项目负责人2026-10-31已采纳；准入G4** |
| G4 学生教材 | `lessons/unit-01/01-G.md`、两张原创SVG、主张—证据映射、自查与交接 | **作者交付完成、自检通过；负责人于2026-10-31明确指示以正文SHA e3d94b5529aefa4e81cfb5856e3433dc58e938a6为基线启动G5。** |
| G5 测评资源 | 学生练习、自检卡、独立单元测评；教师评分密钥另存用户指定私有位置 | **G5作者侧交付完成、静态自检通过；题目与教师评分合同已纳入2026-10-31首次G6独立审查。审查提出Q03时间分配和基金管理/托管评分点显式化问题（m2/m3），当前与学生题面同步返修；教师答案仍只存独立Private教师库PR #3。** |
| G6 独立审稿 | 冻结候选SHA、独立内容评分、问题分级和修复复核 | **G6-content-pass：90/100（沿用首次全量评分），Critical=0、Major=0；2026-11-01定向复审关闭M1及m1—m5，M6仅为非阻断状态台账事项。项目负责人已采纳报告，editor-approved。** |
| G7 构建与发行检查 | HTML/PDF/离线包、manifest、链接/锚点/答案隔离/版权核验 | **进行中**：4个HTML页面、2张SVG、3份图谱CSV、manifest和11项离线ZIP候选已生成；15/15公开来源链接打开成功；本地导航/锚点/图片/答案隔离及图谱端点/requires无环静态检查通过。预检报告`reviews/01-G-g7-preflight-20261101.md`、交接单`reviews/01-G-g7-handoff-20261101.md`已提交。ZIP外部unzip/7-Zip兼容性抽测、PDF构建、Node脚本独立复跑、最终版权/再分发权限核验和G7最终验收待完成；未发行 |

### 01-G工作边界

- G0—G5在同一`lesson/01-G`分支和单课主PR中按阶段提交；每阶段都必须有对应文件和审查/交接记录。
- G0、G1、G2均已按相应门禁签收；G3-pass已由项目负责人2026-10-31采纳。G4/G5作者侧交付及静态自检已完成。首次G6为90/100、Critical=0、Major=1、Minor=5；2026-11-01独立定向复审关闭M1及m1—m5，授予G6-content-pass（90/100，Critical=0、Major=0、Minor=1非阻断）。项目负责人于2026-11-01明确指示进入G7，按工作流记录为editor-approved。G7现已启动，当前仅处于候选构建和验证阶段；未完成G7检查前不得标记已发行、合并main或公开仓库。
- G6必须独立于作者上下文；总分达到项目门槛且Critical/Major为0，才记录内容关卡通过。
- G7只在负责人采纳后开展；不自动合并main、改变仓库可见性、创建Release或公开学生资料。


## 01-G G7当前执行记录（2026-11-01）

- G6-content-pass和editor-approved已记录；G7-in-progress。
- 候选目录：`build-candidates/01-G-g7-20261101/`。
- G7预检：`reviews/01-G-g7-preflight-20261101.md`。
- G7交接：`reviews/01-G-g7-handoff-20261101.md`。
- 当前候选已生成4页HTML和11项ZIP；ZIP自定义解析器已完成11项结构/CRC验证，外部unzip/7-Zip兼容性抽测待做；PDF尚未构建。
- 不得把G7候选包标记为正式发行；不得合并main、创建Release或公开仓库。
