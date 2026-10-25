# 跨对话交接单

- **对话角色/本次任务**：角色02事实核验；完成01-D现有主张台账的逐条核验、补齐流动性来源缺口、形成正式报告与交接记录。
- **日期/课号/节点ID**：2026-10-24；01-D；`K-01-D-01`、`K-01-D-02`、`K-01-D-03`。
- **仓库/分支/关联Issue或PR**：`qiangzhuangmeili-ui/a-share-learning-textbook` / `lesson/01-D` / [Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66) / [Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)。
- **实际已读取文件及SHA（无法获取写未知）**：
  - `prompts/roles/02_FACT_CHECKER.md` — `ea6459e24e796d205780c193d6ae9c7fc4ef1a22`
  - `docs/SOURCE_POLICY.md` — `4fed7b2841fe9034f953b455667c0907a05509ea`
  - `docs/PROJECT_WORKFLOW.md` — `9c9baebe518aa527d95372ecd98e059bde667093`
  - `docs/HANDOFF_PROTOCOL.md` — `44090d51a18b9cfd82d342f740e53ea58038731e`
  - `templates/HANDOFF.md` — 本轮实际读取；创建交接时模板SHA未另记录
  - `sources/claim-ledgers/01-D.csv` — `45f6f973bce06965168f33541e2162e709b21068`
  - `sources/sources.csv` — `908b39b2ce886837e7c89161799cfb6eed535e43`
  - `reviews/01-D-source-review.md` — `09250cb7f7d9e6bdc19b26dab64fb4a0ac1cfe03`
  - `sources/cards/01-D/SRC-NPCSC-FUNDLAW-01.md` 已更新；其最终blob SHA可在后续回读确认。
  - `docs/WORK_QUEUE.md` 已更新；其最终blob SHA可在后续回读确认。
- **本次实际创建/修改文件（含路径）**：
  - 创建：`reviews/01-D-source-review.md`（28条逐项结论、原始来源链接、动态规则和产品特定边界、阶段结论）。
  - 创建：`reviews/01-D-g2-handoff.md`（本文件）。
  - 修改：`sources/claim-ledgers/01-D.csv`（CL-028补入深交所股票流动性条件及上交所ETF FAQ证据；CL-025限缩为中国法域来源；其余反面命题明确阻断）。
  - 修改：`sources/cards/01-D/SRC-NPCSC-FUNDLAW-01.md`（补充中国证监会法规数据库“现行有效”状态交叉核对）。
  - 修改：`sources/sources.csv`（更新基金法现行状态交叉核查备注）。
  - 修改：`reviews/01-D-g1-handoff.md`（保留原始G1交接，并追加G2实际进展）。
  - 修改：`docs/WORK_QUEUE.md`（更新B线01-D真实状态）。
- **工具执行结果（若未真实提交，明确写未提交）**：以上G2文件已实际提交至GitHub的`lesson/01-D`分支；PR #67仍open/draft/unmerged，仓库保持Private。此交接文件提交后，PR head会继续前进，最终head需再次远端回读。
- **已证实事实及来源编号**：
  - CL-001/002：基金法第3、5条；证监会法规数据库条目标注现行有效、最近修正2015-04-24（截至2026-10-24）。
  - CL-003/023：证监会第104号令第4条、第15—29条；2026-10-09修订公告仍明确为征求意见程序，反馈截止2026-11-08。
  - CL-015/016：司法部《存款保险条例》第2、4、5条，最高偿付限额50万元并允许依法调整。
  - CL-005/007/010/012/014/024：上交所ETF基础、股票ETF、债券ETF、黄金ETF、货币ETF、分类与FAQ页面，已对具体范围及动态交易规则加限制。
  - CL-008/009/028：深交所《揭开股票的神秘面纱》第1—3问，明确股票收益不确定且流动性描述有条件；上交所FAQ明确ETF按市场价格交易、申赎依合同办理、债券ETF场内价格与场外净值机制不同。
  - CL-027：证监会天津监管局债券投教页支持债券可能有利息与价差收益，并提示信用/价格风险；不等于保证收益。
- **未核问题/假设/阻断错误**：
  - CL-011、013、019、020、021、022为被明确否决的反面命题，不能写入学生教材作为正确结论；若作为错误示例，须在题目中清楚标示为待判断而非事实。
  - 2026-10-09修订稿最终是否在后续出台，须在G7发行前复核。
  - 具体ETF的持仓、交易/申赎、价格偏离、实物权利须依具体产品文件与现行交易所规则核对；本课不使用T+0/T+1等动态规则作通用事实。
  - 来源可访问不等于取得全文转载/翻译许可；只使用原创概述与必要链接。
  - 当前会话此前参与G1及台账创建，故本报告不是独立第二审稿上下文的签署；总编辑或独立复核签收待办。
- **校验命令及结果**：对GitHub远端CSV执行读取后JS结构扫描（不是CI）：claim ledger 28条、28个唯一claim_id、每条9列；source index 27条、27个唯一source_id、每条11列；所有claim引用的source_id均存在。最新Actions显示failure且无可用steps，失败原因未证实，不宣称CI通过。
- **任务门禁**：`G2-claim-review-draft-complete / editor-and-independent-signoff-pending`。28条主张均有明确处置；CL-028证据缺口已补。尚未正式标记G2通过。
- **下一角色、必读输入、仅允许完成的工作**：总编辑/独立复核者先读本交接单、`reviews/01-D-source-review.md`、最新`sources/claim-ledgers/01-D.csv`及`sources/sources.csv`；签收或列出具体异议。获签收后角色03/06可推进G3教学蓝图与目标—证据—案例—练习对齐。禁止直接跳入G4、禁止将教师答案写入学生仓库、禁止合并或公开PR。


