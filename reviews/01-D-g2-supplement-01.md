# 01-D｜G2补证补充与定向复审记录

- **日期**：2026-10-24
- **关联**：[Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66) / [Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)
- **触发原因**：复核者对初版28条claim及其报告提出“暂不通过G2”的意见，理由是G0核心知识未完全映射到claim/source；同时要求修正来源卡目录计数，并将流动性与价格风险分开。
- **状态**：`supplemental-evidence-added / targeted-review-pending / G2-not-approved`

## 1. 按复审意见逐项修复

| 复审问题 | 本轮改动 | 对应位置 |
|---|---|---|
| 人民币现钞与银行活期存款缺少明确主张 | 新增CL-01-D-029和CL-01-D-030；分别使用《人民币管理条例》第2、3条与《商业银行法》第2、29、33条。存款“请求权”被明确标注为法条支持下的教学性法律关系总结。 | `sources/claim-ledgers/01-D.csv`；`SRC-RMB-REG-01.md`；`SRC-COMM-BANKLAW-01.md` |
| 普通股权益性质与股东权利没有直接核验 | 新增CL-01-D-031和CL-01-D-032；使用《公司法》第4条、第116条及第142—147条，结合深交所股票定义和债券投教作权益/债权区别。 | `SRC-COMPANY-LAW-01.md`；claim ledger |
| 国债与普通公司债债权性质没有明确映射 | 新增CL-01-D-033和CL-01-D-034；使用财政部国债管理说明、储蓄国债管理办法、证监会公司债券发行与交易管理办法第2条及公司债券投资者教育原文。 | `SRC-MOF-TREASURY-01.md`；`SRC-MOF-SAVINGSBOND-01.md`；`SRC-CSRC-CORPBOND-RULE-01.md`；`SRC-CSRC-CORPBOND-FAQ-01.md` |
| 缺少学习目标覆盖矩阵 | 新增每个G0节点—知识点—claim_id—source_id的覆盖表。blocked反面命题不作为正面证据计数。 | `reviews/01-D-coverage-matrix.md` |
| 来源卡目录计数与访问状态不一致 | README现按实际列出的卡片数量更新；两张深交所债券候选卡继续明确标为unverified。 | `sources/cards/01-D/README.md` |
| 流动性与价格风险可能混为一谈 | 新增CL-01-D-035；使用证监会公司债券投教第10问区分流动性风险、估值波动风险和到期偿付风险。 | claim ledger；coverage matrix |

## 2. 新增主张及来源

| Claim ID | 主张主题 | Source ID | 处置 |
|---|---|---|---|
| CL-01-D-029 | 人民币现钞为依法发行的纸币和硬币 | SRC-RMB-REG-01 | `supported-with-scope`；不等同于会计现金等价物定义 |
| CL-01-D-030 | 银行活期存款与现钞的持有形式区别 | SRC-COMM-BANKLAW-01；SRC-RMB-REG-01 | `supported-with-scope`；“对银行请求权”是法律关系的教学性总结，不代表零风险 |
| CL-01-D-031 | 股票证明股份且股东依法享有股东权利 | SRC-COMPANY-LAW-01；SRC-SZSE-02 | `supported-with-scope`；具体权利受法律及公司章程约束 |
| CL-01-D-032 | 普通股按权益类分析而非债权工具 | SRC-COMPANY-LAW-01；SRC-SZSE-02；SRC-CSRC-BOND-INTRO-01 | `supported-with-scope`；不得保证分红或资本增值 |
| CL-01-D-033 | 国债属于中央政府举债融资工具 | SRC-MOF-TREASURY-01；SRC-MOF-SAVINGSBOND-01 | `supported-with-scope`；债权记录细节只直接适用于凭证式储蓄国债 |
| CL-01-D-034 | 公司债券持有人与发行人形成债权债务关系 | SRC-CSRC-CORPBOND-RULE-01；SRC-CSRC-CORPBOND-FAQ-01；SRC-CSRC-BOND-INTRO-01 | `supported-with-scope`；约定还本付息不等于保证实际履约 |
| CL-01-D-035 | 将流动性风险与估值波动、到期偿付风险分开 | SRC-CSRC-CORPBOND-FAQ-01；SRC-SZSE-02；SRC-CSRC-BOND-STRATEGY-01 | `supported-with-scope`；属于入门分析框架，不作为唯一法定风险分类 |

