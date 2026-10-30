# 01-G G1资料研究交接记录

- 对话角色/本次任务：权威资料研究员；01-G G1来源采集与来源卡。
- 日期/课号/节点ID：2026-10-30；01-G；`K-01-G-01/02/03`。
- 仓库/分支/关联Issue或PR：`qiangzhuangmeili-ui/a-share-learning-textbook`；`lesson/01-G`；Issue #74；主PR #75（Open/Draft/未合并）。
- 实际已读取文件及SHA：见`reviews/01-G-g1-self-audit.md`；包括来源研究员Prompt、SOURCE_POLICY、SOURCE_STANDARD、sources.csv、01-F G1/G2记录，以及01-E PR #69分支`lesson/01-E@f5701e6288582ee8123b36a171e79b3acc680634`。G1交付文件当前blob SHA：`sources/01-G-g1.md@ba492a4c12536af774a67b9be841a3469b9ab9c5`；`sources/sources.csv@6e2a9d1b9973bf727b0eb42aa66e5f4f6aeab634`。最新main同步提交：`5412e0082c97d81818d050b67f781a59079e310b`。
- 本次实际创建/修改文件：`sources/01-G-g1.md`；`sources/sources.csv`；`reviews/01-G-g1-self-audit.md`；`reviews/01-G-g1-handoff.md`；更新`blueprints/01-G-g0.md`、`reviews/01-G-g0-check.md`、`reviews/01-G-g0-handoff.md`及`docs/WORK_QUEUE.md`。
- 工具执行结果：远端官方网页已按来源卡记录直接读取、访问超时或附件不支持解析的状态；GitHub写入结果以PR #75文件清单和提交SHA为准。
- 已读取来源及研究支持方向（仍待G2核证）：公司独立法人财产与股东权利（SRC-SAMR-02）；银行存款/贷款业务的法律分层（SRC-SAMR-03、04）；证券市场监管、交易所、证券公司及登记结算机构职责（SRC-SAMR-01、CSRC-09、CSDC-03）；公司债券（含企业债券）的规则适用范围、法定定义及第8条风险披露边界（SRC-SAMR-02、CSRC-10；第9条另为监督/自律管理）；第11条区分可转换与可交换公司债券，后者的发行主体为相关股东主体；第54/65/80条定位已补齐；第78条现行222号令为“证券交易场所”，旧180号令曾用“债券交易场所”，不得混用；基金管理人、托管人、基金份额持有人与基金财产层级（SRC-SAMR-05；K-01-G-01另映射SRC-SSE-06 ETF入门层级）。
- 未核问题/假设/阻断错误：审查者指出第222号令适用范围和K-01-G-02二级市场来源映射为G1阻断项；作者侧已在来源卡、索引和映射表补正第11/78条及二级市场逐类来源，另已冻结01-A/01-B/01-E版本并明确ETF的有限验收边界，仍待原审查者复核签收。风险承担主体/损失机制候选框架已加入来源研究报告第5.4节，但具体机制仍须G2逐条补证；G03考核时间和作品边界在G3前完成。风险分类承担主体/损失机制须在G2完成前补证；G03 30分钟考核与作品边界须在G3澄清。直接融资/间接融资定义仍需G2结合冻结版01-A/01-B复核；普通二级市场交易通常不构成发行人新增融资属于综合推论；股东与公司具体资产关系、存款人与银行债权关系、ETF份额与底层资产关系需限定措辞；01-E原始编纂PR #69仍为Draft，但Private学生学习版v1.0.0已归档；部分深交所种子页面直连失败；证监会2012年风险收益投教页不作为证据；2015年风险类型投教页仅作一般概念；来源许可多数未确定。
- 校验命令及结果：sources.csv解析为45条数据记录、11列；source_id无重复；URL字段全部非空。K-01-G-01已增加SRC-SSE-06，K-01-G-02已增加SRC-CSRC-07；对应`curriculum/nodes-01.csv`与`curriculum/lesson-map-01.csv`已同步；三节点已移除不再采用的`SRC-SZSE-02`、`SRC-SZSE-04`，最终blob SHA见本交接记录本轮更新。PR base已刷新至最新main `918bb884`；GitHub PR文件列表为10条，均为01-G分支独有文件（4个G0文件、6个G1文件）；本轮仅更新既有文件，不新增文件。来源卡blob SHA `ba492a4c12536af774a67b9be841a3469b9ab9c5`、来源索引blob SHA `6e2a9d1b9973bf727b0eb42aa66e5f4f6aeab634`、自检记录blob SHA `c48a5c4126be08ae3605712d0fc11bef9b05f506`均已从GitHub远端读取核对；节点/课程映射blob SHA：`curriculum/nodes-01.csv@35e65cefca4b2bf91d568af3c245ce741b46531f`；`curriculum/lesson-map-01.csv@91cccefab4093b9ed79bb12a23521dda39dab0be`。Actions最新已知run `41066935502`对应最后一次课程/映射内容HEAD `045bbb78be9b7f7faf5d1e4e9f8c43b84cccba64`，`structure` job为failure且steps为空；未发现实际验证步骤执行。CI状态为`CI-not-executed / validation inconclusive`，不宣称CI通过。
- 任务门禁（状态更新2026-10-30）：**项目负责人已正式签署G1-Pass with explicit exclusions；G2已启动并完成第一批原子主张核证。** G2尚未通过，G3未启动。此前“等待复审/仍非G1-Pass”是签收前历史记录，以本节为准。风险表仍为待G2逐项核证的候选结构；G03时间/作品边界留待G3处理。
- 下一角色：事实核证员。必读输入：prompts/roles/02_FACT_CHECKER.md、docs/SOURCE_POLICY.md、docs/SOURCE_STANDARD.md、sources/01-G-g1.md、sources/sources.csv、sources/claim-ledgers/01-G.csv、reviews/01-G-g2-claim-verification.md。仅继续核证G0冻结节点的原子主张，补充风险承担主体/损失机制的证据边界；不得对待补证或排除项强行下结论。G03时间与作品边界留待G3。G2只建立/维护claim ledger、核对原文定位与支持类型，不写学生教材、不制作答案、不改稳定节点ID、不将PR #75合并至main、不公开仓库。