## 2026-10-24补证复审状态更新（优先于上文初审快照）
- 复审者退回G2，原因是初版28条claim未映射G0要求的现钞/存款、普通股权利、国债/公司债债权性质等全部核心知识。已采纳并补证，不将原报告“G2 draft complete”视为最终放行。
- 当前claim ledger：35条数据记录、35个唯一claim_id、每条9列；当前source index：34条数据记录、34个唯一source_id、每条11列。新claim为CL-01-D-029至CL-01-D-035。
- 新增7张来源卡：SRC-RMB-REG-01、SRC-COMM-BANKLAW-01、SRC-COMPANY-LAW-01、SRC-MOF-TREASURY-01、SRC-MOF-SAVINGSBOND-01、SRC-CSRC-CORPBOND-RULE-01、SRC-CSRC-CORPBOND-FAQ-01。
- 新增`reviews/01-D-coverage-matrix.md`逐行映射G0的三个冻结节点；新增`reviews/01-D-g2-supplement-01.md`记录复审意见、补证和定向复核范围；`sources/cards/01-D/README.md`已修正目录卡片计数与访问状态。
- 当前G2状态：`G2-returned-for-evidence-coverage / targeted-review-pending`。不得写成G2通过，不得进入G4；PR #67继续Draft、未合并，仓库Private。
- 本轮来源页面的具体定位和限制见补充报告；所有新source_id须在提交后再次结构校验。复核者只需定向检查新增7条claim、覆盖矩阵及README计数，无须机械重审初审全部28条。

## 2026-10-24补证产物SHA快照（本节覆盖上文初审时的旧SHA）

以下SHA在远端重新读取后核验，供定向复审锁定输入：

- `sources/claim-ledgers/01-D.csv` — `da7a9de0553fb1c6a7db26dea08571dffed163af`（35条claim）
- `sources/sources.csv` — `546c79cd109d62e911b8294e13ba20e8c22b2a5f`（34条source）
- `sources/cards/01-D/README.md` — `abcd5a0871d21564ebf3a9d6666d91a7a3653576`（25张卡；23张已核验所列定位；2张unverified）
- `sources/cards/01-D/SRC-RMB-REG-01.md` — `da96c5e987327b5beb017597e0daa764ed04fd9d`
- `sources/cards/01-D/SRC-COMM-BANKLAW-01.md` — `d6d23f05818dd14f6e10ed3077832a6c9f3960cc`
- `sources/cards/01-D/SRC-COMPANY-LAW-01.md` — `e1472b47bb63aafce934bb628ea6b7b4ab09b41c`
- `sources/cards/01-D/SRC-MOF-TREASURY-01.md` — `361b57ce45a95024284b8fb46c7ec6d05f084fbe`
- `sources/cards/01-D/SRC-MOF-SAVINGSBOND-01.md` — `4f8bec743deba5c7bb0a1d09c5da3fc2379ba894`
- `sources/cards/01-D/SRC-CSRC-CORPBOND-RULE-01.md` — `8a8c57985aebfd228c5f153302adb762bab017a8`
- `sources/cards/01-D/SRC-CSRC-CORPBOND-FAQ-01.md` — `1d21a2e1bf3144b72213fb213d7386088983c7da`
- `reviews/01-D-coverage-matrix.md` — `094f2dfe15a5c527e0492ee1471417ad1c9c997e`
- `reviews/01-D-g2-supplement-01.md` — `40c40c841ea60710ca9fc751ca137b6b4cf99bbb`
- `reviews/01-D-source-review.md` — `2ba752e4e4d361b93616136d83a26dff5d40e49b`
- `docs/WORK_QUEUE.md` — `f1d1c3287443188d0cdc70fb09848a8cb5127637`

结构校验结果：35条claim、35个唯一claim_id、每行9列；34条source、34个唯一source_id、每行11列；全部claim引用均可在source index找到；覆盖矩阵中引用的claim_id与source_id均存在；README目录列出25张来源卡，明确标记两张未核实卡片。该校验是读取远端内容后的结构检查，不是CI通过证明。

**当前门禁**：`G2-returned-for-evidence-coverage / targeted-review-pending`。以上SHA是复审输入快照；本交接文件本身随后更新，其新SHA应以远端回读为准。



## 2026-10-24用户确认G2通过与G3启动（覆盖上文历史待复核状态）

- 用户在项目对话中明确确认G2已通过并要求进入下一阶段；据此记录G2已通过，进入G3。该记录不虚构独立审稿人姓名，也不声称存在额外的GitHub正式APPROVE审查事件。
- 签收记录：reviews/01-D-g2-editor-signoff.md。
- G3蓝图：blueprints/01-D-g3.md；G3交接：reviews/01-D-g3-handoff.md。
- 当前状态：G2-approved-by-user-confirmation / G3-blueprint-draft-complete / G3-editor-review-pending / G4-not-started。
