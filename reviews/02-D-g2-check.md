# 02-D G2事实核验阶段自检记录｜2026-12-10

- 目标课：02-D《股价变化与价格收益》
- 节点：K-02-D-01/02/03；题号Q-02-D-01/02/03
- Issue/PR：[#87](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/87) / [#88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)
- 分支：`lesson/02-D`
- 核验角色：`prompts/roles/02_FACT_CHECKER.md`
- 状态：**G2-pass-with-scope-restrictions**；允许G3启动，不代表后续阶段通过。

## 1. 依赖文件和流程核验
已读取项目README、PROJECT_PLAN、PROJECT_WORKFLOW、SOURCE_POLICY、SOURCE_STANDARD、02_FACT_CHECKER角色prompt、03_INSTRUCTIONAL_DESIGNER角色prompt、角色索引、G0蓝图、G1来源卡、G1核查/交接、来源索引、节点表及02-C既有claim ledger格式。

## 2. 原始来源核验
- 直接读取TUP样章公式(1.1)；
- 直接读取FJBU《CAPM》2020年第6期公式(2)，作为第二份独立公式来源；
- 读取NCEPU材料含股息D_t的单期证券收益公式，作为边界证据；
- 读取中国投资者网PDF第1-4-2 P8、第5-1 P32-P33、第5-2 P34-P37、第5-3-2 P39；
- 读取CSRC 2015风险类型页面、宁夏证监局2021过度炒作页面、CSRC 2017信息披露案例；
- 读取深交所披露平台昂利康2025发行预案的股价波动风险段；
- 重新尝试PKU原始讲义，原网页仍不能直接访问，未将搜索索引摘要当作核实证据。

## 3. Claim ledger质量检查
- 新增文件：`sources/claim-ledgers/02-D.csv`；
- 逐条主张数：22；
- 每条记录含claim_id、lesson_id、claim、source_id、precise_locator、source_support_type、applicability_date、verification_status、reviewer_notes；
- 支持类型包含直接支持、合理推断、缺证据；
- 所有使用的source_id均在`sources/sources.csv`中登记；
- PKU未核线索未用于支持任何主张；
- “公司经营好就必然股价上涨”作为过度确定的普遍命题被标为缺证据并排除。

## 4. 节点与范围检查
- 稳定节点ID、正式题号、目标、时长均未改变；
- 仅为K-02-D-01/02/03填入G2已核来源ID；
- 节点status继续为planned；
- 未修改`curriculum/edges-02.csv`；
- 未创建G3蓝图、学生教材、学生练习、学生答案、教师答案或rubric；
- 未运行CI、GitHub Actions或程序测试；
- 未合并PR、未创建Release、未部署公网、未改变仓库可见性。

## 5. G2门禁结论
**通过，附范围限制。** G3可以启动，但只能制定教学蓝图；必须保留价格收益与含股息收益的口径区分，观察价与实际卖出成交价的区分，以及多因素解释不等于因果预测的边界。

本记录是本轮G2自检，不是G6独立审稿或G7发布批准。
