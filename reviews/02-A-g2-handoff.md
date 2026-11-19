# 02-A G2交接记录｜2026-11-19

## 跨对话交接单

- **对话角色/本次任务：** 02独立事实核验员；对02-A三个已签收知识节点开展G2主张—证据核验。
- **日期/课号/节点ID：** 2026-11-19；02-A；`K-02-A-01`、`K-02-A-02`、`K-02-A-03`。
- **仓库/分支/关联Issue或PR：** `qiangzhuangmeili-ui/a-share-learning-textbook`；`lesson/02-A`；Issue #77；主PR #78。
- **实际已读取文件及SHA：**
  - `prompts/roles/02_FACT_CHECKER.md`（main）：`ea6459e24e796d205780c193d6ae9c7fc4ef1a22`
  - `docs/SOURCE_POLICY.md`（main）：`4fed7b2841fe9034f953b455667c0907a05509ea`
  - `docs/PROJECT_WORKFLOW.md`（main）：`9c9baebe518aa527d95372ecd98e059bde667093`
  - `docs/GRAPH_SPEC.md`（main）：`c17d171a8267b0cb8a7a95bba0859608d102dfad`
  - `blueprints/02-A-g0.md`（lesson/02-A）：`bef09dad0b1a9d21dbf2b0ba820f1dd525f6da15`
  - `sources/02-A-g1.md`（lesson/02-A）：`392759ed00ee908d66fe99ac31a1855d60680077`
  - `sources/sources.csv`（G2前）：`d7c7527bdaef1be36e80abf5ee1f96621facb6b5`
  - `curriculum/nodes-02.csv`（G2前）：`46657bca850b7f52a2a233f694cd6647616d0e94`
  - `sources/claim-ledgers/README.md`（lesson/02-A）：`06cebf2b73e80961c87f2dd7e2761c911592ca65`
  - `templates/HANDOFF.md`（main）：已读取；按项目交接字段组织本单。
- **本次实际创建/修改文件（含路径）：**
  - 修改 `sources/sources.csv`：初始G2更新commit `af4fe073543ef4deaeed5c6fda1c863cc3d5c09a`；最终精确条文定位补充commit `fbed396ae72c813b2be25d1b1e2207335e19e892`；当前blob SHA `d4e4c026faad0cf431246342b9db659a214360e2`。
  - 修改 `curriculum/nodes-02.csv`：commit `2f64d0d7da5e5a440f83efacaf2a1924bc99aac7`；blob SHA `8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23`。
  - 新建 `sources/claim-ledgers/02-A.csv`：初始commit `927e38b576b9d73f47bff583cb2a614535695f0b`；追加一股数量单位及网络查询证明边界的commit `5cc3b75d9394bbc9433ec3870aefe831a949efd6`；G3启动前纠正5组重复claim_id的commit `4b1756da85cc9a095ee31a1d2d4feff7ab8f1b44`；当前blob SHA `4dc307a70db5c11011fd98592aec66c70dda9530`。
  - 新建 `reviews/02-A-source-review.md`：最终在`lesson/02-A`分支的最新修订commit `886ffacf8d1a39981dc00ddf28ce0bdb622fe068`；追加台账编号纠正记录的commit `53edec3183f167c7d307d8f130e408ba33a84bd4`；当前blob SHA `c5029fc48990fdf56d25db245f8afc0a5987e294`。
  - 修改 `reviews/02-A-g1-readiness-check-20261116.md`：最初G2结果更新commit `00d0e16d0a4aa335c50b7185db2adc93c5cd8db6`；随后同步角色03名称的commit `a9fe98c34a43803500643aa948e06d19cd40871a`；追加登记查询证明边界的最终commit `9df6ae1e51878486bb6dad29de5e60d57fcbb531`；补充台账编号纠正记录的commit `a9242ccca90d65f7fb2b485b9c4fab0e00ce40ef`；当前blob SHA `bcc096000041c73cd3ca001785b621dc338a5e30`。
  - 新建本交接单：`reviews/02-A-g2-handoff.md`；初始commit `cbfa36b47c4ceaa2ea3ad406f62c0c41207724ed`，角色名称同步commit `da246e71cc2e313b41364cdd59088ce593aba792`；当前SHA以GitHub回读为准。
- **工具执行结果与操作纠正：**
  - 上述最终交付均写入既有`lesson/02-A`分支，没有新建堆叠PR。
  - 曾有一次创建`reviews/02-A-source-review.md`时漏传branch参数，文件短暂写入main；随即用删除提交撤销，并在`lesson/02-A`重新创建。main分支当前读取该路径返回NOT_FOUND；main树中没有该文件。main历史保留该次添加和撤销两个提交，未更改其他课程内容、未合并PR、未发布或公开仓库。
  - PR #78保持Open/Draft；仓库保持Private。
