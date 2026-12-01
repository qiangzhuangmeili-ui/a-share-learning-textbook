# 02-B G5作者自查报告｜2026-11-27

- 课程：02-B《股东能做什么：权利、义务与治理基础》
- 阶段：G5练习与自检卡设计。
- 当前结论：**G5作者交付已提交；独立审阅待进行。**
- 学生仓库：qiangzhuangmeili-ui/a-share-learning-textbook
- 学生分支：lesson/02-B
- 学生主PR：#82，Open / Draft / 未合并。
- 关联Issue：#81，Open。
- 教师仓库：qiangzhuangmeili-ui/a-share-learning-instructor-vault，已通过GitHub仓库元数据确认Private。
- 教师分支：lesson/02-B-g5-private-rubric
- 教师PR：#4，Open / Draft / 未合并。
- 本报告不是G6独立审稿、持证法律专业意见、真实学员试学或评分门槛校准结果。

## 1. 本轮实际读取输入及SHA

### 项目标准与角色
- prompts/roles/05_ASSESSMENT_DESIGNER.md（main）：8d94873c4b7040c5137bac1cccdf87d7f8cff3b1
- docs/CONTENT_STANDARD.md（main）：3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f
- docs/G6_ACCEPTANCE_SCOPE.md（main）：d47e630bdd7f494c7e01d0a00a41ccd89732dffb
- docs/PROJECT_WORKFLOW.md（main）：本轮读取
- prompts/roles/README.md（main）：本轮读取
- templates/ASSESSMENT_ITEM.md（main）：b90aeb09f0bee9b801f4b264f79176d723c00d2c
- templates/HANDOFF.md（main）：caaea651fb131f9c02a5214b39abdaa017573b88

### 02-B课程输入
- blueprints/02-B-g0.md（lesson/02-B）：e1cedcbb748f8a9e11191b3f312ab95d47905a00
- blueprints/02-B-g3.md（lesson/02-B）：b6d799da8ae0aacfdfbe2649c831d18925d3deb2
- lessons/unit-02/02-B.md（lesson/02-B）：21518bfa896a04f8314277c9921f55df223260a0
- sources/claim-ledgers/02-B.csv（lesson/02-B）：e6733b579d577391f8b88976d00fa7d9fa8c61b9
- reviews/02-B-source-review.md（lesson/02-B）：76d565b6bbdda9254c72a26f6a923a7a31c0f61b
- curriculum/nodes-02.csv（lesson/02-B）：373fe97d6c1a5c80994fa621ebb4315633e10e7f
- sources/sources.csv（lesson/02-B）：00289a00dacffcfa0e041b011dc9657e986e0f6e
- assessment/README.md（main）：dadb95eeaf8f222eca0cb1812543261c7e562c8d
- assessment/unit-02/02-A.md（main）：eadf0d9fbd395f25754a86c5802b3918f597de5f
- cards/unit-02/02-A.json（main）：144e0215d8c0da4319e299cc4782226c154f997d
- reviews/02-A-g5-item-map.csv（main）：aacf75abb3623779e258914fe22b198078f4c91d
- 私有教师库README（main）：已读取并确认教师资料隔离规则；02-A评分合同仅作为结构样例读取，未复制其答案或评分原子。

## 2. 学生侧G5交付

| 文件 | 当前Blob SHA | 用途 |
|---|---|---|
| assessment/unit-02/02-B.md | 69ad52648351dfb64e16816bc37e35db555a92ee | 三道正式学生练习 |
| cards/unit-02/02-B.json | dbbaf1330e18ce6df0610858caa546bec1efa5ce | 六张学生自检卡 |
| reviews/02-B-g5-item-map.csv | d6a4c9ea0affec92e66db49315dc2c5130603741 | 题目—节点—证据映射 |

