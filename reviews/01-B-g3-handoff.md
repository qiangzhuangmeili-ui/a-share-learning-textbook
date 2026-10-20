# 跨对话交接单：01-B G3教学设计与图谱（2026-10-20）

- **对话角色/本次任务**：角色03教学设计师 + 角色06知识图谱建模师；把G2的已证实/有条件证据转化为学生可自主阅读的**60分钟课程教学蓝图**，并进行稳定节点和考试ID对齐。
- **日期/课号/节点ID**：2026-10-20；`01-B`；`K-01-B-01`、`K-01-B-02`、`K-01-B-03`；考题`Q-01-B-01/02/03`。
- **仓库/分支/关联Issue或PR**：Private `qiangzhuangmeili-ui/a-share-learning-textbook`，上游G0 Issue #38/PR #39、G1 Issue #40/PR #41、G2 Issue #42/PR #43，**均未正式合并**；本G3 Issue #44 https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/44；工作分支`design/01-B-blueprint-graph`，以G2 PR #43 head `2ad286e522778669e7217d8cecba7e0ec4f3fdeb`建分支。
- **实际已读取文件及SHA**：`AGENTS.md`、`README.md`（G3角色流程要求）、`PROJECT_PLAN.md`、`docs/PROJECT_WORKFLOW.md`、`docs/CONTENT_STANDARD.md`、`docs/SOURCE_STANDARD.md`、`docs/SOURCE_POLICY.md`、`prompts/roles/03_INSTRUCTIONAL_DESIGNER.md`、`prompts/roles/06_GRAPH_ARCHITECT.md`、`templates/HANDOFF.md`、`blueprints/01-B.md` G0、`reviews/01-B-source-review.md`、`curriculum/lesson-map-01.csv`、`curriculum/nodes-01.csv`、`curriculum/edges-01.csv`、`sources/claim-ledgers/01-B.csv`、`sources/sources.csv`、`docs/WORK_QUEUE.md`。读取SHA本轮已精确取得的包括`nodes-01.csv=5602857026cc52835e8bb5f5ad2ba297a57709a3`（变更后）、`edges-01.csv=c6203cedfe82878bed1b9de01cfba03690bf3a40`（未改）、`01-B-alignment.csv=303602be781246bdeb3f2e80f8149be3deeb5512`；其它路径当前SHA请GitHub回读，**不猜测**。
- **本次实际创建/修改文件**：
  1. 修改`blueprints/01-B.md`为V0.2 G3草案：课程目标、先修、60分钟阅读栏目、3组完整示范/半提示/新情景迁移、三种易错概念、复习方案及证据禁用边界（GitHub提交`f648a3e36953b40116c985f37a51f315a4ce1d40`）。
  2. 新建`blueprints/01-B-alignment.csv`：3节点的目标→示范→撤提示→G5题ID→原始证据→禁用断言及复习对齐（`9e7dbe1692dd4921e8e093ae4748df346ec387e2`）。
  3. 修改`curriculum/nodes-01.csv`的B三行**仅objective与source_ids**，其余全部未改；G2中国法源优先（`dc6ca19db42c32f2bae2e8bc6d8bfa1a37d2a564`）。
  4. 新建`reviews/01-B-graph-check.md`：图谱兼容性与结构检查（`5270629284e6e5979496f4143cd7bf609f4701d9`）。
  5. 新建`reviews/01-B-design-check.md`：目标、教学方法、形式要求与阻断复审（`9161571ceaade8f79a9f3fb7085f58b941ae23ef`）。
  6. 新建**本交接单**`reviews/01-B-g3-handoff.md`；本文件后续提交SHA以GitHub工具返回值为准。
- **工具执行结果**：已在GitHub成功建立Issue #44与`design/01-B-blueprint-graph`分支；已经真实写入上面前五份文件，本交接单亦写入该分支。PR创建及最终CI结果在本文件写作时**尚未返回**，必须后续回读并在Issue/PR讨论区追记结果；不可预先宣称G3通过。
- **已证实事实及来源编号**：主要来自G2 `C-01-B-001–006`（中国商业银行法/民法典双合同与BoE一般原理边界）、`C-01-B-008–014`（证券融资与发行销售分类，含历史资料）、`C-01-B-015–024`（公司法、证券法及2023证监会第222/205号令下普通股/公司债基础性质与资格）。**证据状态不是统一通过**：2012历史投教、英国央行理论、教育推论及沪深IPO适用范围各有明示限制；`C-01-B-007/022/025/026/027/028`是阻断性错误主张，只供编辑防错。
- **未核问题/假设/阻断错误**：上游G0—G2尚未被编辑正式放行；历史2012投教部分过期、深交所2019种子链接仍打不开、第三方长文/图片许可未知；第205号令不能泛化覆盖北京证券交易所，第222号令不能替代所有债券规则。60分钟与7/30日复习均是教学设计预计安排**未做真实新手计时试验**；禁止机械转贷存款、直接融资无中介、债券或股票保证收益等错误写入学生教材；不产生学生答卷或掌握记录。
- **校验命令及结果**：通过GitHub远端读取6份CSV（`nodes-01.csv`、`edges-01.csv`、`lesson-map-01.csv`、`01-B-alignment.csv`、`sources.csv`和`01-B.csv`），在JS中按ID关联逐行验证并DFS检测`requires`环：**21节点/35关系/29条requires/0无效端点/0环/三行对齐0缺失source ID/0缺失claim ID/题ID-锚点-15分钟时长0不一致**；`lesson-map`三个micro行上的60分钟表示同一课属性，而非180分钟。Github Actions CI另行回读，不与本地结构校验混称。
- **任务门禁**：**G3可审阅草案已交付，但G3未正式批准**；G0/G1/G2独立Draft链保持未合并，不能把同一AI两角色视作独立人类金融专家审核。G4、G5、G6、G7未开始通过，不合并main、不向外公开、未经授权不导出正式发行版。
- **下一角色、必读输入、仅允许完成工作**：G3须先编辑审阅；获批后交给角色04正式教材作者，必读`prompts/roles/04_CHINESE_TEXTBOOK_WRITER.md`、`docs/CONTENT_STANDARD.md` V0.4、`blueprints/01-B.md` V0.2、`blueprints/01-B-alignment.csv`、`sources/claim-ledgers/01-B.csv`、`reviews/01-B-source-review.md`及图谱文件。只在新Issue/分支/Draft PR产`lessons/unit-01/01-B.md`及**原创**插图与语言映射审核材料；**不能提前写G5教师答案或修改学员成绩，也不得越过G6/G7公开。**
