# 01-D｜G4中文教材初稿交接单

- **执行角色**：角色04中文教材作者；同会话先完成G3编辑复核，再启动G4。
- **日期、课号、节点**：2026-10-25，01-D；K-01-D-01、K-01-D-02、K-01-D-03。
- **仓库及权限**：qiangzhuangmeili-ui/a-share-learning-textbook，lesson/01-D；[Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66)；[Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)。未合并、未公开、未发布。
- **实际读取标准与阶段输入**：
  - prompts/roles/03_INSTRUCTIONAL_DESIGNER.md — SHA 7f9ed8ca216cb4104d589d4861dd5ee29e5bbcb0
  - prompts/roles/04_TEXTBOOK_AUTHOR.md — SHA d520211695a66314f4b95b3ca4d741d9807c01b1
  - docs/CONTENT_STANDARD.md — SHA 3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f
  - blueprints/01-D.md — SHA 442d7d80a979266cf92518955e910d06b8e4e48a
  - blueprints/01-D-g3.md — SHA c40f66fdfc42509d7defea7f415fc3aa6ff3b428
  - sources/claim-ledgers/01-D.csv — SHA da7a9de0553fb1c6a7db26dea08571dffed163af
  - sources/sources.csv — SHA 546c79cd109d62e911b8294e13ba20e8c22b2a5f
  - curriculum/nodes-01.csv — SHA a529622920c82971872905db3591945a0f60b684
  - curriculum/edges-01.csv — SHA 6fdaab5bf4bffa77b0e42ed8049464a8a75f5832
  - finished-lessons/01-A/教材.md、finished-lessons/01-B/教材.md；用于对照中文表达与完整度，未复制段落。

## 实际已提交

- reviews/01-D-g3-editor-signoff.md：核实G3缺口并补上完整示范、递进练习、3类误解和7/30天复习；编辑复核后记录G3准入。
- lessons/unit-01/01-D.md：正式中文阅读教材G4初稿，SHA 5b5a03833ef2f64089f06f5d3c5321aed00372dd。
- lessons/unit-01/figures/01-D-two-axes.svg：原创SVG双轴示意图，SHA b40fbea27a146fe49751ea087949ef93c95f1f53。
- reviews/01-D-g4-draft-check.md：逐段claim/source映射与远端静态结构自检。
- reviews/01-D-g4-handoff.md：本交接记录；本文件提交后其Git blob SHA另以远端读取为准。

## 实际检查与限制

1. 353行中文Markdown；3个目标锚点全部存在，正确引用原创SVG。
2. 17条学生参考资料URL均在G2来源索引中有对应链接；未再次逐页联网确认当前可访问性。
3. 未发现学生正文的编辑标签/claim编号/评分密钥；正式G5题卡和教师参考答案尚未创建。
4. SVG含title和desc；轻量XML标签栈核查无错配；不是完整浏览器或可访问性真机测试。
5. 35条G2主张维持原状态；六条blocked未被解除或用于支持错误的正面断言。
6. 金条/住宅的市场收益、交易成本、税费、变现时长未无据扩写；法规时效/ETF产品范围保留限定。
7. GitHub Actions此前存在failure与缺失steps情况；自检不等于CI完成或G7构建通过。

## 交接给下一角色

G4稿件**已真实提交，当前为作者初稿和自检完成、待独立编辑核读**，不得视作G6通过或正式发布。

下一位应读取`lessons/unit-01/01-D.md`、对应原创SVG、`reviews/01-D-g4-draft-check.md`、`blueprints/01-D-g3.md`和G2台账，专门检查：
- 中文自然度与概念难度跳跃；
- 核心金融法律主张、ETF敞口/直接权利区别、风险与流动性边界；
- 学生演示与独立任务是否泄露正式G5答案；
- SVG视觉语义和无图替代文字；
- 是否有需补证的事实或动态图表/法律信息。

**当前门禁：G3-editor-approved / G4-author-draft-submitted / G4-independent-content-review-pending / G5-G7-not-approved**。PR保持Draft、仓库Private；禁止擅自合并、发布、公开或将教师答案加入学生文件。


## 2026-10-25 中文表达全面优化记录（优先于上文原稿SHA）
- 用户反馈原教材“表达比较生硬奇怪、语序不符合中文阅读习惯”，作者已按反馈在同一PR中重写学生阅读正文。
- 最新`lessons/unit-01/01-D.md` blob SHA为`59bf8138157c034dd4976bb1fa699508737afba4`（旧版`5b5a03833ef2f64089f06f5d3c5321aed00372dd`仅为历史快照）。
- 逐项改写理由及自检见`reviews/01-D-g4-language-polish.md`。节点锚点3个、17个原来源链接、同一SVG图示及无答案练习保留；G2范围与六条blocked未改变。
- 当前阶段：`G4-Chinese-rewrite-committed / independent-readability-review-pending`。不得自报为独立中文审稿或G6验收通过。


## 2026-10-25 用户中文表达初审通过（最新审核状态）

- 用户阅读现行G4中文修订稿后确认“可以，初审通过了”。本轮以教材blob SHA `59bf8138157c034dd4976bb1fa699508737afba4` 为初审对应版本。
- 正式记录：`reviews/01-D-g4-initial-review-signoff.md`。该确认只表示本轮中文表达**初审通过**，不能冒充独立中文审稿或G6/G7验收。
- 下一阶段允许依据该稿准备G5学生练习与自检卡，但需先实际提交对应文件才可报告G5已开始/完成；教师答案与评分密钥严禁写入学生仓库。
