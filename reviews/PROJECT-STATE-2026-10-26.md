# 项目现状审计｜2026-10-26

> 审计范围：GitHub仓库可读文件、默认分支、课程图谱、公开可见的PR元数据及对应Issue正文。仓库为Private。此记录是状态核对，不是对旧PR的批准、合并、关闭或发布授权。

## 1. 仓库与基线

- 仓库：qiangzhuangmeili-ui/a-share-learning-textbook
- 可见性：Private；默认分支：main；未归档。
- 本轮开始时main HEAD：bbe9c012ee8837b0b48b9c2c50c8d254027968f2。
- main README blob：a009b47ea7f6cfa493a96ac7a5f669b5a7001c10。
- main课程图谱：21节点、35条关系、30条requires边；结构脚本检查结果为0悬空端点、requires无环。
- main目前没有docs/WORK_QUEUE.md；01-C、01-D分支各有一份同名工作队列，但内容版本不同。本次在lesson/01-E分支新增整合管理视图，不更改旧分支或main。

## 2. 最新主PR核对

|主题|当前实际状态|尚未完成/注意事项|
|---|---|---|
|01-A|PR #19—#37仍有多条open Draft；PR #63已合并，只覆盖01-A/01-B成品下载目录|旧G6整改、教师答案历史安全、独立审稿证据和正式发行授权须逐项复核；不能批量合并或关闭|
|01-B|PR #39—#61存在多层open Draft；PR #58记录独立AI内容审读93/100、Critical=0、Major=0；PR #61仍Draft；PR #63已合并|内容分数、负责人采纳、G7构建、安全和发布范围是不同状态；不能把CI无runner/steps写成成功|
|01-C|PR #65 open、Draft、未合并；01-C分支记录了92/100定向G6结果及获授权的Private学生版交付|私有交付不等于Public发行；原源码仓库历史与未来公开副本安全仍独立管理|
|01-D|PR #67 open、Draft、base=main、head=lesson/01-D；PR说明记载G6 95/100、Critical=0、Major=0并获负责人采纳进入G7准备|PDF文件是否入库、真实构建与发布校验仍待确认；Issue #66及分支WORK_QUEUE保留较早状态，需后续校准记录，但本轮不改旧PR、不合并|
|01-E|Issue #68已创建；lesson/01-E分支已创建|本PR提交G0范围、现状审计、双线工作队列和G1来源候选；不写未通过的正式教材正文|

## 3. 状态冲突的证据边界

- README的概括状态滞后于已存在的01-C/01-D工件。
- PR #67正文、Issue #66正文与lesson/01-D分支WORK_QUEUE的状态更新不同步。PR正文最新记录可作为当前进度的重要证据，但不能据此假设PDF已上传main或所有G7条件已通过。
- main/finished-lessons/README将01-D PDF记为“已构建、尚未上传此GitHub目录”；因此“会话中有PDF”与“仓库可稳定下载”是两件事。
- main上的课程图谱仍将所有节点标为planned，这是课程生产状态，不是学习者掌握状态。
- GitHub Actions没有有效runner/steps的失败不能当作内容审查失败，也不能当作脚本验证成功。

## 4. 管理决定

1. A线保留01-A/01-B旧审稿、G7、安全、历史PR整合和发行范围事项。
2. B线从01-E开始后续课程生产，按G0—G7逐阶段提交；01-E不得因A线未结而擅自合并或发布。
3. 01-D的G6通过记录不自动替代G7工程和发布校验；其状态冲突后续在对应Issue/PR中单独校正。
4. 任何学生正式答案、教师评分密钥、真实学员答卷及个人进度均不写入本学生教材仓库。
5. 本轮不合并任何旧PR，不公开仓库，不发布未通过审稿的内容。

## 5. 证据入口

- [仓库README](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/blob/main/README.md)
- [项目计划](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/blob/main/PROJECT_PLAN.md)
- [内容规范](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/blob/main/docs/CONTENT_STANDARD.md)
- [项目流程](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/blob/main/docs/PROJECT_WORKFLOW.md)
- [01-D主PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)
- [01-D Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66)
- [01-C主PR #65](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65)