# 01-C｜G0→G1标准交接（2026-10-23）

## 课号与节点
01-C《股票与债券的本质》；`K-01-C-01/02/03`，题号`Q-01-C-01/02/03`；60分钟；股债六维对照表＋受偿情景解释（不给学生参考答案）。

## 当前任务、角色和门禁
- 关联 Issue：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/64>
- 主PR（Draft、仍开放、未合并）：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65>
- 工作分支：`lesson/01-C`，base `main`；原始main基线 `b7c697161194cf9a53a51a8dd85bcabe661c8781`。
- 本关角色：`prompts/roles/00_COORDINATOR.md`；下一关角色：`prompts/roles/01_SOURCE_RESEARCHER.md`。
- G0状态：`draft-artefacts-committed / editorial-approval-pending`。不是G1、G2、G6或G7已通过。

## 读取文件
- `AGENTS.md`、`README.md`、`PROJECT_PLAN.md`、`docs/PROJECT_WORKFLOW.md` V0.5、`docs/CONTENT_STANDARD.md` V0.6、`docs/SOURCE_POLICY.md`、`docs/HANDOFF_PROTOCOL.md`、`docs/G6_ACCEPTANCE_SCOPE.md`；
- `curriculum/nodes-01.csv`、`curriculum/edges-01.csv`、`curriculum/lesson-map-01.csv`、`sources/sources.csv`，以及既有01-A/01-B学习成品与关联PR；
- 公开候选来源：深交所2019股票投教、2021债券投教、《公司法》2023修订、《企业破产法》109/110/113条的搜索入口。部分网页完整打开失败；**未声称法律原文逐条审读完成**。

## 本次已实际写入GitHub
1. `blueprints/01-C.md`，commit `552f04e6ce9f610a6a56f778fd837c9673710a6b`：范围、三目标、60分钟设计、学生作品、研究种子、排除项。
2. `docs/WORK_QUEUE.md`，commit `fc441e10a03b474bcb8556e6b5e1525a44a40843`：01-A/B余项与01-C新课生产分开。
3. `reviews/01-C-g0-check.md`，commit `beaba64cd47d051e70f051e9b77c2ab9f9269949`：课程图谱/来源预检、问题与阻断。
4. 本交接文档 `reviews/01-C-g0-handoff.md` 作为本阶段最后一个commit提交。
5. 实际创建GitHub Issue #64和**同一节课唯一主Draft PR #65**；未合并/未发布/未改变private。

## 验证与不足
- 本轮使用远端CSV进行实际JS结构检查：21个节点、35条边、30条`requires`、0个节点重号、0条端点缺失、0条有向先修环；01-C关联边10条。
- 此为主编辑本轮脚本核验，**不是GitHub Actions或独立G6审稿**，亦非真实学员验证。
- G0对应的source IDs全部在当前来源索引中，来源仍为seed或待逐条核查；`lessons/unit-01/01-C.md`尚不存在（预期行为）。
- G0的事实论断仅列研究方向及必要阻断边界，不批准具体学生正文句子；候选网址有二次访问超时与版本核对缺口；资料转载许可仍未确认。
- 01-A/01-B的私用PDF/HTML与完整出版授权必须区分；01-A历史问题和01-B G7工程问题保留在工作队列。

## 下一角色的明确任务（G1）
- 核对Issue #64、PR #65以及前述蓝图/审查记录，获得G0编辑准入后在**同一分支与同一PR**提交 `sources/cards/01-C-*.md`、`sources/sources.csv`增量、`reviews/01-C-source-inventory.md`和G1交接。
- 中国《公司法》《证券法》《企业破产法》及证监会公司债规范作为有具体条文定位、时效与法域记录的首选权威来源；深交所投教用于概念说明。说明法定受偿顺序中的优先权例外，不能一概而论。
- source ID须防重号，关联`K-01-C-01/02/03`；每项来源记录官方原始URL、版本/发布日期、精确条文/页面段、访问状态、转载权利与局限。
- G1只做来源采集，不提前输出G2核证通过或G4完整学生教材，不提前写学生正式题答案。

**禁止事项**：擅自合并PR；改变private；公开任何教师答案或真实学习者隐私；声称已由真人专家审读；用预览PDF替代G6/G7审批。
