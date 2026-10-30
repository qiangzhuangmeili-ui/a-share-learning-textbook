# 01-G｜G2第一批定向自检记录

- 日期：2026-10-30
- 状态：**G2-in-progress；不宣告G2-pass。**
- G1：项目负责人已签署G1-Pass with explicit exclusions。
- 主PR：[#75](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/75)

## 实际读取的项目规则与前置记录

| 文件 | 用途 |
|---|---|
| prompts/roles/02_FACT_CHECKER.md | G2角色边界与claim ledger交付要求 |
| docs/SOURCE_POLICY.md、docs/SOURCE_STANDARD.md | 来源优先级、claim字段、证据与推论纪律 |
| sources/claim-ledgers/README.md | 9列台账结构 |
| sources/01-G-g1.md、sources/sources.csv | G1来源卡、主张范围、source_id和精确定位 |
| blueprints/01-G-g0.md | G0冻结节点与课时边界 |
| reviews/01-F-g2-claim-verification.md | 跨课程核证格式及排除项参考 |

## 本批核验

- 台账：43条claim-source映射、34个原子主张ID、9列；CSV解析结构通过。
- 已直接复核公司法、商业银行法、民法典、基金法、证券法、证券交易所管理办法、证监会令第222号、中国结算公司概况、上交所ETF投教页，以及G1登记的IMF/证监会投教材料。
- 不新增或重编号sources/sources.csv中的source_id；不扩大来源搜集范围。
- 不修改G0范围、60分钟预算、稳定节点ID K-01-G-01/02/03。
- 未创建学生教材、学生正式题面、教师答案或评分密钥。

## 继续核证事项

1. IMF页面出版日期元数据未在当前页面显示；只用于一般概念。
2. 流动性风险的折价/等待时间机制尚未获得直接支持。
3. 价格下跌与已实现/未实现损益区分尚未获得来源直接支持。
4. 经营/财务风险向股东/债权人传导须拆分具体路径。
5. 股东与公司资产、ETF份额与底层证券的区分属于法律结构解释。
6. 普通二级市场交易结论继承01-F CL-01-F-02-A2的限定支持＋综合推论。
7. 风险概率、回收率、损失上限及产品风险等级排除。

**自检结论：第一批结构和定位记录可继续迭代；G2尚未通过。**


## GitHub状态快照（2026-10-30）

- 最新分支HEAD：d7d9a6f4d2365d6e2d3fba8af39046df9b183394；PR #75 head与分支HEAD一致。
- PR #75：Open/Draft、未合并；GitHub changed-files接口返回15个文件；base为main@918bb884e7c9cb8fc3e60e05df87f7945018f0e0。
- 最新Actions run：41077540731，对应上述HEAD；workflow completed/failure，structure job steps为空。没有证据表明验证步骤实际执行，状态记为CI-not-executed / validation inconclusive，不宣称CI通过或图谱校验失败。
- 来源索引：45条数据、11列；本批未新增source记录。claim ledger：43条映射、34个原子主张ID、9列；所有source_id均可在sources.csv中找到。
