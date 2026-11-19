# 02-A G4中文学生教材交付自查｜2026-11-19

- 课程：02-A《股票代表什么：从持有股票到股东身份》
- 稳定节点：K-02-A-01、K-02-A-02、K-02-A-03
- 关联Issue/PR：#77 / #78
- 分支：lesson/02-A
- 阶段：G4中文学生教材撰写
- **结论：G4教材草稿与原创图示已交付；可交G5继续设计配套测评。此记录是作者自查，不是独立G6审稿或负责人发布批准。**

## 1. 实际读取的规范与输入

| 文件 | Ref | SHA |
|---|---|---|
| prompts/roles/04_TEXTBOOK_AUTHOR.md | main | d520211695a66314f4b95b3ca4d741d9807c01b1 |
| README.md | main | 592d3089f0a71ea0dfb7862998a8a9af1398d226 |
| PROJECT_PLAN.md | main | 8877f16243e9e34e26df0918132cc415778d286c |
| docs/CONTENT_STANDARD.md | main | 3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f |
| docs/SOURCE_POLICY.md | main | 4fed7b2841fe9034f953b455667c0907a05509ea |
| docs/PROJECT_WORKFLOW.md | main | 9c9baebe518aa527d95372ecd98e059bde667093 |
| templates/LESSON_TEMPLATE.md | main | 227d9bf5810cd1d5eed60650abd4d0647d0c8299 |
| templates/HANDOFF.md | main | caaea651fb131f9c02a5214b39abdaa017573b88 |
| prompts/roles/05_ASSESSMENT_DESIGNER.md | main | 8d94873c4b7040c5137bac1cccdf87d7f8cff3b1 |
| curriculum/lesson-map-02-10.csv | curriculum/phase-01-architecture | 53c58bc13dc0ecb341e12284dba7a717bd7b79a7 |
| blueprints/02-A-g3.md | lesson/02-A | 5f13c246549cb768565e342d33546d03d9ba1377 |
| reviews/02-A-g3-owner-signoff-20261119.md | lesson/02-A | 41bb8651e9612149ab5ad852407e2ce2c435663d |
| reviews/02-A-g3-check.md | lesson/02-A | e53a5df0ed17ed8757dc96b711a97fb097bcf1b7 |
| reviews/02-A-g3-handoff.md | lesson/02-A | abe6120a89aa3f03fba1cef81e701384fae3791c |
| sources/claim-ledgers/02-A.csv | lesson/02-A | 4dc307a70db5c11011fd98592aec66c70dda9530 |
| sources/sources.csv | lesson/02-A | d4e4c026faad0cf431246342b9db659a214360e2 |
| reviews/02-A-source-review.md | lesson/02-A | c5029fc48990fdf56d25db245f8afc0a5987e294 |
| curriculum/nodes-02.csv | lesson/02-A | 8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23 |
| finished-lessons/01-C/lessons/unit-01/01-C.md | main | a48322476cded9961922f42ba647773eff09f4e2 |

## 2. 本轮实际交付

1. `lessons/unit-02/02-A.md`：完整中文学生阅读版章节，含学习目标、先修回顾、青禾食品假设案例、三个节点正文、完整示例、引导练习、独立应用、常见误区、术语表和官方来源。
   - 最终blob SHA：`ef507d30f225945b514dc3916b0dcfb74fa0074a`。
2. `figures/unit-02/02-A-equity-relations.svg`：原创矢量图，展示公司财产、股东股份/权利、公司债券持有人的债权请求、同类股份比例计算、公司/股东责任边界。
   - blob SHA：`a6d7c2a2f86628ef23de2722714435982bbb8a0e`。
3. `reviews/02-A-g4-source-map.csv`：正文主题→claim_id→source_id→精确条款映射；27条映射行。
   - blob SHA：`f5354a3f33fbcb7596fa78598e5fa8baae8c2912`。

## 3. 内容范围与事实边界

- 完全沿用G3批准的三个节点、学习目标、青禾食品假设案例和60分钟预算；未修改node_id、objective、assessment_id、estimate_minutes或课程范围。
- 01-C普通股权益属性与公司债券债权属性只作为建议回顾，不设强制解锁。
- 公司财产与股东持股关系明确标为《公司法》第3条和第4条结构所支持的教学解释；未把“股东不是公司资产共有人”伪装成法条逐字原话。
- 公司债券仅作为债权关系示例，不泛化为所有债权。
- 一股/比例计算明确限制在同一股份类别、总数分母已知的简化假设；面值、市场价格和股份数量分开。
- 中国结算《证券登记规则》第4条用于说明登记簿记系统的证券数量记录单位；第4—5条用于说明证券账户记录、本人名下登记原则及名义持有人例外；第48条用于区分网络查询结果与正式持有证明。未将交易软件显示或网络查询截图说成法定持有证明，也未推定PDF未标示的生效日期。
- 有限责任保留“股份有限公司”“认购的股份”“对公司承担责任”的法律限定；股价变化与法定责任分开。
- 第21、23、53、107条责任类型及条件分开；不把第21条赔偿责任与第23条连带责任混写，不把第53条返还抽逃出资写成无限责任。
- 未将二级市场买入成交金额写成股东法定责任上限；该主张在G2台账中明确excluded。对二级市场受让人是否在特定情形涉及未缴出资义务，教材明确留待具体事实与适用规则另行核查，不推导当然免责或当然承担义务。
- 未展开02-B/02-C的具体治理、表决、利润分配规则；未写交易操作、估值、策略或投资建议。
- 所有公司、人物、股份数和市场报价均标记为假设；无真实证券或企业投资建议。

