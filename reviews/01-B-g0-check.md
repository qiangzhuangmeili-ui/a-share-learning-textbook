# 01-B G0 立项独立检查记录（2026-10-20）

> 范围审查人：项目总编辑（同一AI协作系统，**非独立外部金融/中文审稿人**）  
> 来源基线：`review/01-A-html-pdf-preflight` commit `62fa7aac4f265298c89d66f5638f47bb66a00eb9`（PR #37 head）；本审查为G0内部结构核对，**不宣告G6通过**。

## 一、实际从GitHub读取并核对

- `AGENTS.md`、`README.md`、`PROJECT_PLAN.md`、`docs/PROJECT_WORKFLOW.md`、`docs/CONTENT_STANDARD.md` V0.4、`docs/SOURCE_POLICY.md`、`docs/SOURCE_STANDARD.md`、`docs/GRAPH_SPEC.md`、`prompts/roles/00_COORDINATOR.md`、`prompts/roles/01_SOURCE_RESEARCHER.md`。
- `curriculum/lesson-map-01.csv`：21行微目标，其中01-B 3行共享一节60分钟；本课原有输出“三种融资路径比较表”，状态均为`planned`。
- `curriculum/nodes-01.csv`：除表头21个节点；01-B三个稳定node ID，题号Q-01-B-01/02/03，目标锚点分别`#node-K-01-B-01/02/03`、估计各15分钟，状态`planned`。
- `curriculum/edges-01.csv`：除表头35条边；已列`K-01-A-03→K-01-B-01/02`的`requires`，`K-01-B-01/02→K-01-B-03`的`requires`，并与01-C/01-F/01-G连接。
- `lessons/unit-01/01-A.md` V0.3：实际以小王储蓄、小李面包店、银行存贷款两份合同为主线，专业定义采用规范书面语；不在学生版展示编辑ID；历史统计复杂概念转选学。
- `blueprints/01-A.md` V0.4、`reviews/01-A.md`、`reviews/01-A-reader-trial-protocol.md`和`reviews/01-A-visual-preflight.md`：G6实际结构化75分；PR #37版式/离线PDF预检有实证，但独立审稿、真人试读及完整发布门禁未通过。

**本次未修改**原有21节点/35边CSV或`main`；新建的是01-B课程G0草案与审查记录。既有requires边仍为编辑提出的先修假设，未以学习实验验证其必要性。

## 二、来源候选首轮核查（非G1/G2批准）

|来源|本轮确切查到的内容|已知限制|下一关任务|
|---|---|---|---|
|中国证监会《证券市场主体——证券发行人和证券投资人》（2012-04-23）|`https://www.csrc.gov.cn/csrc/c100211/c1452110/content.shtml`，开篇第1/2问明确发行人与投资者身份，以及银行借款/发行证券的融资分类|历史投教解释，不能替代2026公司法、证券法和债券发行规则；全文转载许可未核|G1补精确定位及现行法依据|
|IMF Jeanne Gobat《Banks: At the Heart of the Matter》（2017-06-15）|`https://www.imf.org/en/publications/fandd/issues/series/back-to-basics/banks`，开篇、Making loans段有银行中介/期限转换解释|一般金融理论；其“Creating money”基于较旧乘数模型，不适合照搬现代中国银行货币创造|G1/G2与BoE交叉复核|
|英国央行《Money creation in the modern economy》（2014-03-14）|`https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-creation-in-the-modern-economy`，官方摘要说明银行不是机械地将储户存款原样贷出|来源为英国央行理论文章，不是中国银行监管细则；仅审阅HTML摘要|G1/G2决定正文采用的有限表述|
|深交所`SRC-SZSE-01`《走进股票市场》（2019-04-10）|仓库`sources/sources.csv`已有候选原始URL|`https://investor.szse.cn/warning/t20190410_566127.html` 本轮直开超时，不能声称全文复核|重试/检索同源材料并记录URL、日期、栏目定位|
|中国现行公司法、证券法及公司债监管资料|尚未在本轮形成可复核现行法条/适用日期的完整来源卡|**不得写“2026现行条款已核对”**|G1补原文、法域和生效日；G2逐条审阅|

## 三、教学/事实风险早期阻断表

|标记|重要性|问题|本阶段处理|
|---|---|---|---|
|B-G0-01|Major|把“银行受理储蓄”简化成“先取得小王2万元后再把同一笔钱借给企业”|课程目标要求区分不同合同与银行货币创造的边界|
|B-G0-02|Major|“直接融资”被误解为完全没有券商、交易所等中介参与|以**最终持有的权利关系**为核心区分，而非是否看见中介服务|
|B-G0-03|Major|把普通股写成需偿还本金或必然派息；把债券写成绝对无风险|G2补现行中国定义；G3例题和G5门槛强调核心差别|
|B-G0-04|Major|用面包店举例，暗示任意普通小店可以公开发A股或公司债|银行贷款与符合发行条件的股份有限公司分别设情境，必要条件留待G1核验|
|B-G0-05|Major|从01-A直接抄来未取得G6认可的出版结论|01-A只作为草稿先修引用，不宣称已经发布或学员掌握|
|B-G0-06|Major|教师量规落入学生教材Git/HTML/PDF或后续公开仓库历史|延续01-A的独立教师库与学生文件严格白名单，G5/G7另审|
|B-G0-07|Medium|课程从“发行融资”误跳到二级市场价格/交易|深入内容留在01-C、01-F及后续单元|
|B-G0-08|Medium|三微目标各有15分钟估计被误读为三节课|已明确为一节60分钟，5+15+15+15+10，属于待测时间预算|

## 四、G0内部审查结果与未完成

- [x] 已核对三个node ID、lesson ID、已有三题号、章节目标和先修关系的**现存结构**。
- [x] 已明确学习者作品、适用读者、课程边界与初步时间预算。
- [x] 已比对01-A V0.4规范与原教材用语层级。
- [x] 已进行部分官方候选来源直读，并记录失败URL及跨国适用限制。
- [x] 已明确01-A与01-B是两条不同Issue/PR工作流，不会继承01-A出版状态。
- [ ] 尚无**不参与主笔的人类编辑**对G0范围签署确认；本记录不能充作G6独立评审。
- [ ] 未对全部来源逐条构建G1来源卡，也未完成G2逐条claim ledger。
- [x] 已在 PR #39 初始 head `f7a92d274042689953def767acdcdabe00f305fb` 上观察到 GitHub Actions **Validate curriculum graph**：run `39444777339`，`completed/success`；同次独立脚本检查21节点ID无重复、35条边端点均存在、`requires`无环。
- [ ] 尚无01-B G4教材、G5题卡及原创图，不能运行其针对性内容/题卡构建测试；G0的CI成功不能替代以后关卡审稿。
- [ ] 不宣称获得第三方资料翻译/插图再传播授权。

**结论：G0立项材料及内部结构核查已形成，进入Draft PR等待正式审阅。下一步可准备G1来源调查，但在审阅前不得将研究候选提升为已核实的教材结论。G1—G7均未通过。**