## 3. 本轮实际打开的新增原始官方资料

1. 《中华人民共和国人民币管理条例》：国家市场监督管理总局托管全文，第2、3条；页面所载2018-03-19修订文本。  
   https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2023/art_b133589d1e1c4d3ea6ac7929c23839f3.html
2. 《中华人民共和国商业银行法》：国家市场监督管理总局全文，第2、29、33条；页面所载2015-08-29第二次修正文本。  
   https://www.samr.gov.cn/zw/zfxxgk/fdzdgknr/bgt/art/2023/art_35aff5bda2374572b8eb87cafcd1541a.html
3. 《中华人民共和国公司法》：中国人大网原文转载全文，第4、116、142—147条；2023-12-29修订、2024-07-01施行。  
   https://www.ncsti.gov.cn/zcfg/flfg/202401/t20240102_146197.html
4. 财政部《国债管理》：正文首段说明国债为中央政府按有借有还的信用原则筹集资金的方式；历史统计不用于当前市场结论。  
   https://www.mof.gov.cn/zhuantihuigu/czjbqk1/czgl/201405/t20140505_1075218.htm
5. 《储蓄国债（凭证式）管理办法》：中国人民银行与财政部制定，财政部发布，第2、8、12—13条。  
   https://www.mof.gov.cn/zhengwuxinxi/caizhengxinwen/202102/t20210201_3652167.htm
6. 《公司债券发行与交易管理办法》：中国证监会，第2条；2021-02-26修订文本。  
   https://www.csrc.gov.cn/csrc/c106256/c1653917/content.shtml
7. 证监会湖北监管局《公司债券业务知识问答》：第1、10、11问；只使用债权关系及风险分类，不使用其中旧的准入或发行制度细节。  
   https://www.csrc.gov.cn/hubei/c105451/c1292865/content.shtml

## 4. 来源卡目录计数修正

- 目录现有来源卡：25张。
- 其中记录已打开并阅读所列定位的卡片：23张。
- 仍标记`unverified`的两张：`SRC-SZSE-05`和`SRC-SZSE-03`；原始页面本轮超时，未被用于本轮新增核心结论。
- `sources/sources.csv`现有34条来源记录。源索引条目数不等于目录卡片数量，因为旧的seed sources中有部分索引条目不在本课卡片目录。

## 5. 风险边界与复核范围

- 现钞/存款、普通股权利、国债/公司债债权性质和流动性/价格风险区分已各有明确claim与source映射。
- “普通股归为权益类”属于本课资产分类框架；不得宣称它是公司法中的法定资产分类术语。
- “存款是对银行的请求权”属于对商业银行法定义务的教学性法律关系总结；不得等同于无风险或所有银行产品均为存款。
- 储蓄国债规则只对凭证式储蓄国债直接适用；不能泛化其提前兑取或流动性细节。
- 公司债券约定还本付息是债务义务，不是实际偿付保证。
- 流动性是变现条件/交易成本等分析维度；不得把“本金相对稳定”当作其定义，也不得把个别ETF的T+0、T+1或到账安排写成永久通用规则。
- 原28条claim及六条blocked反面命题保持原状态；本轮只新增7条claim和来源映射，不为让台账看起来全部通过而解除任何阻断。

## 6. 定向复审请求与门禁

请复核者只检查：
1. CL-01-D-029至CL-01-D-035及其原文定位；
2. `reviews/01-D-coverage-matrix.md`是否完整覆盖G0三个冻结节点；
3. `sources/cards/01-D/README.md`计数与访问状态；
4. 结构校验结果与source_id引用完整性。

**当前判定仍是G2退回补充、待定向复审。** 本补充报告不构成G2通过，也不授权开始G4写作。PR #67继续保持Draft、未合并；仓库保持Private。



## 后续阶段决定（2026-10-24；覆盖本补充报告形成时的待复审状态）

用户随后明确确认G2已通过，并授权推进G3。故本报告中的G2-not-approved / targeted-review-pending只描述本报告形成时的状态。当前阶段决定记录于reviews/01-D-g2-editor-signoff.md；G3蓝图见blueprints/01-D-g3.md。此更新不改变本报告中的证据边界，也不解除任何blocked主张。
