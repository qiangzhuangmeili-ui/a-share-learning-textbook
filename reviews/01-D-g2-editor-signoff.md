# 01-D｜G2阶段签收记录

- **课程**：01-D《金融资产的主要类型》
- **记录日期**：2026-10-24
- **关联**：[Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66) / [Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)
- **状态**：G2已通过；授权进入G3教学蓝图阶段。

## 1. 阶段决定

用户在本次项目对话中明确确认“G2已经通过了，可以推进到下一阶段”。本文件将该阶段决定写入项目记录，并据此更新Issue、主PR和工作队列。

本记录只记录已收到的阶段授权，不补写未提供的外部审稿人姓名、独立复审身份或不存在的正式GitHub APPROVE审查事件。此前的补证报告保留为历史记录；其中“待定向复审”反映的是该报告形成时的状态，不再代表当前项目门禁。

## 2. 签收输入与结构状态

本次签收采用的远端输入快照：

- 主张台账：sources/claim-ledgers/01-D.csv，SHA da7a9de0553fb1c6a7db26dea08571dffed163af；35条数据记录、35个唯一claim_id、每行9列。
- 来源索引：sources/sources.csv，SHA 546c79cd109d62e911b8294e13ba20e8c22b2a5f；34条数据记录、34个唯一source_id、每行11列。
- 覆盖矩阵：reviews/01-D-coverage-matrix.md，SHA 094f2dfe15a5c527e0492ee1471417ad1c9c997e。
- 补证报告：reviews/01-D-g2-supplement-01.md，SHA 40c40c841ea60710ca9fc751ca137b6b4cf99bbb。
- 来源卡目录：sources/cards/01-D/README.md，SHA abcd5a0871d21564ebf3a9d6666d91a7a3653576；25张来源卡，其中23张已打开并阅读所列定位，2张仍为unverified。

此前的远端结构检查未发现主张到来源索引的悬空source_id。该检查不是CI通过证明；GitHub Actions的结构job仍有失败记录且无可用步骤详情，失败原因未证实。

## 3. 保留的事实与编辑限制

- 原有六条被阻断的绝对化/错误命题继续保持blocked：CL-01-D-011、CL-01-D-013、CL-01-D-019、CL-01-D-020、CL-01-D-021、CL-01-D-022。
- 普通股归入权益类是本课采用的分析框架，不表述为中国法律规定的唯一分类。
- 存款权利的解释不代表银行风险为零；存款保险仅适用于法定范围内的被保险存款。
- 储蓄国债具体债权记录规则不泛化到所有国债；公司债约定还本付息不等于实际履约保证。
- 流动性、估值波动与到期偿付风险必须分开说明。
- 动态法规和具体ETF产品规则在G7发布前仍须重新核查。

## 4. 下一阶段授权

G3可基于已核验主张，完成学习目标—知识锚点—案例—练习—先修图的逐项对齐，并做DAG结构检查。不得因此跳过G3审查、直接进入G4；不得把教师答案或评分密钥写入学生资料目录。

**门禁结论：G2-approved-by-user-confirmation / G3-authorized / G3-review-pending / G4-not-started。**