## 4. 结构与可读性自查

- [x] 章节可以脱离AI独立阅读，先提出问题再定义概念。
- [x] 三个稳定节点均有HTML锚点，并与nodes-02.csv中的lesson_anchor逐项一致。
- [x] 包含三个节点的解释、完整示例、引导练习与独立应用。
- [x] 包含三类典型误解及纠正说明。
- [x] 包含60分钟估时、术语表、自然语言回顾和下一课承接。
- [x] 学生正文不包含G2/G3/G4、claim_id、source_id、Issue/PR或编辑流程标签；稳定节点ID仅用于隐藏HTML锚点。
- [x] 未包含正式测评标准答案、教师评分密钥或教师私有材料。
- [x] 不存在未替换的模板占位符。
- [x] 数字演算已复算：20,000/1,000,000=2%；20,000×10=200,000元；20,000×7=140,000元；两者相差60,000元。正文明确这只是两个报价下的估算市值差额，不等于已实现损失。
- [x] Markdown中的数学表达已改为可读的普通数学文本，未留下转义丢失的LaTeX命令。
- [x] 相对链接指向01-C已完成教材及本课SVG图示；三个官方来源URL与sources.csv中的来源地址逐项比对。
- [x] 原有SVG文件未修改，正文保留原图相对链接、alt文字和图示说明；SVG具有title/desc、根标签与闭合标签，内部ID无重复。**未运行浏览器/静态站点渲染，不声称已完成图像渲染测试。**

## 4.1 文风精修与新增边界说明｜2026-11-19

- 按独立审稿角色07与《内容标准》的要求，对学生正文进行整篇中文可读性精修：以生活问题和具体情境引入，定义及法律结论保持规范书面语，案例和计算适度口语化；避免连续聊天腔、绝对化措辞及术语堆叠。
- 保留原有SVG插图、图片alt、图示文字说明、三个稳定节点锚点、01-C先修链接、分步骤示例、练习、术语表和官方来源链接。
- 对中国结算电子登记内容作边界澄清：正式登记记录与网络查询结果区分，新增CL-02-A-01-013及《证券登记规则》第48条映射。
- 对二级市场买入股票的责任问题，不采用“最大损失通常为投入本金”作为一般法律结论；G2未核实二级市场受让人未缴出资义务的具体适用情形，正文明确留待个案核查。
- 本次属于G4作者侧文风与表述精修，不是独立G6审稿，不授予G6-content-pass。

## 5. 程序化核验结果

基于GitHub回读文件执行结构化检查：
- nodes-02.csv三个lesson_anchor与正文三个HTML锚点完全一致。
- G4 source map共28条映射行；所有claim_id均存在于当前claim ledger；所有source_id均存在于sources.csv。
- 正文引用的公司法、中国结算规则、最高人民法院来源URL与sources.csv记录一致。
- SVG文件存在，正文相对路径与文件路径匹配；SVG id未发现重复。
- 学生正文没有编辑内部标签、模板占位符或正式答案区块。
- PR #78仍为Open/Draft；未合并、未公开。
- CI未运行；没有宣称CI通过。
- 未进行独立G6审稿、持证法律专业人士审阅或真实学员试读/计时。

## 6. 未解决事项与限制

1. 本稿为G4学生版草稿，不是已通过G6的发行稿。
2. 中国结算《证券登记规则》PDF未标示具体生效日期；正文仅按已核实条文作有限引用，不推定生效日。
3. 真实案件的法律责任须结合具体事实、法律适用时间和完整规范判断；本课不提供法律意见。
4. G5正式独立测评题、卡片、评分规则和私有答案尚未创建。
5. G5答案与评分rubric的私有保存位置尚未由课程负责人指定；未创建、未假称已保存。
6. SVG未做真实浏览器渲染；CI未执行。
7. 学习时间是教学设计估计，未经过真实学员计时或效果验证。

## 7. G4门禁结论

**G4教材草稿、原创图示与证据映射已交付；作者自查通过，可交G5。** 此结论不等于G6独立内容审查通过、负责人发布批准或G7发布完成。

## 8. 下一角色与交接范围

下一角色：**05练习与自检卡设计师**。

必读输入：
- `prompts/roles/05_ASSESSMENT_DESIGNER.md`；
- `blueprints/02-A-g3.md`；
- `lessons/unit-02/02-A.md`；
- `curriculum/nodes-02.csv`；
- `reviews/02-A-g4-source-map.csv`；
- `sources/claim-ledgers/02-A.csv`；
- `reviews/02-A-source-review.md`；
- `docs/CONTENT_STANDARD.md`、`docs/SOURCE_POLICY.md`及`templates/HANDOFF.md`。

仅允许完成G5学生练习、自检卡、测评题及评分规则设计；不得修改稳定节点ID/学习目标/题号，不得将答案或评分rubric放入公开学生文件。私有答案与评分rubric的存储位置尚待负责人指定，未获指定前不得虚构保存结果。不得合并PR、公开仓库或启动G6自我审稿。
