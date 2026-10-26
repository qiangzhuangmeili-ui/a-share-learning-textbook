# 01-E G0/G1交接单｜下一步进入G2证据核实

- 日期：2026-10-26
- 课程：01-E《金融市场参与者及职能》
- Issue：#68
- Draft PR：#69
- 分支：lesson/01-E
- 当前门禁：G0范围预检通过；G1来源候选与结构检查完成；G2—G7未通过/未启动。

## 已提交的实际输入

1. blueprints/01-E-g0.md：三节点学习目标、范围边界、时间设计和主要误区。
2. reviews/01-E-g0-check.md：G0检查、图谱结构结果和项目状态差异。
3. reviews/01-E-g1-source-scout.md：来源侦察结果、访问限制和待核问题。
4. reviews/01-E-g1-validation.md：来源索引及图谱结构脚本化检查。
5. sources/cards/01-E-CSLAW-01.md
6. sources/cards/01-E-CSRC-ORG-01.md
7. sources/cards/01-E-CSRC-ISSUER-01.md
8. sources/cards/01-E-SSE-01.md
9. sources/cards/01-E-SZSE-ROLE-01.md
10. sources/cards/01-E-CSDC-01.md
11. sources/cards/01-E-CSRC-CUSTODY-01.md
12. sources/cards/01-E-CSRC-INTERMEDIARY-01.md
13. sources/sources.csv：当前blob SHA 5ed3d25f0e80b950258804696eebb9820e9445f1。

## G2只允许完成的工作

- 为每条核心教学论断建立唯一claim_id，精确定位法律条款或来源段落，标明支持类型、法域、适用期、核验状态和限制。
- 分开核证发行人、投资者、证券公司、商业银行、证券交易所、中国证监会和中国结算的角色。
- 重点核证交易所自律管理与中国证监会行政监管的区别；证券公司接受委托、申报交易的法定依据；登记、清算、交收的概念和机构分工。
- 对客户交易结算资金存管规则再次核对当前有效状态；不能将特定商业银行存管安排泛化到所有银行或所有产品。
- 对直接访问超时的官方页面重试；若仍不可读，将其保持为辅助来源，关键结论必须由已打开的现行法源支持。
- 明确哪些内容尚不能从现有来源推出；保留来源冲突或不确定性，不用常识填补证据缺口。

## G2阶段禁止事项

- 不写正式G4学生教材正文，不创建学生答案或教师评分密钥。
- 不因G1 source_id已写入索引就把相关claim标记verified。
- 不修改稳定node_id或Q题ID；若需更新节点source_ids，应在G3有映射依据后进行。
- 不合并PR #67或其他旧PR，不公开仓库，不发布内容。

## G2完成条件

形成sources/claim-ledgers/01-E.csv、逐目标覆盖矩阵与G2审查记录；关键论断有精确来源支持，未核实项明确blocked/limited；随后才可交给G3完成目标—证据—例子—练习与图谱对齐。