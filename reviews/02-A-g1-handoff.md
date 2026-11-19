# 02-A G1交接记录｜2026-11-18

## 跨对话交接单

- **对话角色/本次任务：** 00项目总编辑；接收课程负责人对第一阶段课程架构的正式签收，并执行02-A G1权威资料采集。
- **日期/课号/节点ID：** 2026-11-18；02-A；`K-02-A-01`、`K-02-A-02`、`K-02-A-03`。
- **仓库/分支/关联Issue或PR：** `qiangzhuangmeili-ui/a-share-learning-textbook`；`lesson/02-A`；Issue #77；主PR #78。架构签收记录位于PR #71 / `curriculum/phase-01-architecture`。
- **实际已读取文件及SHA：**
  - `PROJECT_PLAN.md`（main）：`8877f16243e9e34e26df0918132cc415778d286c`
  - `docs/PROJECT_WORKFLOW.md`（main）：`9c9baebe518aa527d95372ecd98e059bde667093`
  - `docs/CONTENT_STANDARD.md`（main）：`3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f`
  - `docs/SOURCE_POLICY.md`（main）：`4fed7b2841fe9034f953b455667c0907a05509ea`
  - `docs/GRAPH_SPEC.md`（main）：`c17d171a8267b0cb8a7a95bba0859608d102dfad`
  - `prompts/roles/01_SOURCE_RESEARCHER.md`（main）：`e5b877fdc56d9a1fef417a97a8f63e85c960b70e`
  - `blueprints/02-A-g0.md`（lesson/02-A）：`bef09dad0b1a9d21dbf2b0ba820f1dd525f6da15`
  - `reviews/02-A-g0-signoff-20261115.md`（lesson/02-A）：`d4ad121efc96796ea9940bb79ee509c595847536`
  - `curriculum/nodes-02.csv`（G1前）：`b8f23ba20617b9299d1dcbf6971f4f421fd58c94`
  - `sources/sources.csv`（G1前）：`d5f29769ff3f86496c946840eaf296c8beef9e98`
  - `curriculum/phase-01-architecture.md`（签收后）：`48d591fe2452a0a715e8cf56094ed4bcf6213748`
  - `reviews/PHASE-01-ARCHITECTURE-2026-10-26.md`（签收后）：`41d3e7bca0ff996cf77468255ffe87de5782d33f`
- **本次实际创建/修改文件（含路径）：**
  - 新建 `sources/02-A-g1.md`，blob SHA `392759ed00ee908d66fe99ac31a1855d60680077`。
  - 修改 `sources/sources.csv`，blob SHA `d7c7527bdaef1be36e80abf5ee1f96621facb6b5`；新增SRC-SAMR-02、SRC-TAX-01、SRC-SPC-01，并更新SRC-CSRC-01、SRC-SAMR-01、SRC-SZSE-02的访问状态。
  - 修改 `curriculum/nodes-02.csv`，blob SHA `46657bca850b7f52a2a233f694cd6647616d0e94`；只填入候选source_ids，不改稳定节点字段。
  - 新建 `reviews/02-A-g1-check.md`，blob SHA `90d40547849bb35d071b12ae4521b7ddf0944e17`。
  - 更新 `reviews/02-A-g1-readiness-check-20261116.md`，blob SHA `026168a8d7446da71e52f346828c8bedd1f2732d`。
  - 本交接单：`reviews/02-A-g1-handoff.md`（本文件自身blob SHA不在正文自引用；以GitHub当前文件元数据为准，最终SHA随本次PR提交记录保留）。
  - 架构签收同步：`curriculum/phase-01-architecture.md`、`reviews/PHASE-01-ARCHITECTURE-2026-10-26.md)，并更新PR #71说明和签收评论。
- **工具执行结果：** 文件均已通过GitHub API实际写入`lesson/02-A`或`curriculum/phase-01-architecture`分支；未合并PR，未更改仓库可见性。
- **已证实事实及来源编号：**
  - 《公司法》核心条文来源：SRC-SAMR-02；状态交叉核对：SRC-TAX-01。
  - 《证券法》效力元数据：SRC-CSRC-01；可读全文：SRC-SAMR-01。
  - 股票入门投教辅助来源：SRC-SZSE-02（搜索索引可读、网页直连超时，明确降级使用）。
  - 《公司法》生效日期/时间效力说明：SRC-SPC-01。
  - 关键定位包括《公司法》第3、4、21、23、53、102、107、142—149、194条；《证券法》第2、39条。具体主张尚未完成G2核证。
- **未核问题/假设/阻断错误：**
  1. 《公司法》第4条“认购的股份”与二级市场受让股份的教学解释需G2审慎处理。
  2. A股电子化持有/登记是否需要进入02-A，若需要须进一步读取中国结算现行规则。
  3. 持股比例的分母须明确，不可将股份数量比例泛化为全部权利比例。
  4. 普通股与类别股的关系须限于G0范围；不展开02-B具体股东权利。
  5. 《公司法》第23条法人人格否认的适用条件需避免绝对化；第54条不得直接泛化为股份有限公司股东规则。
  6. 深交所2019年投教文章存在过时/不宜沿用的票面价值表述；本轮已标注排除。
- **校验命令及结果：**
  - 回读GitHub文件：来源索引35条记录，新增3条；新增记录均为11列。
  - source_id唯一性检查：无重复。
  - 节点表：3行、每行11列；三个节点source_ids均可在sources.csv找到；node_id、assessment_id、status保持不变。
  - 读取G1报告和自检记录：G1状态与限制说明一致；未创建claim ledger、学生正文或教师答案。
  - PR状态：PR #78仍Open/Draft；未合并。CI未运行，不宣称CI通过。
- **任务门禁：** **G1通过（带明确排除项）**。来源采集/登记完成；G2尚未开始，不能把本轮结论表述为法律事实逐条核证通过。
- **下一角色、必读输入、仅允许完成的工作：**
  - 下一角色：02事实核查员（`prompts/roles/02_FACT_CHECKER.md`）。
  - 必读：本交接单、`sources/02-A-g1.md`、`sources/sources.csv`、`curriculum/nodes-02.csv`、`blueprints/02-A-g0.md`、`docs/SOURCE_POLICY.md`及角色02指令。
  - 仅允许为三个既定节点建立`sources/claim-ledgers/02-A.csv`，逐条核对主张—来源—精确条款—适用日期—支持力度—限制条件；不得写学生正文或教师答案，不得更改G0节点/题号，不得合并或公开仓库。

## 当前阶段状态

`G0-pass` → `architecture-owner-signoff-pass` → `G1-pass-with-explicit-exclusions` → `G2-not-started`。
