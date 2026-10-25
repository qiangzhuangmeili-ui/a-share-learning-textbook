# 01-D｜G6两项Minor定向修订与差异核验记录

- **日期**：2026-10-25
- **课号/分支**：01-D / `lesson/01-D`
- **报告依据**：独立AI G6审稿报告 `reviews/01-D.md`，Git blob SHA `e31b032235a024386edbb9bb8990ec6060e8d58a`。报告原始结论：91/100、Critical=0、Major=1（教师答案与完整评分合同缺失）、Minor=2；**G6不通过**。
- **本文件身份**：作者/编辑执行修订后的GitHub远端差异和结构核验，**非独立审稿人重新评分**；不更改历史独立G6报告，不称两项Minor已获独立确认。
- **关联**：[Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66)、[Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)。

## Minor-01｜CFA来源标题著录不准确

已对照CFA Institute原始网页核实真正的英文标题为：

**Real asset investment: The infrastructure moment is now**（CFA Institute，2025-01-24）。

原始链接不变：<https://www.cfainstitute.org/insights/articles/real-asset-investment-infrastructure>。页面有关实物资产定义不唯一、以及可以通过权益/基金或直接持有投资的相应说明仍在；不扩展为中国法定分类。

实际修改：
- `sources/sources.csv`：仅更正`SRC-CFA-REALASSET-01`对应行的标题字段；blob SHA `546c79cd109d62e911b8294e13ba20e8c22b2a5f` → `af1c7cbfd53f5cbf4ba9d3f76861431e90f9d943`。
- `sources/cards/01-D/SRC-CFA-REALASSET-01.md`：只改Title；blob SHA `08ada52e1cfd1163f3a0b5fa76935591a56ed026` → `57e744680ee317b259b8a7e0e3c985cb5fcdc8b8`。
- `lessons/unit-01/01-D.md`：末尾CFA参考资料显示标题统一更正，URL未改。

## Minor-02｜每份基金份额净值与基金资产净值总额未充分区分

已将G4教材第二节第3小节原句“基金净值反映的是按照相应规则计算的基金净资产价值”改为明确区分：

- **基金资产净值总额**：基金资产按相应估值规则计算并扣除负债的净价值。
- **每份基金份额净值**：通常以基金资产净值除以基金份额总数得到的单位价值，具体按基金文件及适用规定计算。
- **交易所二级市场成交价格**：买卖双方按市场条件形成的成交价，不与每份基金份额净值必然相等。

正文假设的**1.00元**明确指“每份基金份额净值”，假设的**1.02元**明确指“某笔二级市场每份成交价格”；两数字仍为虚构示例，不代表真实行情。术语表`基金净值`一项同步改为`每份基金份额净值`，澄清总额和单位价值的差异。

该定义可参见当前G2已有的中国证监会104号令《公开募集证券投资基金运作管理办法》第17条关于开放式基金份额净值计算方法：<https://www.csrc.gov.cn/csrc/c106256/c1653978/content.shtml>，以及深交所投教资料关于基金资产总值减去负债后除以总份额的说明：<https://investor.szse.cn/warning/activities/fundIntroduction/t20200529_577833.html>。这里仅核对解释的数学概念，不宣称已完成法规沿革的全量复核。

教材blob SHA：`59bf8138157c034dd4976bb1fa699508737afba4` → `aa9b41e5b3567ddacd9ed49eca71b6e31c41364c`。

## GitHub远端差异与结构自检

本次重新从GitHub读取修订后的教材、CFA来源卡、全量来源索引、学生练习、JSON卡片及原独立G6报告，确认：

- 来源索引34条、34个唯一source_id；CFA该行ID和URL保留，仅标题改正。
- 教材仍有3个目标锚点：`node-K-01-D-01/02/03`，且17个学生参考资料URL均仍出现在来源索引中。
- 教材参考资料标题、来源索引标题和来源卡标题均为原页面的真实名称。
- 教材正文和术语表均已区分基金资产净值总额与每份份额净值；原1.00/1.02元示意未变。
- 学生练习`assessment/unit-01/01-D.md`原blob SHA `fbe39dad988192f16dbd6f309cf45d71438a3aa2`未修改；学生JSON卡`cards/unit-01/01-D.json`原blob SHA `048e7f4f174745096c3caf892c150fc53d584590`未修改，其9个answer_ref仍为null，3道Q题锚点仍在。
- 未发现学生教材出现`CL-01-D-`、`SRC-`、填好的教师标准答案或评分密钥；无改变G0三节点、G2主张判定、教学考查技能及学生题目之行为。
- 以上属于远端内容/结构自检，**不是独立AI重新评分、CI实际通过或G7链接全量发布检查**。

## Major及最终状态

原独立报告的**Major-01没有解决**：受控私有教师答案与完整评分rubric尚未得到明确授权的存放路径，也没有创立、验证和供独立审稿人审阅的正式评分合同。不得把Major降为Minor，不得据此签署`G6-content-pass`。

两项Minor状态记为：`author-corrected / remote-diff-verified / independent-reviewer-confirmation-pending`。按当前G6停止规则，该类仅更正文献元数据和概念句子的修正可以做差异确认，不应触发整篇G6重新评分。

后续需要：
1. 项目负责人明确授权一个**与学生库隔离**的私有评分资源存放位置及可读写权限。
2. 在受控位置补齐三道正式Q题与九张卡的完整教师参考答案、允许的等价解释、分项给分和关键错误判定；不向学生库、学生PR diff或未来学生发行物写入这些内容。
3. 由独立审稿人定向复核评分合同，并完成Minor差异核对；只有Major清零且总分仍≥90、Critical=Major=0，才具备`G6-content-pass`内容条件。
4. 负责人采纳与G7技术/发布授权仍是后续独立关卡；本轮不合并、不公开或发布。

**当前阶段状态**：`G6-independent-review-recorded / score-91 / Critical-0 / Major-1 / Minor-2-author-fixed-pending-independent-confirmation / G6-content-pass-no`。
