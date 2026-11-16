# 01-G G0范围预检与审查记录

- 日期：2026-10-30
- Issue：[#74](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/74)
- 主PR：[#75](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/75)（Open / Draft / 未合并）
- 分支：`lesson/01-G`
- G0原始审查基线：`main@6984dbd011cf6796c3cb221844bea21254583dba`；2026-10-30同步复核：最新main `918bb884e7c9cb8fc3e60e05df87f7945018f0e0`，合并提交 `5412e0082c97d81818d050b67f781a59079e310b`
- 关卡：G0课程范围与立项
- 审查性质：总编辑作者侧预检；不是独立审稿人、持证金融/法律专家或真实学员验证。
- 当前结论：**G0-pass已由项目负责人于2026-10-30明确签收；G1资料研究已启动。**

## 1. 实际读取的仓库基线

| 文件 | 基线blob SHA | 用途 |
|---|---|---|
| `README.md` | `a009b47ea7f6cfa493a96ac7a5f669b5a7001c10` | 项目定位、私有仓库原则、01-A至01-D归档情况 |
| `PROJECT_PLAN.md` | `8877f16243e9e34e26df0918132cc415778d286c` | G0—G7门禁、01-G综合复习定位、100分制单元出口 |
| `docs/CONTENT_STANDARD.md` | `3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f` | 中文表达、学生版/编辑版分离、先案例后术语 |
| `docs/PROJECT_WORKFLOW.md` | `9c9baebe518aa527d95372ecd98e059bde667093` | 单课Issue/分支/主PR和G0—G7交付流程 |
| `docs/SOURCE_POLICY.md` | `4fed7b2841fe9034f953b455667c0907a05509ea` | 中国A股来源优先级、claim核验、版权纪律 |
| `docs/SOURCE_STANDARD.md` | `cabc0ae15fc8c7e25b4772e0676846de98a58f68` | source card与claim ledger字段 |
| `docs/GRAPH_SPEC.md` | `c17d171a8267b0cb8a7a95bba0859608d102dfad` | 稳定节点、关系语义、先修无环规则 |
| `curriculum/nodes-01.csv` | `ef484b9e63c20ba872b70686226ec64d7a78cdb2` | 21个节点及01-G三个节点的目标/题号 |
| `curriculum/edges-01.csv` | `6fdaab5bf4bffa77b0e42ed8049464a8a75f5832` | 35条关系及01-G先修关系 |
| `curriculum/lesson-map-01.csv` | `2dfbb53e75443b887b84ed7d25d00df31ef04feb` | 01-A至01-G课程顺序和单课时长 |
| `sources/sources.csv` | `d5f29769ff3f86496c946840eaf296c8beef9e98` | 01-G现有种子来源与版权/访问状态 |
| 01-A学生教材 | `finished-lessons/01-A/教材.md`，blob `15bd21468eba2d37bd0571d878f42052db1e6a5e` | 中文文体、连续案例、术语解释和独立练习 |
| 01-F学生正文 | `lessons/unit-01/01-F.md`，blob `b06f9e63aa4858e57bdd0756182b98b2b5308e55` | 近期正文风格、范围限定、资金关系与登记变化 |
| 01-F G0范围记录 | `reviews/01-F-g0-check.md`，blob `819c258b1e744683b6309bcd2eeece15e5e59b05` | 相邻课程边界、风险与双队列管理参考 |
| 01-F G3自查记录 | `reviews/01-F-g3-check.md`，blob `3e919b6cdafa02ea9598c661e290b26cb74dbaac` | 01-F G3尚待负责人采纳的状态 |
| 01-F G6定向复审 | `reviews/01-F-g6-targeted-rereview-20261029.md`，blob `3418426e3516117471c2f09ebc153b3c576baa33` | 94/100、Critical=0、Major=0、Minor=1的内容复审状态 |
| 01-F G7预检 | `reviews/01-F-g7-preflight-20261029.md`，blob `35eb672f101197dcbd16272724f51018071e8d97` | CI、构建和版权阻断状态 |

本次读取的是GitHub远端文件，不以其他对话记忆替代仓库内容。

## 2. 课程与节点检查

- [x] 01-G位于01-F之后，是第一单元最后一课；没有更改课程顺序。
- [x] 沿用既有 `K-01-G-01/02/03` 和 `Q-01-G-01/02/03`，未新增或重编号。
- [x] 三节点的既有目标分别对应综合图示、融资情景分析和100分单元出口。
- [x] 节点时间为15+15+30=60分钟；没有把课程映射中重复的单课60分钟相加为180分钟。
- [x] 明确01-G以综合迁移为主，不把前六课教材重新拼接，也不临时增加未教学考点。
- [x] 明确学生作品、答案隔离和不采集真实学员个人数据。

## 3. 图谱结构检查

对当前main远端 `nodes-01.csv` 与 `edges-01.csv` 进行CSV解析及结构检查。该检查是本轮工具环境中的文件级结构预检，不是GitHub Actions/CI执行。

| 检查项 | 实际结果 |
|---|---:|
| 节点数 | 21 |
| 类型化关系数 | 35 |
| `requires`关系数 | 30 |
| 重复节点ID | 0 |
| 缺失关系端点 | 0 |
| 自指关系 | 0 |
| `requires`依赖环 | 未发现 |
| 01-G节点 | 3个，均存在 |
| 01-G相关关系 | 8条，均为planned |

三个01-G节点均已在图谱中登记，正式题号均存在。当前关系结构可以支撑G0范围设计；这不等于G3已确认每条先修关系在教学上都必要。

## 4. 前课状态与实际依赖风险

### 01-E

PR [#69](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/69)（原始编纂PR）当前仍为Open/Draft/未合并；但Private学生学习版v1.0.0已于2026-10-30批准并归档至`finished-lessons/01-E/`。manifest记录G6为90/100、Critical=0、Major=0，13页PDF视觉抽查仍待完成、HTML为主要阅读版。归档manifest中的教材、练习、SVG、自检卡及图谱源文件SHA与`lesson/01-E@f5701e6288582ee8123b36a171e79b3acc680634`对应文件一致。01-G引用时应固定学生版manifest和文件SHA；不能把原始PR仍为Draft误写为学生版未发行。

### 01-F

PR [#72](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/72) 已于2026-10-29合并；归档PR [#73](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/73) 已于2026-10-30合并。当前main已包含`finished-lessons/01-F/` Private学生学习版v1.0.0。

01-F manifest记录G6为94/100、Critical=0、Major=0、Minor=1，负责人已批准Private学生版发行；manifest的G3字段同时注明未找到单独签收评论。因此不能把PR #72/#73合并、G3单独签收和Private发行批准混为一谈。来源许可未确定项仍限制公开再分发。

### 01-A至01-D

01-D Private学生学习版v1.0.0已归档至`finished-lessons/01-D/`；原始编纂PR #67仍为Open/Draft。其G6为95/100、Critical=0、Major=0；17页PDF未存入GitHub，仍在原始构建会话。历史PR、答案安全、来源许可和设备测试不能因学生版归档而自动视为全部结案。详见`docs/WORK_QUEUE.md`。

## 5. 现有01-G来源种子检查

当前节点预设三个来源ID：

- `SRC-IMF-02`：IMF 2017银行基础概念材料。索引记录为`seed-verified-page`，但这不等于其已支持01-G每一条综合主张；仍需逐项定位。
- `SRC-SZSE-02`：深交所2019年股票基础投教材料。需要检查具体内容与本课综合目标的相关性及适用边界。
- `SRC-SZSE-04`：深交所2019年《走进股票市场》。索引明确指出其与`SRC-SZSE-01`同标题、同URL，为重复索引；此前存在网页直连超时记录。不能把重复ID算作两份独立证据。

三条种子来源的license字段均为“未确定”。本阶段没有打开并逐条核验它们对01-G具体主张的支持，也没有确认转载许可；G1必须如实处理。

## 6. G0范围预检结论

| G0条件 | 结论 | 说明 |
|---|---|---|
| 课程顺序与定位 | 通过 | 01-G明确为01单元综合出口 |
| 稳定节点与正式题号 | 通过 | 三节点、三题均已存在 |
| 可观察产出 | 通过 | 结构图、情景分析和正式验收均可检查 |
| 课时口径 | 通过 | 节点15+15+30分钟，共60分钟 |
| 前课边界 | 有条件通过 | 01-D/01-E Private学生版已归档，01-F Private学生版已归档且相关PR已合并；仍须固定manifest/文件SHA，并区分G3签收、G6内容审查和发行批准 |
| 图谱结构 | 通过 | 21节点、35边、30 requires，无重复ID、悬空端点或先修环 |
| 来源与版权 | 待G1/G2 | 种子来源尚未完成本课主张核验，license未确定 |
| 独立审稿与发行 | 未启动 | G6/G7不是G0范围 |

**负责人签收记录：2026-10-30，项目负责人明确表示认可G0范围并同意进入G1。G0状态更新为`G0-pass`。** 此签收仅确认范围、课程顺序、稳定节点、60分钟预算和边界；不代表G1来源研究已通过独立审查，也不代表G2或后续门禁通过。

## 7. 下一阶段准入条件

G0已签收，G1资料研究员已启动。G1首批交付包括：

1. `sources/01-G-g1.md`：来源卡、访问记录、法域/时间、精确定位、版权状态和研究缺口。
2. `sources/sources.csv`：仅增量更新；处理重复来源时保留历史ID并写清规范化策略，不静默删改既有ID。
3. G1交接记录：列明哪些资料仅作一般金融概念参考，哪些适用于中国A股，哪些仍未验证。

G1不等于G2；没有精确claim→source映射的主张不得进入学生教材。


## 8. 2026-10-30 main同步与自动化检查复核

- G0原始审查时的main基线为`6984dbd011cf6796c3cb221844bea21254583dba`。main后续更新至`918bb884e7c9cb8fc3e60e05df87f7945018f0e0`；已通过两父合并提交`5412e0082c97d81818d050b67f781a59079e310b`同步进`lesson/01-G`。
- GitHub compare确认当前`main`是`lesson/01-G`的祖先，分支behind=0；本次同步未发现双方修改同一路径文件的冲突，未使用force push。PR #75仍为Open/Draft，尚未合并到main。
- 同步前后课程图谱文件SHA保持不变：`curriculum/nodes-01.csv@ef484b9e63c20ba872b70686226ec64d7a78cdb2`、`curriculum/edges-01.csv@6fdaab5bf4bffa77b0e42ed8049464a8a75f5832`。因此原结构预检结果仍适用：21个节点、35条关系、30条requires；本次main同步未改变01-G稳定节点或先修关系。
- Actions run `41042581261`（同步前HEAD）失败；其`structure` job显示`runner_id=0`且steps为空。同步后run `41046398762`以failure结束，`structure` job steps为空、日志接口返回BlobNotFound；最新HEAD run `41047787307`同样失败，`structure` job steps为空、日志接口返回BlobNotFound。当前没有证据表明图谱验证步骤实际执行，故状态应记为`CI-not-executed / validation inconclusive`；不能将其写成课程图谱校验失败，也不能宣称CI通过。
