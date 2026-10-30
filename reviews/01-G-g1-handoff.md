# 01-G G1资料研究交接记录

- 对话角色/本次任务：权威资料研究员；01-G G1来源采集与来源卡。
- 日期/课号/节点ID：2026-10-30；01-G；`K-01-G-01/02/03`。
- 仓库/分支/关联Issue或PR：`qiangzhuangmeili-ui/a-share-learning-textbook`；`lesson/01-G`；Issue #74；主PR #75（Open/Draft/未合并）。
- 实际已读取文件及SHA：见`reviews/01-G-g1-self-audit.md`；包括来源研究员Prompt、SOURCE_POLICY、SOURCE_STANDARD、sources.csv、01-F G1/G2记录，以及01-E PR #69分支`lesson/01-E@f5701e6288582ee8123b36a171e79b3acc680634`。G1交付文件当前blob SHA：`sources/01-G-g1.md@ebb8e26efd083964288461cb62dcc54029cd6448`；`sources/sources.csv@ab43844f6e6f8d24fe7ac475edf5cdb9450c05cf`。最新main同步提交：`5412e0082c97d81818d050b67f781a59079e310b`。
- 本次实际创建/修改文件：`sources/01-G-g1.md`；`sources/sources.csv`；`reviews/01-G-g1-self-audit.md`；`reviews/01-G-g1-handoff.md`；更新`blueprints/01-G-g0.md`、`reviews/01-G-g0-check.md`、`reviews/01-G-g0-handoff.md`及`docs/WORK_QUEUE.md`。
- 工具执行结果：远端官方网页已按来源卡记录直接读取、访问超时或附件不支持解析的状态；GitHub写入结果以PR #75文件清单和提交SHA为准。
- 已读取来源及研究支持方向（仍待G2核证）：公司独立法人财产与股东权利（SRC-SAMR-02）；银行存款/贷款业务的法律分层（SRC-SAMR-03、04）；证券市场监管、交易所、证券公司及登记结算机构职责（SRC-SAMR-01、CSRC-09、CSDC-03）；公司债券（含企业债券）的规则适用范围、法定定义及第8条风险披露边界（SRC-SAMR-02、CSRC-10；第9条另为监督/自律管理）；基金管理人、托管人、基金份额持有人与基金财产层级（SRC-SAMR-05，已补入K-01-G-01映射；ETF入门层级另见SSE-06）。
- 未核问题/假设/阻断错误：直接融资/间接融资的当前教材定义需G2结合01-A/01-B复核；二级市场交易通常不构成发行人新增融资属于综合推论；股东与公司具体资产关系、存款人与银行债权关系、ETF份额与底层资产关系需限定措辞；01-E原始编纂PR #69仍为Draft，但Private学生学习版v1.0.0已归档于main/finished-lessons/01-E；部分深交所种子页面直连失败；证监会2012年风险收益投教页本轮直连失败，仅搜索摘要可见，不作为证据；证监会2015年风险类型投教页可直读，但仅作一般概念；来源许可多数未确定。
- 校验命令及结果：sources.csv解析为45条数据记录、11列；source_id无重复；URL字段全部非空。PR初始base SHA未刷新时文件列表曾返回40条路径；将PR base刷新至最新main `918bb884`后，GitHub PR文件列表恢复为8条，均为01-G分支独有文件（4个G0文件、4个G1文件）；逐路径SHA核对确认其余main归档文件未被01-G改写。来源卡blob SHA `ebb8e26efd083964288461cb62dcc54029cd6448`、来源索引blob SHA `ab43844f6e6f8d24fe7ac475edf5cdb9450c05cf`、自检记录blob SHA `dd897edb6241eeee8fb206a66716250c21360d75`均已从GitHub远端读取核对；本交接记录本身不在文件内自引用SHA。Actions已触发但未执行验证步骤：run `41042581261`的job无runner且steps为空；同步后run `41046398762`及最新HEAD run `41047787307`的`structure` job均failure、steps为空且日志不可读取；CI状态为`CI-not-executed / validation inconclusive`，不宣称CI通过。
- 任务门禁：**G1研究候选稿已完成，独立审查待办；当前不是G1-pass。** G2尚未启动。
- 下一角色、必读输入、仅允许完成的工作：先由独立审查者复核`sources/01-G-g1.md`、`sources/sources.csv`及本自检记录；G1通过后由`prompts/roles/02_FACT_CHECKER.md`开展G2原子主张核证。G2只建立claim ledger、核对原文定位与支持类型，不写学生教材、不制作答案、不改稳定节点ID、不将PR #75合并至main、不公开仓库；本次main同步仅更新`lesson/01-G`分支。
