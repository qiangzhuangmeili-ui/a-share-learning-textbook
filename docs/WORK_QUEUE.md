# 教材项目工作队列

> 更新日期：2026-11-16。此文件是管理快照，不代替GitHub Issue、PR和实际文件。PR状态以GitHub元数据为准；本文件不授权合并、公开或发行。

## 管理原则

- **A线：既有教材审稿、工程、安全与发行收尾。** 这些工作不会因为启动新课而自动关闭，也不应被新课生产任务覆盖。
- **B线：后续课程生产。** 按既定课程顺序推进，每课先完成G0，再按G1—G7逐关交付。
- 从01-C开始，原则上每课一个Issue、一条`lesson/<课号>`分支和一个主PR；G0—G5以阶段文件、审查记录和commit在同一主PR中迭代。G6审稿记录归档到`reviews/`或主PR审查，不另开堆叠PR；G7候选可以在主PR中更新，只有确有隔离构建候选的理由时才另设独立PR。
- `G6-content-pass`、`editor-approved`、G7候选构建、正式发行和公开发布是不同状态。不得混用。
- 任何来源可访问不代表获准全文翻译、复制或再分发。原编纂仓库继续Private；教师答案与个人学习记录不得进入学生资料。

## A线：既有审稿、工程、安全与发行任务

