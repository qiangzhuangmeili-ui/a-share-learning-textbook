# 跨对话交接单｜01-G G5练习、自检卡与评分合同

- 日期：2026-10-31
- 课号/节点：01-G；K-01-G-01、K-01-G-02、K-01-G-03
- 学生仓库/分支/Issue/主PR：qiangzhuangmeili-ui/a-share-learning-textbook / lesson/01-G / #74 / #75
- 教师仓库/分支/PR：qiangzhuangmeili-ui/a-share-learning-instructor-vault / lesson/01-G-g5-private-rubric / #3
- 本次授权：项目负责人于2026-10-31明确指示“启动G5”；以G4学生正文blob SHA e3d94b5529aefa4e81cfb5856e3433dc58e938a6为输入基线。

## 1. 实际交付文件与版本

### 学生仓库

- 教材正文：lessons/unit-01/01-G.md — e3d94b5529aefa4e81cfb5856e3433dc58e938a6
- 学生练习：assessment/unit-01/01-G.md — f6ae9c0a5c77b41fa83a64adf71416db55307ca1
- 学生自检卡：cards/unit-01/01-G.json — a9be4acdd3235ef73ca12d6b1419e176cc4bd9f3
- 题目—节点—证据映射：reviews/01-G-g5-item-map.md — 66da38eb3cb8fcdb8d2126ea775fd1b422578f0e
- 作者静态自检：reviews/01-G-g5-check.md — f156bc604360a58f8fad5a5f2c3996567f2a1578
- 本交接单：reviews/01-G-g5-handoff.md

### 独立Private教师资料库

- 教师参考答案与评分合同：rubrics/01-G.md — b45cbefec3f9e08a63f8f39dafc324621793efec
- 虚构评分回归案例：tests/01-G-rubric-regression.json — 0472c59ade961a15410b045c49d4d1618d6c7b89
- 教师库PR #3：Open / Draft / 未合并。
- 学生仓库PR #75：Open / Draft / 未合并。
- 教师库与学生仓库均保持Private。

教师答案、评分权重、关键错误字典和合成作答仅存于教师Private仓库；本交接单不复制其内容。

## 2. 题目设计结果

- Q-01-G-01：澄岳智能设备案例，15分钟，形成金融市场综合关系图。
- Q-01-G-02：临江精密装备案例，15分钟，形成融资路径比较表与简短风险分析。
- Q-01-G-03：景澜新能源装备新案例，30分钟，独立完成100分综合测评。
- Q01/Q02作为前30分钟作品提交，不计入Q03的100分；Q03达到80分且无未纠正关键概念错误，才满足分数通过条件。
- 三项作品均须提交；Q03不复用教材示范和Q02迁移练习的公司、人物与情境。
- 6张自检卡覆盖三个节点与recall、compare、apply、connect四类；CARD-01-G-06为独立迁移练习。

## 3. 静态校验结论

- 学生卡JSON可解析，6个card_id唯一，三个节点覆盖完整；answer_ref和rubric_ref均为null。
- 卡片source_ids均存在于sources.csv；题目映射的31个唯一claim ID均存在于G2台账。
- 正式测评时间为15+15+30分钟；Q03评分点最大值为100分。
- 教师回归JSON包含9份虚构作答，所有expected_points合计均与expected_score相符；教师文件与学生文件SHA匹配。
- 没有修改稳定node_id、课程边或lesson-map。
- 学生练习不含教师答案、详细评分合同或关键错误字典。

## 4. 未执行与风险边界

- 未运行CI、自动阅卷或完整HTML/PDF构建。
- 未完成独立评分合同审阅、真实评分者一致性测试或真实学员试测。
- 教师库访问成员、Git历史、备份和应用授权范围未做全面安全审计。
- G5作者自检不等于独立审查通过；G6尚未启动，G7尚未授权。
- 不合并main、不改变仓库可见性、不创建Release、不公开学生或教师资料。

## 5. 下一角色与必读文件

下一角色：独立评估者/审稿上下文，不得沿用本轮作者答案生成过程作为独立审查。

必读：
1. blueprints/01-G-g3.md
2. lessons/unit-01/01-G.md
3. assessment/unit-01/01-G.md
4. cards/unit-01/01-G.json
5. reviews/01-G-g5-item-map.md
6. sources/claim-ledgers/01-G.csv
7. 独立Private教师库中的rubrics/01-G.md与tests/01-G-rubric-regression.json

审阅重点：题目与G3目标对齐、Q03第三情境独立性、评分点覆盖、部分分与矛盾答案处理、关键错误触发边界、G2排除项、学生/教师资料隔离。

**当前门禁：G5作者侧交付完成；静态自检通过；独立审阅待进行；G6未启动；G7未授权。**
