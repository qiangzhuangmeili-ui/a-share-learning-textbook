# 02-A G1资料采集自检｜2026-11-18

> **结论：G1-pass with explicit exclusions。** 本文件是G1来源采集与登记自检，不是G2事实核证报告，也不代表学生教材或教师资料已完成。

## 1. 审查身份与输入基线

- 课程：02-A《股票代表什么：从持有股票到股东身份》
- Issue：[#77](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/77)
- 单课主PR：[#78](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/78)
- 工作分支：`lesson/02-A`
- G0蓝图：`blueprints/02-A-g0.md`（SHA `bef09dad0b1a9d21dbf2b0ba820f1dd525f6da15`）
- G0负责人签收：`reviews/02-A-g0-signoff-20261115.md`（SHA `d4ad121efc96796ea9940bb79ee509c595847536`）
- 节点表（G1更新前）：`curriculum/nodes-02.csv`（SHA `b8f23ba20617b9299d1dcbf6971f4f421fd58c94`）
- 项目来源政策：`docs/SOURCE_POLICY.md`（main SHA `4fed7b2841fe9034f953b455667c0907a05509ea`）
- G1角色指令：`prompts/roles/01_SOURCE_RESEARCHER.md`（main SHA `e5b877fdc56d9a1fef417a97a8f63e85c960b70e`）

## 2. G1交付物检查

| 交付要求 | 实际文件/记录 | 结果 |
|---|---|---|
| 来源卡与G1研究报告 | `sources/02-A-g1.md` | PASS |
| 来源索引增量 | `sources/sources.csv`：新增SRC-SAMR-02、SRC-TAX-01、SRC-SPC-01；重核SRC-CSRC-01、SRC-SAMR-01、SRC-SZSE-02 | PASS |
| 节点与候选来源关联 | `curriculum/nodes-02.csv`：3个稳定节点均填入候选source_ids | PASS |
| 至少3项后续研究缺口 | `sources/02-A-g1.md`第5节列出5项 | PASS |
| G1与G2职责分离 | 未创建02-A claim ledger；未声称逐条法律主张已核证 | PASS |
| 学生/教师资料隔离 | 未写学生正文、答案、评分密钥或教师资料 | PASS |
| 课程范围与节点冻结 | 3个node_id、3个assessment_id、目标、15分钟节点估时、60分钟总预算未修改 | PASS |

## 3. 来源覆盖自检

| 节点 | 主要来源 | 覆盖判断 |
|---|---|---|
| K-02-A-01 | SRC-SAMR-02、SRC-TAX-01、SRC-CSRC-01、SRC-SAMR-01、SRC-SZSE-02 | 有公司法、证券法与官方投教辅助来源；投教页直连受限，法律正文来源可读 |
| K-02-A-02 | SRC-SAMR-02、SRC-TAX-01、SRC-SZSE-02 | 有股份划分、类别股、股东名册与股票凭证条文；持股比例分母仍需G2限定 |
| K-02-A-03 | SRC-SAMR-02、SRC-TAX-01 | 有公司责任、股东责任、权利滥用、法人人格滥用及抽逃出资条文；例外适用需G2谨慎解释 |

来源状态如实区分：
- 公司法全文：官方页面直接读取；国家税务总局政策法规库标注“全文有效”作交叉核对。
- 证券法：证监会法规库状态元数据可读但正文未加载；国家市场监督管理总局官网全文用于正文定位。
- 深交所投教文章：搜索索引内容可读、网页直连超时；仅作旧版教学语言候选，不作为现行法律依据。

## 4. 关键风险与排除项

1. 不把股东持股写成对公司具体资产的直接共有。
2. 不把“有限责任”写成保本、绝对免责或“股东永远只会损失买入价”。
3. 不把公司法第54条（有限责任公司章节）直接写成股份有限公司股东的一般规则；第107条明确列举适用于股份有限公司的条文且未列第54条。
4. 不把2019年深交所投教材料中关于票面价值与持股比例的简化说法作为现行通用规则；2023年《公司法》第142条已允许无面额股。
5. 不把同一类别股份的数量比例直接等同于全部表决权、分红权或公司资产比例。
6. 不将法律来源的“已读取”误写成每条教材主张已完成G2核证。

## 5. 结构与隔离检查

- `sources/sources.csv`：新增来源ID唯一；新增来源记录具备来源政策要求的字段。
- `curriculum/nodes-02.csv`：保留原有3行、11列；node_id与assessment_id未变；source_ids均可在sources.csv中找到；status仍为`planned`。
- `sources/claim-ledgers/02-A.csv`：本轮未创建，留待G2。
- `lessons/unit-02/02-A.md`：本轮未创建。
- 教师答案/评分密钥：本轮未创建。
- PR #78：保持Open/Draft；未合并、未公开。
- 仓库：保持Private。

## 6. G1结论

**G1-pass with explicit exclusions。** 三个节点均已获得足以启动G2的官方法律来源或辅助来源；来源访问限制、旧资料时效风险、适用范围问题和后续核验缺口均已明示。

本结论只表示G1资料采集和登记交付完成。G2必须建立claim ledger，对法律主张逐条记录精确条款、来源支持类型、适用日期、解释限制和审查结论。G2完成前，任何尚未核实的法律表述不得进入学生正文。

## 7. 下一阶段交接

下一角色：**02事实核查员（02_FACT_CHECKER）**。

仅允许：
- 为`K-02-A-01/02/03`建立`sources/claim-ledgers/02-A.csv`；
- 对拟进入教材的每条法律/概念主张逐条核对来源和适用范围；
- 记录反例、适用限制、冲突和未决问题；
- 明确区分法条原文、解释性结论、教学推导和假设示例。

不得：
- 撰写学生教材正文；
- 创建学生练习答案或教师评分密钥；
- 修改G0已签收节点、题号或课程边界；
- 合并PR、创建Release、公开仓库。
