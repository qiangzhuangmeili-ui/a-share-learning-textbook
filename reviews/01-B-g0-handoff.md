# 01-B G0→G1 真实交接单（2026-10-20）

- **对话角色/本次任务**：00项目总编辑；按`prompts/roles/00_COORDINATOR.md`执行。期间进行少量G1候选原文预检，但**没有**代替角色01完成全部G1来源卡和审查。
- **日期/课号/节点ID**：2026-10-20；01-B；K-01-B-01、K-01-B-02、K-01-B-03（均未mastered）。
- **仓库/分支/Issue**：`qiangzhuangmeili-ui/a-share-learning-textbook`（Private）；`lesson/01-B-g0-scope`；Issue #38；基于PR #37 head `62fa7aac4f265298c89d66f5638f47bb66a00eb9`。
- **核心读取文件**：`AGENTS.md`、`README.md`、`PROJECT_PLAN.md`、`docs/PROJECT_WORKFLOW.md`、`docs/CONTENT_STANDARD.md` V0.4、`docs/SOURCE_POLICY.md`、`docs/SOURCE_STANDARD.md`、`docs/GRAPH_SPEC.md`、`curriculum/nodes-01.csv`、`curriculum/edges-01.csv`、`curriculum/lesson-map-01.csv`、`blueprints/01-A.md`、`lessons/unit-01/01-A.md`、`reviews/01-A*.md`以及role 00/01。各文件经GitHub按上述基线ref读取。
- **本轮在分支创建的文件**：`blueprints/01-B.md`、`reviews/01-B-g0-check.md`、`docs/WORK_QUEUE.md`、本交接单。`main`未改；教师答案与学生作答未写入。
- **实际GitHub动作**：新建G0 Issue #38；在01-A Issue #17添加待办评论；建立`lesson/01-B-g0-scope`分支；将以上文件提交GitHub；关联G0 Draft PR **#39**：https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/39（base `review/01-A-html-pdf-preflight`；未合并）。当前变更既有提交SHA示例：`ddd5b2d98284c4218aa2385e3e3ad45518c36ad2`（蓝图）、`ae1ad969a4e149776caf68050ac8b81f6713eabe`（审查）、`dbec10a911d135932720507c955f9d7fa2e775ea`（工作队列）。
- **资料初检**：中国证监会2012年《证券市场主体——证券发行人和证券投资人》已定位“什么是证券发行人/证券投资人”小节；IMF 2017银行中介文章已读；英国央行2014货币创造摘要已读；深交所2019投教文章当前直开超时。以上仅是**候选调研**，非G1/G2通过。
- **结构核验**：GitHub读取的`nodes-01.csv`含21节点、`edges-01.csv`含35边、`lesson-map-01.csv`含21微目标；01-B对应3节点与3题号；本轮没有修改图谱。GitHub Actions对首次PR head `f7a92d274042689953def767acdcdabe00f305fb` 的 `Validate curriculum graph` run 39444777339 已 `completed/success`；另已实际检查无重复node ID、无缺失边端点和无requires环。后续文档修订的最新CI结果以PR检查为准；01-B教材/题库尚不存在，无法宣称已校验。
- **已完成门禁与证据**：G0范围定义和内部结构自检文档已形成；**G0正在待审核状态**，没有独立外部签署；G1—G7不通过。
- **阻断与未核问题**：中国现行公司法/证券法及发债发行具体规定未做条文核查，相关合法性不能直接写入教材；深交所原始网页超时；版权/真实读者体验/独立审稿未完成；01-A自身仍处G6且G7阻断。
- **下一角色（01来源研究员）必读**：本蓝图、`reviews/01-B-g0-check.md`、`docs/SOURCE_STANDARD.md`、`docs/SOURCE_POLICY.md`、`sources/sources.csv`、`prompts/roles/01_SOURCE_RESEARCHER.md`。仅允许建立01-B G1来源卡与来源审查记录、经过真实核查后更新来源目录；不得直接编写G4正式学生正文或教师参考答案，不得将未核依据冒充已核。