### 题目对齐
- Q-02-B-01 → K-02-B-01：分类、辨析和权利对象；4分钟。
- Q-02-B-02 → K-02-B-02：股东会通知、股权登记日、参与渠道、表决门槛及累积投票规则核对；5分钟。
- Q-02-B-03 → K-02-B-03：常规资料与会计账簿/凭证的条件差异、普通股东与特定主体义务；6分钟。
- 正式练习总计15分钟，计入本课60分钟；未改变三个节点各15分钟的G0时间预算。

### 自检卡覆盖
- CARD-02-B-01/02：K-02-B-01，recall + compare。
- CARD-02-B-03/04：K-02-B-02，recall + apply。
- CARD-02-B-05/06：K-02-B-03，compare + connect。
- 共6张，合计建议22分钟，作为课后补充，不计入60分钟。
- 覆盖recall、compare、apply、connect；CARD-02-B-06包含跨节点关联与新情境迁移。

## 3. 教师侧私有交付

- 私有文件：rubrics/02-B.md
- 当前SHA：e7d96b59cdca3358815f4075ddac68d38bd33252
- 私有PR：#4（Open / Draft / 未合并）
- 仓库visibility：Private（本轮通过仓库元数据复核）。
- 包含Q-02-B-01/02/03参考答案、逐项评分、初始通过门槛、节点掌握条件、关键错误ID及G2证据映射。
- 教师答案、评分密钥没有写入学生仓库、学生练习、学生卡片或学生PR。
- 教师PR仍待独立审阅；不标记rubric-independently-reviewed。

## 4. 已执行静态校验

- 三道正式题题号均存在，且与三个稳定节点一一映射。
- 三个节点ID仍为K-02-B-01/02/03；课程节点估时仍为15分钟/节点。
- 正式题用时4+5+6=15分钟；自检卡2张/节点，共6张、22分钟。
- 六张卡card_id唯一；每张均有node_id、难度、答题形式、提示策略、评分方式、pass_criteria、common_errors和重学链接。
- 所有学生卡answer_ref和rubric_ref均为null；学生练习文件不含教师标准答案或评分合同。
- 六张卡的重学锚点均能在当前02-B教材正文中找到。
- item-map中所有source_claim_ids均存在于02-B claim ledger；所有source_ids均存在于sources.csv。
- Q-02-B-01/02/03每题满分10分；教师评分表分值合计分别为10/10/10。
- 学生侧练习与卡片不含教师私有rubric内容；私有rubric位于独立Private仓库和独立Draft PR。
- G2明确排除项继续遵守：不设累积投票制跨板块统一门槛；不将180日/3%查阅条件套用到六类常规资料；不把收益权写成固定现金分红；不将特定主体义务套给所有普通股东。

## 5. 评分合同与未完成验证

- 初始测评门槛：每题8/10，整体24/30，且无未纠正关键错误；题间不得补偿。
- 门槛是设计初值，未用真实学员样本校准；不能声称信度、效度或区分度已经验证。
- 尚未建立程序化虚构答卷回归套件；尚未做独立评分者一致性复核。
- 尚未测试真实前端是否强制先作答后显示反馈；JSON只声明反馈释放条件。
- 未运行CI、HTML/PDF构建、自动链接检查或真实设备测试。
- G6独立审稿尚未开始；G7未开始；PR #82及教师PR #4均保持Draft/Open/未合并；仓库均保持Private。

## 6. G5结论与下一步

**G5作者交付：完成。独立审阅：待进行。**

下一角色：07_INDEPENDENT_REVIEWER（G6），在独立上下文读取：
1. 当前冻结的02-B教材、assessment和cards文件及本报告列出的SHA；
2. G0/G3蓝图、G2 claim ledger和source review；
3. 本报告及reviews/02-B-g5-item-map.csv；
4. 教师Private PR #4中的评分合同（仅限获授权评估者读取）。

G6需检查题目与教材/节点/来源的对应、题干歧义、答案泄漏、关键错误与评分门槛的合理性，并对法律表述回看G2证据。独立审稿者不得将作者自查或本报告中的静态结构校验冒充独立通过。不得合并、公开或发布任何PR。
