# 02-A G5交接记录｜当前有效版本v4.1

- 核验日期：2026-11-20
- 课程/稳定节点：02-A；K-02-A-01、K-02-A-02、K-02-A-03。
- 学生仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`。
- 学生分支：`lesson/02-A`。
- Issue：#77。
- 学生PR：#79，Open / Draft；未合并。
- 教师评分库：`qiangzhuangmeili-ui/a-share-learning-instructor-vault`，必须保持Private。
- **当前门禁：G5作者修订v4.1完成；独立盲法复核待进行；G6/G7未启动。**

## 1. 学生侧冻结文件

| 文件 | Blob SHA | 本轮状态 |
|---|---|---|
| `lessons/unit-02/02-A.md` | `ef507d30f225945b514dc3916b0dcfb74fa0074a` | 未修改 |
| `assessment/unit-02/02-A.md` | `eadf0d9fbd395f25754a86c5802b3918f597de5f` | 未修改 |
| `cards/unit-02/02-A.json` | `144e0215d8c0da4319e299cc4782226c154f997d` | 未修改 |
| `reviews/02-A-g5-item-map.csv` | `aacf75abb3623779e258914fe22b198078f4c91d` | v4映射，未在本轮修改 |

## 2. 教师Private库资源（不得复制到学生仓库）

- 评分合同：`rubrics/02-A.md`，v4.1，SHA `b944414c7a27824dfd903c4e9d3428d7f9d6cb9c`。
- 回归测试：`tests/02-A-rubric-regression.json`，19份虚构答卷、6个组合profile，SHA `2f7e5d2466989daa6511fb7c0b8c3aa7ca12f881`。
- 正式原子注册表：`02-A-ATOM-REGISTRY-v1`，60个ID；实际审计使用53个唯一ID。
- 教师库README索引已同步v4.1。
- 教师答案、评分原子、逐项判分和回归材料只留在Private教师库；学生侧文件仅保留必要的课程映射和审查状态。

## 3. v4.1修订摘要

### 3.1 审计范围
- 仅对非零但未满分的评分项建立`partial_credit_audit`。
- 此类审计必须列出该评分项全部原子，包括0分原子。
- 评分项得0分时不建立原子审计，但必须在`scoring_trace`保留具体、可复核的失分理由。
- 满分评分项不要求部分分审计。
- 当前19份答卷中：39条非零部分分审计记录；16个零分评分项无原子审计且有详细评分轨迹。

### 3.2 逐字证据
- `evidence_quote`必须是对应答卷中的连续原文，可在`synthetic_response`逐字检索。
- `absence_note`只用于没有对应原文的情况；此时`evidence_quote=null`。
- 对于因矛盾或错误主张而不给分的原子，引用实际相反主张，不能将其记作证据缺失。
- `decision_rationale`说明原文/缺失如何对应注册表中的证据条件及判分理由。
- 作者静态验证：79条正分原子引用全部逐字匹配；82个零分原子均使用反证引用或缺失说明。

### 3.3 正式原子ID
- 教师评分合同定义`02-A-ATOM-REGISTRY-v1`，共60个ID。
- 每个ID固定对应唯一评分项、固定权重和独立证据条件。
- 53个实际使用ID均存在于注册表；所属评分项、固定权重一致。
- C5a的四种旧命名统一为两个正式ID：`C5a_company_is_debt_obligor`与`C5a_bond_nonpayment_is_company_performance`。不改变评分权重和答卷分数。

## 4. 回归基线与跨节点门禁

- 19份虚构答卷：评分点加总、逐项评分轨迹与题目满分一致。
- 6个组合profile：总分、分题最低线、未纠正关键错误、总体通过和节点掌握逻辑一致。
- 第六组合profile：Q1-full 10 + Q2-full 10 + Q3-ratio-as-asset 18.5 = 38.5/40；总体不通过，K01/K02/K03全部不掌握。
- Q3映射到K-02-A-01、K-02-A-02、K-02-A-03；`KE-A3-RATIO-ASSET`同时阻断三个节点。
- 总体通过仍要求总分≥32、Q1≥8、Q2≥8、Q3≥16且无未纠正关键错误；题间不得补偿。
- v4.1没有改变任何答卷得分、profile结果、节点门槛或关键错误。

## 5. 独立评估者任务

下一角色为未参与v4.1修订的独立评估者。应在独立上下文中：
1. 读取冻结学生版本和v4题目映射。
2. 直接读取Private教师库中的v4.1评分合同、60项正式原子注册表及19份虚构答卷。
3. 对19份答卷逐项盲评，核对39条非零部分分审计、79条正分逐字引用、零分原子的反证/缺失说明和固定ID。
4. 复核6个组合profile，特别是38.5/40跨节点反例。
5. 确认`KE-A3-RATIO-ASSET`在Q3出现时，三个节点是否均被阻断。
6. 将独立结果与作者结果比较；对分歧给出具体答卷证据，不沿用作者评分作为默认结论。

## 6. 未完成事项与权限边界

- 独立盲法重评分与评分合同独立复核：待完成。
- 真实学员测试、评分者一致性及32/40门槛校准：未完成。
- 前端反馈门控行为测试：未完成。
- 教师库协作者、第三方App和备份访问面全面审计：未完成。
- GitHub Actions的curriculum graph工作流只验证unit-01节点与边，不能作为02-A评分合同测试的证据。
- PR #79保持Open / Draft；独立审核前不得合并。
- 不得标记`rubric-independently-reviewed`，不得声称G6通过。


## 8. 负责人决策与后续状态更新（2026-11-20）

> 本节记录G5原始交接之后的负责人决定；上文“待独立盲评”“G6/G7未启动”等内容保留为当时的历史状态，不再代表当前项目状态。

- 负责人已授予 `editor-approved`，允许进入G7。
- 负责人决定不再安排19份虚构答卷逐份盲法重评分；接受现有19案/6 profile独立程序化一致性复核结果用于个人学习项目。
- 此豁免不等于盲法独立重评分，不标记 `rubric-independently-reviewed`；不得将程序化复核改写成真人/盲法评估。
- G6独立内容审查已于2026-11-20通过：96/100、Critical=0、Major=0；Minor m1—m4已完成diff复核。报告：`reviews/02-A-g6-independent-20261120.md`。
- G7静态构建与本轮约定的技术验收已通过；候选输出：`build-candidates/02-A-g7-20261120/`。详见 `reviews/02-A-g7-build-report-20261120.md`。
- 当前教材Blob SHA：`b4f03f5d1f8eac21c8baaa6ab6e22c72c9fd24aa`；节点表：`df89f7ee1a9ce81d102cedc99e96936e4fa6743e`；SVG：`07ea9fee964e2cbbc516abcb10b4d92f04f22f63`。
- PR #79继续保持Open / Draft，未合并main；本次授权不自动包含合并或公开发布。
