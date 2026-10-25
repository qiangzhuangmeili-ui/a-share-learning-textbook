# 01-D｜G5教师评分资源隔离交付凭证（不含答案）

- **日期**：2026-10-25
- **课号/关联**：01-D《金融资产的主要类型》；[Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66) / [Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)。
- **用户授权**：用户明确要求在既有教师专用私有仓库中选择合适目录保存评分资源。已核实仓库为`Private`、当前连接具有推送权限，按已有课程规范选用原有教师评分目录及合成回归测试目录；**未在本学生仓库写入完整答案或分项判分细则**。
- **材料身份**：`private-teacher-rubric-v1`，教师参考答案/完整判分合同和合成回归测试**已创建**、远端回读确认存在；尚未获得独立定向G6审稿签收。

## 教师端交付元数据（不泄露教师内容）

|项目|已确认事实|
|---|---|
|对应学生正式题|Q-01-D-01、Q-01-D-02、Q-01-D-03|
|对应学生自检卡|CARD-01-D-01至CARD-01-D-09|
|教师参考答案与完整评分细则|受控独立私有仓库中已创建；教师资源版本`v1`；Git blob指纹`961fff8c538998fb715fd86015d3db0142cbd96c`|
|合成评分回归|已创建8份**虚构**边界答卷；Git blob指纹`2a891d103c5c299510a6d13db2ab5c27e35b0e10`|
|远端内容结构自检|全部3道Q题、9张卡的内部参考索引存在；测试JSON可解析，8个case_id唯一且全部分项分数与各例总分相符；含4个概念性关键错误边界样例。**这是结构自检，不是判分一致性独立验证。**|
|对应学生材料版本|教材blob `aa9b41e5b3567ddacd9ed49eca71b6e31c41364c`；正式练习blob `fbe39dad988192f16dbd6f309cf45d71438a3aa2`；9卡JSON blob `048e7f4f174745096c3caf892c150fc53d584590`。|
|隔离规则|学生端`answer_ref`依旧全为`null`；学生版练习、题卡、PR正文及本记录均不含教师正确分类树、教师细分答案、逐项分值或回归答卷。|
|权限局限|确认Private及当前推送权限，但没有由此推断仓库协作者、全部授权App、其他Git引用或备份已通过全面安全审计。|

## 对原G6 Major-01的意义

独立G6报告`reviews/01-D.md`原评分为91/100、Critical=0、Major=1（完整教师评分资源缺失）、Minor=2，判定**G6暂不通过**。本轮已**补交Major要求的上游评分材料**，但尚未让独立审稿人检查评分合同是否真实覆盖题干、部分给分是否一致、关键错误处理是否合理，也未完成虚构边界样例的独立盲评。

因此把Major-01记为 **`evidence-delivered / independent-targeted-review-pending`**，**不**在本记录中单方改为Major=0，不签发`G6-content-pass`，不声称原91分已更新。

两项Minor已有作者修订日志`reviews/01-D-g6-minor-fix-log.md`，独立审稿者可同时进行差异确认，无须重新审读无关章节。

## 下一步交接

1. 授权与本轮评分合同撰写工作**相独立**的审稿人从既有教师专用受控库读取`private-teacher-rubric-v1`及合成回归测试；核验三道题答案边界、评分一致性、九卡核对、关键误解和学生资料不泄密，结论只回写不含答案的独立审稿记录。
2. 定向复核如确认Major-01清零且成绩继续满足≥90、Critical=Major=0，方可依据规范记录`G6-content-pass`；之后仍需负责人决定是否`editor-approved`。
3. G7工程、安全、版权、法规时效和发布授权仍未进行。仓库维持Private，PR #67维持Draft/未合并；教师资源不随学生源码打包。

**门禁**：`G5-student-materials-complete / G5-private-teacher-rubric-v1-created / G5-independent-scoring-review-pending / G6-Major-01-targeted-review-pending / G6-content-pass-no / G7-not-started`。