### 三节点来源映射清理（本轮）

- `K-01-G-01`：`SRC-IMF-02;SRC-SSE-06`。
- `K-01-G-02`：`SRC-IMF-02;SRC-CSRC-07`。
- `K-01-G-03`：`SRC-IMF-02`。
- 已从三个节点的`curriculum/nodes-01.csv`及对应`curriculum/lesson-map-01.csv`记录中移除`SRC-SZSE-02`、`SRC-SZSE-04`；不新增来源、不改变稳定节点ID、课时或G0范围。

### 最后一次小范围清理的核验快照（2026-10-30）

- 课程/映射内容HEAD：`045bbb78be9b7f7faf5d1e4e9f8c43b84cccba64`。
- `curriculum/nodes-01.csv@35e65cefca4b2bf91d568af3c245ce741b46531f`。
- `curriculum/lesson-map-01.csv@91cccefab4093b9ed79bb12a23521dda39dab0be`。
- 三节点来源：G01=`SRC-IMF-02;SRC-SSE-06`；G02=`SRC-IMF-02;SRC-CSRC-07`；G03=`SRC-IMF-02`；`SRC-SZSE-02`、`SRC-SZSE-04`已从三个节点及对应课程映射移除。
- PR #75：Open/Draft、未合并；changed files=10；base=`918bb884e7c9cb8fc3e60e05df87f7945018f0e0`。
- Actions run `41066935502`：completed/failure；`structure` job steps为空；状态为`CI-not-executed / validation inconclusive`。
- 本轮未扩展来源搜集范围，未修改G0范围、课时或稳定节点ID。

### G1-Pass签收与G2启动（2026-10-30）

- 项目负责人确认G1-Pass with explicit exclusions；签收记录：reviews/01-G-g1-signoff.md。
- G2第一批文件：sources/claim-ledgers/01-G.csv、reviews/01-G-g2-claim-verification.md、reviews/01-G-g2-self-audit.md、reviews/01-G-g2-handoff.md。
- 第一批仅核证既有G1来源；不增加sources/sources.csv记录。当前G2为进行中，不得宣称G2-pass；G3不得提前启动。


## 当前状态补充（2026-10-30）

项目负责人已签署G1-Pass with explicit exclusions，签收记录见reviews/01-G-g1-signoff.md。G2第一批已启动，当前为G2-in-progress，尚未G2-pass；具体交付见sources/claim-ledgers/01-G.csv和reviews/01-G-g2-claim-verification.md。早期段落中的“等待G1复审”是历史状态快照，以签收记录和本补充为准。
