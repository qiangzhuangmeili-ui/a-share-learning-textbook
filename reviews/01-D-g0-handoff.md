# 01-D G0 → G1 角色交接（2026-10-24）

- **课号与节点**：01-D《金融资产的主要类型》；`K-01-D-01/02/03`，映射 `Q-01-D-01/02/03`。
- **当前Issue与工序**：https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66；G0范围、候选来源、先修预检已提交待编辑签收；G1来源正式采集尚未开展。
- **本关使用角色**：`prompts/roles/00_COORDINATOR.md`；下一关 `prompts/roles/01_SOURCE_RESEARCHER.md`。
- **基线**：仓库Private，`main@b7c697161194cf9a53a51a8dd85bcabe661c8781`；实际创建 `lesson/01-D`；参考 `AGENTS.md`、`README.md`、`PROJECT_PLAN.md`、`docs/CONTENT_STANDARD.md` V0.6、`docs/PROJECT_WORKFLOW.md` V0.5、`docs/SOURCE_POLICY.md`、`docs/HANDOFF_PROTOCOL.md`、`curriculum/nodes-01.csv`及`edges-01.csv`，与01-A/01-B学生成品首段及01-C最新PR #65状态对照。
- **GitHub实际提交文件**：
  1. `blueprints/01-D.md`（G0目标、双分类轴、时长、正式题边界、八项未完成练习素材），commit `4610d6c30c294bca597838a4e997225f03c05a9b`。
  2. `reviews/01-D-g0-source-scout.md`（候选原始资料及访问范围、2026监管征求意见现行性提示），commit `f98fa231a4da0ff8553f6dec8c66a0a54fbb31f1`。
  3. `reviews/01-D-g0-check.md`（21节点/35边/30先修/无环0悬空自检），commit `a636d5401dae1c01680cc6c017da3a2545a9f6e9`。
  4. `docs/WORK_QUEUE.md`（A历史审稿、工程、安全及01-C私有发行范围，与B后续课程生产分开），commit `09858f1395e9c452c601c9f15b0c6f371723a4a2`。
  5. 本文件 `reviews/01-D-g0-handoff.md`（本提交记录；其自身SHA和主PR由GitHub提交/PR详情为准）。
- **资料研究实况**：实际打开/检索了中国证监会第104号令法规文本、2026-10-09修订征求意见公告、上交所ETF学习资料索引、美国SEC资产类别投教。标候选、法域、时效和许可待审；没有创建G1 source cards或G2 claim ledger，也没有验证ETF全品种法律结论。
- **实际自检**：对GitHub读取的node/edge/lesson-map/source-index CSV在内存执行JS计算：21节点、35边（30 requires / 2 related_to / 2 contrasts_with / 1 applies_to）；无重复node、悬空边0、requires拓扑21/21无环；课程三节点及三题映射对应；main源索引12条ID唯一。**未执行GitHub Actions/Python课程测试、G6独立审稿或G7发布验证**。
- **未解阻断**：G0编辑确认；中文权威基金法与ETF规则的G1原始段落和版权；2026-10-09征求意见稿的后续实际生效情况；法律/产品/风险主张逐条G2审核；导师答案独立私有隔离；01-A/01-B既有审稿/G7工程及旧Git历史安全。
- **G1允许**：仅在G0范围被负责人复核后采集中国原始法源、上交所ETF文章原文/版本和产品披露，给正式唯一source ID，追加`sources/sources.csv`并写3个主题source cards与G1审查；资料访问受限须写unverified。
- **G1禁止**：不得把美国规则当中国规则；不得把ETF错写成仅一个底层资产类别；不得把征求意见稿写成已生效；不得自动撰写正式学生题答案、教师rubric或宣称G4正文/G6通过/G7发行。
- **本次真实主PR**：https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67（#67；Draft/open；base=main；head=lesson/01-D；G0首次回读时5次提交/5个改动文件；未合并）。
- **PR管理**：单课主Draft PR以`lesson/01-D`为head、`main`为base；G1—G7在同一主PR按阶段提交记录。未获授权不合并、不发布、不修改仓库Private状态。

**阶段标记**：`G0-artifacts-committed / scope-self-check-complete / editorial-approval-pending`。