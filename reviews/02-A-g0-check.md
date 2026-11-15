# 02-A G0范围与立项核查记录

- 日期：2026-11-15
- 仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`（Private）
- Issue：[ #77 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/77)
- 工作分支：`lesson/02-A`
- 主PR：[ #78 ](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/78)
- 结论：**G0候选文件已提交，等待课程负责人审阅；不标记G0-pass。**

## 1. 本轮实际读取的基线

| 文件/记录 | 实际读取版本 | 用途 |
|---|---|---|
| `README.md` | main blob `592d3089f0a71ea0dfb7862998a8a9af1398d226` | 项目定位、课程体系和学生/教师资料边界 |
| `PROJECT_PLAN.md` | main blob `8877f16243e9e34e26df0918132cc415778d286c` | G0—G7定义、39单元/52周课程总计划 |
| `docs/CONTENT_STANDARD.md` | main blob `3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f` | V0.6中文表达、零基础教学、学生版/编辑版分离 |
| `docs/SOURCE_POLICY.md` | main blob `4fed7b2841fe9034f953b455667c0907a05509ea` | 中国官方来源优先、精确定位、法域/日期/版权 |
| `docs/PROJECT_WORKFLOW.md` | main blob `9c9baebe518aa527d95372ecd98e059bde667093` | V0.5 G0—G7门禁、单课主PR和不合并规则 |
| `docs/G6_ACCEPTANCE_SCOPE.md` | main blob `d47e630bdd7f494c7e01d0a00a41ccd89732dffb` | G6评分、独立审稿及G7边界 |
| `docs/GRAPH_SPEC.md` | main blob `c17d171a8267b0cb8a7a95bba0859608d102dfad` | 节点、关系和学习状态约束 |
| `prompts/roles/00_COORDINATOR.md` | main blob `c23d0b5ae5a13751024d115b15e238316bffd46e` | 总编辑G0角色边界 |
| `prompts/roles/01_SOURCE_RESEARCHER.md` | main blob `e5b877fdc56d9a1fef417a97a8f63e85c960b70e` | G1资料研究职责边界 |
| `templates/HANDOFF.md` | main blob `caaea651fb131f9c02a5214b39abdaa017573b88` | 交接记录格式 |
| `finished-lessons/01-A/教材.md` | main blob `15bd21468eba2d37bd0571d878f42052db1e6a5e` | 已确认中文阅读版表达参照 |
| `finished-lessons/01-F/教材.html` | main blob `477b7f0a5db8daf3cb0baf2409de11551dda540a` | 已确认正式学生版表达、结构和术语参照 |
| `finished-lessons/01-F/课后练习.html` | main blob `2c286820d3729c34baca47f415302e39b1d3f272` | 学生题目与答案隔离参照 |
| PR #71 `curriculum/lesson-map-02-10.csv` | 分支 `curriculum/phase-01-architecture`，blob `53c58bc13dc0ecb341e12284dba7a717bd7b79a7` | 02-A候选课程行 |
| PR #71 `curriculum/phase-01-architecture.md` | 同分支，blob `512a18366672b7daf86d9d9eff6d93e28f58697a` | 单元02核心问题、范围和出口产出 |

## 2. GitHub真实进度核验

- Issue #70仍为Open；PR #71为Open/Draft/未合并，head `df52377ef735773b18e9829acfa7755d63b27491`，尚无正式PR review提交或评论。故02-A地图是**待审课程提案**，不是main已批准文件。
- PR #75当前为Open/Draft/未合并，head `e44f87f877793a97bf30fdf5625be101c56a4bbb`。其10月31日首次G6审查曾为90/100、Critical=0、Major=1；11月1日定向复审报告（blob `69b98a27f1b43e67459a459ae9812272e0a20e97`）关闭M1及m1—m5，确认G6-content-pass；最新评论及G7预检显示G7-in-progress，PDF、ZIP外部解压、构建脚本独立复跑和最终版权/再分发核验仍待完成。
- PR #75分支中的 `docs/WORK_QUEUE.md`（blob `b3fd99b4d326b9b50e04696bfdf7e4613f168071`）已把既有教材审稿/发行收尾与后续课程生产分成A/B两条队列；该文件仍在Open PR分支，尚未进入main。

02-A启动后，已在PR #75分支将01-G G7收尾归入A线、02-A教材生产归入B线，并登记受控并行G0例外；当前队列blob为`99813b57d46641eac7dad14a91063d9457f1f26e`（后续状态摘要修订另有提交）。README状态摘要与PR #75正文也已在该分支更新，均未进入main。
- 远端分支搜索未发现既有 `lesson/02-A` 分支；本轮新建该分支。未发现已有02-A教材主PR。

## 3. G0核对表

| 检查项 | 结果 | 证据/说明 |
|---|---|---|
| 课程顺序 | 通过（候选） | 02-A位于单元02首课，承接第一单元 |
| 课程标题与60分钟预算 | 通过（候选） | 与PR #71 02-A行一致 |
| 核心问题与知识范围 | 通过（候选） | 聚焦股票所代表的权益、股数/持股比例、有限责任 |
| 稳定节点与题号映射 | 已建立候选映射 | K-02-A-01/02/03分别对应Q-02-A-01/02/03 |
| 目标可观察性 | 通过（候选） | 分别要求解释、计算/辨析和边界判断 |
| 先修激活 | 已提出 | 回顾01-C股票权益与债权基础；正式requires边留待G3图谱审查 |
| 相邻课程边界 | 通过（候选） | 02-B至02-F的详细主题不提前讲授 |
| 资料/法律风险 | 已登记，未核验 | 公司法人财产、股东身份、持股比例权利含义、有限责任及例外需G1/G2核验 |
| 学生/教师隔离 | 通过 | 本轮没有创建答案或rubric |
| G0正式签收 | **待审** | 课程架构PR #71仍Draft；本文件等待负责人审阅 |

## 4. 当前阻断与风险

1. **架构依赖：** PR #71尚未通过负责人/独立审查。若第一阶段课程架构被调整，需同步核对02-A的课时、主题和范围。
2. **法律事实未核验：** 本轮没有开展G1；不把公司财产归属、股份权利、股东身份或有限责任的任何具体法律表述作为已核实结论。
3. **节点尚未冻结：** `curriculum/nodes-02.csv`状态均为`proposed`，`source_ids`暂空；G0签收后才进入G1，G3再确定图谱关系。
4. **01-G发行收尾仍在进行：** 02-A仅并行启动G0范围设计，不改变课程学习顺序，不自动解锁02-A G1或G7。

## 5. 下一步放行条件

课程负责人审阅本G0候选范围，确认或修改三个节点、题号、60分钟预算与相邻课程边界；并确认PR #71课程架构提案的适用版本。签收后，下一角色为01资料研究员，进入G1；G1只收集和记录来源，不撰写学生教材、不提供学生题答案。
