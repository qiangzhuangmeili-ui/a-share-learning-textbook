# 01-C｜G6启动证据预检→独立审稿人交接（2026-10-23）

- **对话角色/本次任务**：此前实际参与G3—G5写作的作者同一ChatGPT会话，本轮只做审稿资料核对、法规选段复核、候选版安全检查及独立审稿启动包。**本人不符合独立审稿身份，不出五维评分或`G6-content-pass`**。
- **日期/课号/节点ID**：2026-10-23；01-C《股票与债券的本质》；`K-01-C-01/02/03`、`Q-01-C-01/02/03`。
- **仓库/分支/关联Issue或PR**：Private `qiangzhuangmeili-ui/a-share-learning-textbook`；`lesson/01-C`；Issue #64；单课主Draft PR #65（不合并、不发布）。
- **已冻结候选版本**：学生正文+题目+卡片候选commit `cc1a59c05abd2be4c2e17f905a0a0fb49ea92b3d`；此次GitHub `compare_commits`验证从候选到G6启动前的三个提交仅涉及`docs/WORK_QUEUE.md`和两份`reviews/01-C-g5-*.md`，学生内容字节未改。对应blob：教材 `a48322476cded9961922f42ba647773eff09f4e2`；正式题 `b8de7c000097e0c7f75b1054c37ead83b5e719b6`；六卡 `41b2927e10f44d9b06c85f29c30ea9eb63c156fc`。
- **实际读取文件**：G6角色`prompts/roles/07_INDEPENDENT_REVIEWER.md`、`docs/G6_ACCEPTANCE_SCOPE.md`、`docs/CONTENT_STANDARD.md`、`docs/PROJECT_WORKFLOW.md`、`docs/SOURCE_POLICY.md`；学生文档与练习、六卡、三SVG、课程nodes/edges、G2 ledger/source索引、G5交接。
- **本次创建/修改路径**：
  1. `reviews/01-C-g6-preflight.md`：实际五维**预检**与法规证据、图谱/题卡/源码自检结果，首次commit `059a46f5610334dfb8dcaecb2ab0a23638971d02`，后续安全删去正式题验算表达式commit `b521c23a20345f7785ff6d472d3710f3aec2fd0a`。
  2. `reviews/01-C-g6-independent-review-brief.md`：交给独立新上下文的固定SHA、必读文档、审稿步骤、五维评分与权限边界；commit `5bf3dccc622ba235f9a1495bd16b07d629e52c0c`。
  3. `docs/WORK_QUEUE.md`：记录独立G6待完成及安全审计风险；commit `ccaf614146f14822ba24f0ba0589bbe18d9fea0d`。
  4. 本`reviews/01-C-g6-preflight-handoff.md`，以GitHub返回最终commit为准。
- **已核实事实**：官方商务部转载2023公司法第3/4/116—117/194—195/200/236—237/242条；审计署转载2006破产法第41—43/109/110/113/132条；证监会2023年第222号令官方26页PDF实际对第1—2页使用截图核读第2/5/8条；2026年8月企业破产法二审稿为**草案**，截至8月底官方现行法律目录仍列2006版本。以上为选段核对，非2026年10月立法变化的穷尽性证明。
- **校验方法与实际结果**：GitHub远端fetch_file/compare_commits+V8 JS内存解析——21节点/35边、30条requires拓扑扫描21/21无环，30 G2主张/23允许状态/18来源ID无缺失；3个隐藏正式题锚点，各节点两张，共六张唯一卡，类型`recall/compare/apply/connect`齐全；所有卡未带答案引用且不会翻卡自动判定掌握；三张原生SVG有语义文本和图后替代说明。正则第一次误报合法的Q锚点，改成只扫描学生可见段落和卡片front/hint后误报消失。**非Actions CI、非浏览器渲染、非真实学员试用**。
- **已知预检观察**：中文导读使用“一万元”却没有后续对应资金假设；术语“共益债务”缺少零基础解释；Q3建议5分钟可能负荷较大但标为允许延长的试行建议。这些为**独立审稿需判断的风险线索**，非独立审稿人确定的Minor/Major结论。
- **未核问题/阻断**：教师标准答案和完整rubric没有用户指定的独立受控目的地，未生成；缺独立于G1—G5作者上下文的G6审稿人/报告；最新立法时效需按审稿/发布时重查。**安全历史提示**：首次G6预检commit一度将考试题对应的部分数学验算分析写到`reviews/`；当前树随后移除，但Git历史仍可读。后续G7**必须只用安全白名单导出和审查历史，绝不将本仓库及其历史直接公开**。
- **门禁**：`G6-author-preflight-DONE / independent-review-NOT PERFORMED / scored-pass-NOT CLAIMED / teacher-rubric-BLOCKED`。项目负责人未签发`editor-approved`，G7未做。
- **下一角色与必做**：使用真正独立的新审稿上下文/编辑人员；按`reviews/01-C-g6-independent-review-brief.md`和上述候选SHA，独立核实、中文精读、静态图解、题目评分合同；拿到授权保管的评分资料后按五维20/30/20/20/10实际评分，给出Critical/Major/Minor和定位。身份不得假冒专业人士；若独立性或资料不足则明确blocked。只能在原Draft PR #65留独立审稿报告/评论，不自动merge、不改Public、不擅自启动G7。