| 优先级 | 课程/项目 | 远端核查状态（2026-10-30） | 后续动作 |
|---|---|---|---|
| P0 | 01-E | 原始编纂PR [#69](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/69) 仍为Open/Draft；但Private学生学习版v1.0.0已于2026-10-30批准并归档至`finished-lessons/01-E/`。G6为90/100、Critical=0、Major=0；8/8官方链接已核验，ZIP 13项CRC32检查通过；13页PDF结构检查通过，但最终阅读器视觉抽查待完成，HTML为主要阅读版 | 保留原始编纂PR状态与学生版发行状态的区分；补做PDF视觉抽查和真实设备测试；任何公开再分发前另行处理来源许可，不把未完成的可选PDF视觉检查误写成学生版未发行 |
| P0 | 01-F | 主PR [#72](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/72) 与归档PR [#73](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/73) 均已合并main；Private学生学习版v1.0.0已归档至`finished-lessons/01-F/`。G6为94/100、Critical=0、Major=0、Minor=1；manifest记录负责人已批准Private发行，但未找到单独G3签收评论 | 保留“PR合并、G3单独签收、Private发行批准”三个状态的区别；核对Minor取舍与G3签收记录是否需要补档；来源许可未确定项在任何公开再分发前处理；CI仍为CI-not-executed |
| P1 | 01-D | 原始编纂PR [#67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67) 仍为Open/Draft；Private学生学习版v1.0.0已批准并归档至`finished-lessons/01-D/`。G6为95/100、Critical=0、Major=0；HTML及离线ZIP已归档，17页PDF未上传GitHub，保留在原始构建会话 | 保持仓库Private；如需再次分发PDF，从原始构建会话取件并核对SHA；真实设备测试和来源授权仍需单独记录；不把原始PR Draft误写成学生版未发行 |
| P1 | 01-B | G7候选PR [#61](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/61) Open/Draft；PR描述明确PDF尚未实际生成 | 在授权环境执行可复现构建与安全检查，记录实际SHA和日志；不宣称CI通过 |
| P1 | 01-C | 原源码PR [#65](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65) Open/Draft；PR记录称获批准的Private学生版已单独发行并归档 | 保持编纂库Private；不得把历史PR或原Git历史直接公开；如需处理历史PR，先核对依赖与答案安全 |
| P1 | 第一阶段课程架构 | 架构PR [#71](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/71) Open/Draft | 独立审阅01—10课程边界、课时口径、前置关系及09单元REITs范围；不得把架构提案当成各课已核验教材 |
| P2 | 01-A历史审稿与安全 | 01-A学生版已归档；旧PR链仍有Open/Draft历史项 | 单独核对历史审稿、教师答案历史、安全白名单与PR依赖；归档不等于历史PR已合并或仓库可公开 |
| P2 | 真人试学与设备可用性 | 当前无可证实的真实学员计时或普遍学习效果数据 | 在真实试运行发生后另行记录；不得把60分钟计划写成实测 |

**A线纪律：** 不因B线启动而自动关闭、合并或修改上述Issue/PR。对旧PR的状态冲突，以GitHub实时元数据和最新文件为准，保留历史记录，不覆盖旧审查结论。

## B线：后续教材生产队列

| 顺序 | 课程 | 当前状态 | 下一步 |
|---|---|---|---|
| 1 | 01-G《知识整合与综合验收》 | Issue [#74](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/74)；分支`lesson/01-G`；主PR [#75](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/75)；G0—G6已完成，G6为90/100、Critical=0、Major=0、Minor=1非阻断；**2026-11-16 G7构建与本地验证通过，负责人已批准提交PR** | G7候选目录`build-candidates/01-G-g7-20261116/`包含4个HTML、2张SVG、3份图谱CSV、4份PDF和16项离线ZIP。PDF双解析器/字体/文本/边界检查通过；Edge 157桌面与移动端8组浏览器测试通过；bsdtar与Windows Expand-Archive双解压器逐文件SHA一致；学生答案隔离、图谱和manifest指纹检查通过。最终报告`reviews/01-G-g7-final-acceptance-20261116.md`。PR待审阅/合并；仓库保持Private，32/45来源许可状态未明确，不公开再分发；CI-not-executed，不宣称CI通过。稳定节点ID、正式题号、G0范围和课程图谱未修改。 |
| 2 | 02《股票所有权与投资回报》 | 02-A G0已于2026-11-15签收通过；Issue [#77](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/77)、PR [#78](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/78) Open/Draft | 01-G G7现已验证并提交PR；02-A G1仍须等待课程架构PR [#71](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/71)负责人/独立审定。PR #71通过后，在PR #78启动G1资料采集；不得把待审架构提案当作已批准标准。 |
| 3 | 03—39 | 尚未启动或按各自Issue记录 | 逐课启动，不提前虚构整套图谱、来源核证或审稿通过状态 |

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
| G7 构建与发行检查 | HTML/PDF/离线包、manifest、链接/锚点/答案隔离/版权核验 | **构建与本地验证通过，负责人已批准提交PR**：4个HTML、2张SVG、3份图谱CSV、4份PDF及16项离线ZIP已生成；PDF双解析器和抽样视觉检查通过；Edge 157桌面/移动8组测试通过；bsdtar与Windows Expand-Archive双解压及逐文件SHA检查通过；manifest、答案隔离和图谱验证通过。最终记录`reviews/01-G-g7-final-acceptance-20261116.md`。PR仍待审阅/合并，仓库Private；32/45来源许可未明确，不公开再分发；CI-not-executed |

### 01-G工作边界

- G0—G5在同一`lesson/01-G`分支和单课主PR中按阶段提交；每阶段都必须有对应文件和审查/交接记录。
- G0、G1、G2均已按相应门禁签收；G3-pass已由项目负责人2026-10-31采纳。G4/G5作者侧交付及静态自检已完成。首次G6为90/100、Critical=0、Major=1、Minor=5；2026-11-01独立定向复审关闭M1及m1—m5，授予G6-content-pass（90/100，Critical=0、Major=0、Minor=1非阻断）。项目负责人于2026-11-01明确指示进入G7；2026-11-16 G7本地构建与验证通过，负责人批准提交PR #75。PR仍待审阅/合并；仓库Private，未授权公开再分发。
- G6必须独立于作者上下文；总分达到项目门槛且Critical/Major为0，才记录内容关卡通过。
- G7只在负责人采纳后开展；不自动合并main、改变仓库可见性、创建Release或公开学生资料。


## 01-G G7最终执行记录（2026-11-16）

- G6-content-pass和editor-approved已记录；G7本地构建与验证通过，负责人已批准提交PR #75。
- 候选目录：`build-candidates/01-G-g7-20261116/`。
- 最终验收：`reviews/01-G-g7-final-acceptance-20261116.md`；跨角色交接：`reviews/01-G-g7-handoff-20261116.md`。
- PDF四份（10/5/2/18页）双解析器验证通过；Edge 157桌面/移动共8组测试通过；16项ZIP经bsdtar和Windows Expand-Archive双解压，逐文件SHA一致。
- 版权边界：45条来源中32条许可状态未明确；仓库保持Private，不公开再分发。CI为CI-not-executed。
- PR #75等待审阅/合并；本记录不授权自动合并或公开发行。

## 02-A当前门禁（2026-11-16）

- 02-A G0已于2026-11-15由负责人签收通过；Issue #77 / PR #78保持Open/Draft。
- 01-G G7已完成本地验证并提交PR；02-A G1仍受第一阶段课程架构PR #71审定门禁约束。
- PR #71仍为Open/Draft；在负责人/独立审定前，PR #71中的课程地图仍是待审提案，不得据此启动G1资料采集。
- 下一步：课程负责人审阅并签收PR #71；通过后在既有PR #78分支启动02-A G1，不新建堆叠PR。
