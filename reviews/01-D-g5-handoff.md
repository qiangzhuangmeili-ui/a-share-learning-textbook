# 01-D｜G5练习与自检卡设计交接单

- **执行角色**：05 练习与自检卡设计师。
- **日期/课号/节点**：2026-10-25；01-D；K-01-D-01、K-01-D-02、K-01-D-03。
- **项目/分支/Issue/PR**：`qiangzhuangmeili-ui/a-share-learning-textbook` / `lesson/01-D` / [Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66) / [Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)。
- **角色与规范**：`prompts/roles/05_ASSESSMENT_DESIGNER.md` SHA `8d94873c4b7040c5137bac1cccdf87d7f8cff3b1`；`docs/CONTENT_STANDARD.md` SHA `3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f`；`docs/PROJECT_WORKFLOW.md` SHA `9c9baebe518aa527d95372ecd98e059bde667093`；`docs/SOURCE_POLICY.md` SHA `4fed7b2841fe9034f953b455667c0907a05509ea`；`PROJECT_PLAN.md` SHA `8877f16243e9e34e26df0918132cc415778d286c`。
- **内容输入**：G4中文教材`lessons/unit-01/01-D.md` SHA `59bf8138157c034dd4976bb1fa699508737afba4`（用户初审通过）；G3教学蓝图`blueprints/01-D-g3.md` SHA `c40f66fdfc42509d7defea7f415fc3aa6ff3b428`；冻结节点`curriculum/nodes-01.csv` SHA `a529622920c82971872905db3591945a0f60b684`；主张台账`sources/claim-ledgers/01-D.csv` SHA `da7a9de0553fb1c6a7db26dea08571dffed163af`；来源索引`sources/sources.csv` SHA `546c79cd109d62e911b8294e13ba20e8c22b2a5f`。

## 本轮实际创建/修改

|路径|作用|远端blob SHA|
|---|---|---|
| `assessment/unit-01/01-D.md` | 三道学生正式练习，Q-01-D-01/02/03 | `fbe39dad988192f16dbd6f309cf45d71438a3aa2` |
| `assessment/unit-01/01-D-self-check.md` | 九张学生可阅读的自检卡，无答案 | `c523b14965f90bf5c53bed4f410ef6606af98159` |
| `cards/unit-01/01-D.json` | 九张机器可读卡，含node/Q ID、提示与复学链接 | `048e7f4f174745096c3caf892c150fc53d584590` |
| `reviews/01-D-g5-assessment-audit.md` | G5目标、正向claim与错误门槛对照；学生材料自检 | `2eddc199eb5ccec63806728b4481e30c00ccd43c` |
| `cards/unit-01/README.md` | 自检卡目录入口 | `f168b6ce423e1ec8534513ef6543dafa55e5dbdb` |
| `assessment/README.md` | 正式练习与自检目录入口 | `748e561f0f2c97e01f4ae7818515c7cdcec1989f` |

## 校验方式与结果

**实际方法**：GitHub远端回读JSON/Markdown/节点CSV，JS内存结构检查；没有使用CI或自动评分平台。本轮结构检查内容包括：

- JSON解析成功；9张卡、9个唯一card_id；每个冻结node_id绑定3张卡，Q-01-D-01/02/03的assessment_id映射均正确。
- 卡片类型含recall×3、compare×2、apply×3、connect×1，难度等级在2至4；均含题干、答题形式、过程反馈条件、提示策略、表现要求与对应教材锚点。
- 正式练习的Q-01-D-01、Q-01-D-02、Q-01-D-03三个锚点完整，重学链接可匹配G4教材三锚点。
- 九张Markdown自检卡全部存在，学生资料未检测到填好的标准答案或完整教师评分细则。
- 所有`answer_ref`为null、私有答案存储状态明确为待授权；卡片的自动显隐、判分、学习进度存储未实现，不可宣传已可自动测验。
- 三节点相关G2正向证据映射及关键错误门槛详见`reviews/01-D-g5-assessment-audit.md`；六条原G2 blocked命题没有变更或被当作正面事实。
- 课程来源与图谱CSV未修改；过去的GitHub Actions执行失败不能视为CI测试成功。

## 当前阻断项与范围

**私人教师答案/完整评分rubric仍待明确授权的受控路径。** 用户只要求开始G5，没有提供或授权可写入的教师私有位置。本执行会话严格未在学生仓库放入正确答案、完整版评分细则、教师Vault内容或任何学员个人数据。

因此：**G5学生端实际交付完成，G5完整门禁尚未签收**。需要在另外明确授权的私有位置创建教师答案和完整rubric、验证隔离后再决议是否将G5判为通过；此后冻结正式候选稿范围和SHA、交给与作者/精修会话相独立的审稿者做G6审核。

## 下一角色、必读输入与授权边界

- **下一角色**：受控评分资源负责人/角色05继续工作；完成私有答案及rubric后由编辑复核G5是否已满足完整交付条件。未获存储授权前只可维护学生题面与审查材料，不能猜测私有仓库名称或路径，更不能将完整答案写进本仓库。
- **必读**：`assessment/unit-01/01-D.md`、`cards/unit-01/01-D.json`、`assessment/unit-01/01-D-self-check.md`、`reviews/01-D-g5-assessment-audit.md`、`blueprints/01-D-g3.md`、`docs/CONTENT_STANDARD.md`。
- **不允许**：自报G6审稿独立性/评分通过；合并PR、公开仓库、发布HTML/PDF、修改G0冻结ID，或写入教师答案/学员信息。

**阶段结论：`G5-student-materials-complete / G5-structural-check-pass / private-answer-rubric-pending / G5-not-final / G6-G7-not-started`。**


## 2026-10-25：经用户授权，教师专用私有仓库内评分资源已建立（覆盖上述历史待办状态）

- 用户授权在既有教师专用私有仓库中选择目录，已按既有约定建立受控教师评分合同v1及合成回归样例。该仓库目前Private，授权连接可写；教师资源只存在于教师库，**不得复制到本学生仓库或其Git历史**。
- 已创建完整三道冻结Q题教师答案和分项评分细则、九张自检卡的教师核验规则，以及8份虚构一致性/关键错误边界答卷。教师内容已远端回读并通过基本结构校验，尚未获独立定向G6签收。
- 安全、版本与交付证据（无教师答案）详见`reviews/01-D-g5-private-scoring-evidence.md`。学生JSON仍保留`answer_ref:null`，不把教师实际存储路径暴露给学生端。
- 当前状态更新为：`G5-private-teacher-rubric-v1-created / G5-independent-scoring-review-pending / G6-Major-01-evidence-delivered-but-not-cleared / G6-content-pass-no`。本文件前文所述“私有评分资源未创建”仅代表提交本次补交材料之前的历史情况。