- **已证实事实及来源编号：**
  - 公司法人财产、公司债务责任、股东权利及有限责任：SRC-SAMR-02；SRC-TAX-01交叉核对。
  - 证券形式及证券法适用：SRC-SAMR-01；SRC-CSRC-01仅作效力元数据。
  - 证券账户、登记过户和持有人名册：SRC-CSRC-08；SRC-CSDC-02。中国结算第4条明确最小数量单位为一股；第48条明确网络查询结果不作为持有证券的法律依据。
  - 法律目录快照：SRC-NPC-01。
  - 公司法施行时间及历史法律事实时间效力：SRC-SPC-01。
  - 证券登记结算规章未来修订观察：SRC-CSRC-09（立法计划不是现行规则）。
- **claim ledger内容：**
  - 44条主张—来源证据关系，42个不同claim_id，9列。
  - 支持类型：`direct_support`、`reasonable_inference`、`no_evidence`、`contradicted`。
  - 核查状态：`verified`、`qualified`、`excluded`、`rejected`。
  - 对二级市场成交价作为法定责任上限、绝对免责、股份数量比例等于全部权利比例、一股持有人等于一人公司等错误说法已排除或拒绝。
- **未核问题/假设/阻断错误：**
  1. 二级市场受让人具体出资义务与《公司法》第4条“认购的股份”的关系未作超范围解释；不把成交价当作责任上限。
  2. 名义持有人、互联互通实际权益拥有人及跨境权利行使不纳入本课核心解释。
  3. 类别股、表决权、利润分配、公司治理细节留给02-B/02-C。
  4. 第54条出资加速到期的具体适用不在02-A展开；不得直接泛化为股份有限公司股东一般规则。
  5. 来源转载许可仍未确定；G4/G7必须原创转述并继续执行版权审计。
  6. 2026年证监会立法计划提及未来研究修订登记结算办法；发布前需重新检查是否已正式公布新规。
- **校验命令及结果：**
  - source index：37条记录，source_id唯一；新增SRC-NPC-01、SRC-CSRC-09；复核并更新既有SRC-CSRC-08、SRC-CSDC-02等来源。
  - claim ledger：44条数据行，9列；所有source_id均存在于sources.csv；42个不同claim_id；五组原先一号多主张的编号冲突已修正，原主张和证据结论未改变。
  - node table：3个原有节点；source_ids全部可在sources.csv找到；node_id、objective、assessment_id、estimate_minutes、status未修改；状态仍为`planned`。
  - G2审查文件及门禁记录已从GitHub回读；main分支对应审查文件路径不存在，最终审查文件只在lesson/02-A。
  - 未创建`lessons/unit-02/02-A.md`，未创建学生答案或教师评分密钥；CI未执行，不宣称CI通过。
- **任务门禁：** **G2-pass-with-explicit-exclusions。** 三个节点的核心主张有直接证据或被明确限定为合理推论；无证据/冲突主张已排除。该结论不等于律师法律意见，也不代表G3/G4已完成。
- **下一角色、必读输入、仅允许完成的工作：**
  - 下一角色：03教学设计师（`prompts/roles/03_INSTRUCTIONAL_DESIGNER.md`，main blob SHA `7f9ed8ca216cb4104d589d4861dd5ee29e5bbcb0`）。
  - 必读：本交接单、`blueprints/02-A-g0.md`、`sources/02-A-g1.md`、`sources/claim-ledgers/02-A.csv`、`reviews/02-A-source-review.md`、`curriculum/nodes-02.csv`、`docs/CONTENT_STANDARD.md`、`docs/GRAPH_SPEC.md`及`prompts/roles/03_INSTRUCTIONAL_DESIGNER.md`（main SHA `7f9ed8ca216cb4104d589d4861dd5ee29e5bbcb0`）。
  - 仅允许将已核实主张转化为教学目标、解释顺序、假设案例、示例结构、练习任务和图示规划；保留claim/source追踪，区分法条、推论和假设。
  - 不得改动G0稳定节点/题号，不得撰写最终学生正文，不得创建学生答案或教师评分密钥，不得合并或公开仓库。

## 当前阶段状态

`G0-pass` → `architecture-owner-signoff-pass` → `G1-pass-with-explicit-exclusions` → `G2-pass-with-explicit-exclusions` → `G3-not-started`。
