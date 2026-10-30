# 01-G G1资料研究交接记录

- 对话角色/本次任务：权威资料研究员；01-G G1来源采集与来源卡。
- 日期/课号/节点ID：2026-10-30；01-G；`K-01-G-01/02/03`。
- 仓库/分支/关联Issue或PR：`qiangzhuangmeili-ui/a-share-learning-textbook`；`lesson/01-G`；Issue #74；主PR #75（Open/Draft/未合并）。
- 实际已读取文件及SHA：见`reviews/01-G-g1-self-audit.md`；包括来源研究员Prompt、SOURCE_POLICY、SOURCE_STANDARD、sources.csv、01-F G1/G2记录，以及01-E PR #69分支`lesson/01-E@f5701e6288582ee8123b36a171e79b3acc680634`。G1交付文件当前blob SHA：`sources/01-G-g1.md@178fba94554976dbf0bc8687f74f3bce9ba15cc1`；`sources/sources.csv@e5bccb661606cd4faac898feabfe19c0c02b355f`。最新main同步提交：`5412e0082c97d81818d050b67f781a59079e310b`。
- 本次实际创建/修改文件：`sources/01-G-g1.md`；`sources/sources.csv`；`reviews/01-G-g1-self-audit.md`；`reviews/01-G-g1-handoff.md`；更新`blueprints/01-G-g0.md`、`reviews/01-G-g0-check.md`、`reviews/01-G-g0-handoff.md`及`docs/WORK_QUEUE.md`。
- 工具执行结果：远端官方网页已按来源卡记录直接读取、访问超时或附件不支持解析的状态；GitHub写入结果以PR #75文件清单和提交SHA为准。
- 已读取来源及研究支持方向（仍待G2核证）：公司独立法人财产与股东权利（SRC-SAMR-02）；银行存款/贷款业务的法律分层（SRC-SAMR-03、04）；证券市场监管、交易所、证券公司及登记结算机构职责（SRC-SAMR-01、CSRC-09、CSDC-03）；公司债券（含企业债券）的规则适用范围、法定定义及第8条风险披露边界（SRC-SAMR-02、CSRC-10；第9条另为监督/自律管理）；基金管理人、托管人、基金份额持有人与基金财产层级（SRC-SAMR-05，已补入K-01-G-01映射；ETF入门层级另见SSE-06）。
- 未核问题/假设/阻断错误：审查者指出第222号令适用范围和K-01-G-02二级市场来源映射为G1阻断项；作者侧已在来源卡、索引和映射表补正第11/78条及二级市场逐类来源，另已冻结01-A/01-B/01-E版本并明确ETF的有限验收边界，仍待原审查者复核签收。风险承担主体/损失机制候选框架已加入来源研究报告第5.4节，但具体机制仍须G2逐条补证；G03考核时间和作品边界在G3前完成。风险分类承担主体/损失机制须在G2完成前补证；G03 30分钟考核与作品边界须在G3澄清。直接融资/间接融资定义仍需G2结合冻结版01-A/01-B复核；普通二级市场交易通常不构成发行人新增融资属于综合推论；股东与公司具体资产关系、存款人与银行债权关系、ETF份额与底层资产关系需限定措辞；01-E原始编纂PR #69仍为Draft，但Private学生学习版v1.0.0已归档；部分深交所种子页面直连失败；证监会2012年风险收益投教页不作为证据；2015年风险类型投教页仅作一般概念；来源许可多数未确定。
- 校验命令及结果：sources.csv解析为45条数据记录、11列；source_id无重复；URL字段全部非空。PR base已刷新至最新main `918bb884`；GitHub PR文件列表为8条，均为01-G分支独有文件（4个G0文件、4个G1文件）。来源卡blob SHA `178fba94554976dbf0bc8687f74f3bce9ba15cc1`、来源索引blob SHA `e5bccb661606cd4faac898feabfe19c0c02b355f`、自检记录blob SHA `7434ea08085f3f918e57f45b603b58f0da431a65`均已从GitHub远端读取核对；本交接记录本身不在文件内自引用SHA。Actions已触发但未执行验证步骤：run `41042581261`的job无runner且steps为空；同步后run `41046398762`及最新HEAD run `41047787307`的`structure` job均failure、steps为空且日志不可读取；CI状态为`CI-not-executed / validation inconclusive`，不宣称CI通过。
- 任务门禁：**独立审查已返回暂不签署G1-Pass；作者侧P0及三项P1修订已完成，等待原审查者复审。当前仍不是G1-Pass。** G2尚未启动。
- 下一角色、必读输入、仅允许完成的工作：由原独立审查者复核`sources/01-G-g1.md`、`sources/sources.csv`、本自检记录及本次审查回应；确认第222号令第1—2、11、78条的适用范围、K-01-G-02二级市场映射、01-A/01-B/01-E冻结版本和ETF验收边界。只有审查者明确签署G1-Pass后，才由`prompts/roles/02_FACT_CHECKER.md`开展G2原子主张核证。G2在完成前须补齐风险承担主体和损失机制；G3须处理G03时间/作品边界。G2只建立claim ledger、核对原文定位与支持类型，不写学生教材、不制作答案、不改稳定节点ID、不将PR #75合并至main、不公开仓库。
