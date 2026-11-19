# 02-A G4交接记录｜2026-11-19

- **对话角色/本次任务：** 04中文教材作者；根据已采纳的G3蓝图与G2证据台账撰写学生版教材和原创图示。
- **日期/课号/节点ID：** 2026-11-19；02-A；K-02-A-01、K-02-A-02、K-02-A-03。
- **题号：** Q-02-A-01、Q-02-A-02、Q-02-A-03（本阶段未创建正式测评题面）。
- **仓库/分支/关联Issue或PR：** qiangzhuangmeili-ui/a-share-learning-textbook；lesson/02-A；Issue #77；单课主PR #78。
- **G3负责人采纳：** 已于2026-11-19明确采纳；记录见reviews/02-A-g3-owner-signoff-20261119.md（blob SHA 41bb8651e9612149ab5ad852407e2ce2c435663d）。
- **本轮实际读取角色与规范：**
  - prompts/roles/04_TEXTBOOK_AUTHOR.md（main）：d520211695a66314f4b95b3ca4d741d9807c01b1。
  - README.md（main）：592d3089f0a71ea0dfb7862998a8a9af1398d226。
  - PROJECT_PLAN.md（main）：8877f16243e9e34e26df0918132cc415778d286c。
  - docs/CONTENT_STANDARD.md（main）：3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f。
  - docs/SOURCE_POLICY.md（main）：4fed7b2841fe9034f953b455667c0907a05509ea。
  - docs/PROJECT_WORKFLOW.md（main）：9c9baebe518aa527d95372ecd98e059bde667093。
  - templates/LESSON_TEMPLATE.md（main）：227d9bf5810cd1d5eed60650abd4d0647d0c8299。
  - templates/HANDOFF.md（main）：caaea651fb131f9c02a5214b39abdaa017573b88。
  - prompts/roles/05_ASSESSMENT_DESIGNER.md（main）：8d94873c4b7040c5137bac1cccdf87d7f8cff3b1。
  - curriculum/lesson-map-02-10.csv（curriculum/phase-01-architecture）：53c58bc13dc0ecb341e12284dba7a717bd7b79a7。
- **G4核心输入：**
  - blueprints/02-A-g3.md（lesson/02-A）：5f13c246549cb768565e342d33546d03d9ba1377。
  - reviews/02-A-g3-owner-signoff-20261119.md：41bb8651e9612149ab5ad852407e2ce2c435663d。
  - sources/claim-ledgers/02-A.csv：4dc307a70db5c11011fd98592aec66c70dda9530。
  - sources/sources.csv：d4e4c026faad0cf431246342b9db659a214360e2。
  - reviews/02-A-source-review.md：c5029fc48990fdf56d25db245f8afc0a5987e294。
  - curriculum/nodes-02.csv：8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23。
  - finished-lessons/01-C/lessons/unit-01/01-C.md（main）：a48322476cded9961922f42ba647773eff09f4e2。
- **本次实际创建/修改文件：**
  1. 新建 `lessons/unit-02/02-A.md`：原创中文学生阅读版教材；创建commit c2a4bc42d8364fc5b3e607899f3b22a3151e8fc8；经独立审稿文风标准精修、法律边界修订后最终blob SHA `ef507d30f225945b514dc3916b0dcfb74fa0074a`。
  2. 新建 `figures/unit-02/02-A-equity-relations.svg`：原创SVG关系图；commit `422cc7570ef34e8eb62602334b5becf6f117d635`；blob SHA `a6d7c2a2f86628ef23de2722714435982bbb8a0e`。
  3. 新建 `reviews/02-A-g4-source-map.csv`：正文主题→claim_id→source_id→条款定位映射，27行；初建commit e5e2a6988ea1137238a6dddc0192fd55a6ddf77；新增中国结算第48条查询结果边界映射后blob SHA `f5354a3f33fbcb7596fa78598e5fa8baae8c2912`；共28条映射行。
  4. 新建 `reviews/02-A-g4-check.md`：作者自查记录；commit `41707fbca30369d931ec479618b5cbfaa8055227`。
  5. 新建本交接单 `reviews/02-A-g4-handoff.md`。
  6. G3采纳状态同步记录：`reviews/02-A-g3-owner-signoff-20261119.md`；并更新G3蓝图、自查和交接状态，详见对应文件。
- **学生版实际覆盖内容：**
  - 课程问题、可观察学习目标、01-C建议回顾；
  - 青禾食品股份有限公司假设案例；
  - 公司法人财产、股份/股票、股东权利、公司债券持有人债权关系；
  - 一股、股份类别、持股数量比例、面值/市场价格边界；
  - 股份有限公司股东有限责任、股价变化与责任区分、法定例外；
  - 原创关系图、图示文字说明、完整分步示例、引导练习和独立应用；
  - 三类常见误区、知识网络回顾、术语速查、官方来源。
- **事实与来源边界：**
  - 公司独立法人财产、公司债务责任、股东权利、股份有限公司股东责任：SRC-SAMR-02，《公司法》第3、4条。
  - 股票证明股份及股票形式：SRC-SAMR-02，《公司法》第147、149条。
  - 公司债券定义：SRC-SAMR-02，《公司法》第194条；债权/股东权益对照为有条件的合理推论。
  - 股份单位、同类别股份、类别股、表决权、面额股/无面额股：SRC-SAMR-02，《公司法》第142—149、116条；比例公式只作为明确假设下的数学推导。
  - 电子簿记、证券账户记录及本人名下登记原则：SRC-CSDC-02，《证券登记规则》第4—5条；网络查询结果不作为持有证券法律依据：第48条；PDF未显示具体生效日期，正文不推定。
  - 有限责任例外：SRC-SAMR-02，《公司法》第21、23、53、107条；不同责任类型未混写。
  - 法律时间效力提示：SRC-SPC-01，最高人民法院发布的公司法时间效力规定。
  - 未将二级市场买入成交金额写成法定责任上限；该主张在G2台账中为excluded。二级市场受让人是否在特定情形涉及未缴出资义务仍属本课未展开问题，正文不推导当然免责或当然承担义务。
- **校验命令及结果：**
  - GitHub回读正文、SVG、source map、claim ledger、sources.csv和nodes-02.csv。
  - 正文三个HTML锚点与nodes-02.csv的三个lesson_anchor完全一致。
  - source map 28条；所有claim_id均存在于claim ledger，所有source_id均存在于sources.csv。
  - 正文官方来源URL与sources.csv相符；01-C和SVG相对路径对应已有文件。原SVG文件未修改，图片链接、alt文字和图示说明保留。
  - 学生正文无G2/G3/G4、claim_id、source_id、Issue/PR等编辑标签；无模板占位符；无正式答案密钥。
- 文风精修遵循角色07独立审稿标准与CONTENT_STANDARD：概念/法律结论采用规范书面语，案例与过渡采用平实书面语，减少聊天腔和抽象堆叠；该作者侧精修不等于独立G6审稿。
  - 演算复核：20,000/1,000,000=2%；20,000×10=200,000；20,000×7=140,000；差额60,000。
  - SVG root/closing tags存在，id无重复，title/desc和正文alt说明齐全；未运行浏览器渲染或静态站点构建。
  - PR #78仍为Open/Draft；未合并、未公开；CI未执行。
- **未核问题/假设/阻断错误：**
  1. G4学生教材为草稿，不是G6独立审稿通过或发行稿。
  2. 中国结算《证券登记规则》PDF未标示具体生效日期；正文不推定生效日期。
  3. 真实法律个案须按事实和适用时间核对，本课不构成法律意见。
  4. 正式G5测评题、卡片和评分合同尚未创建。
  5. 私有答案/评分rubric保存位置尚未由负责人指定；不得在公开仓库或学生文件中创建答案，也不得假称已保存。
  6. SVG未做浏览器渲染；CI未运行；无真实学员试读/计时数据。
- **2026-11-19文风精修补充：** 学生正文按角色07独立审稿标准与《内容标准》进行了整篇表达修订；保留原SVG及图片替代文字、三个节点锚点、01-C链接、分步骤示例和全部练习结构。新增证券登记规则第48条的网络查询证据边界映射。二级市场买入价不被写成法定责任上限；未缴出资等受让人责任问题明确留待个案核查。
- **任务门禁：** **G4学生教材草稿与原创图示已交付；作者自查通过；可进入G5。** 不代表G6独立审稿、负责人发布批准或G7完成。
- **下一角色、必读输入、仅允许完成的工作：**
  - 下一角色：05练习与自检卡设计师。
  - 必读：`prompts/roles/05_ASSESSMENT_DESIGNER.md`、`blueprints/02-A-g3.md`、`lessons/unit-02/02-A.md`、`curriculum/nodes-02.csv`、`reviews/02-A-g4-source-map.csv`、`sources/claim-ledgers/02-A.csv`、`reviews/02-A-source-review.md`、`docs/CONTENT_STANDARD.md`、`docs/SOURCE_POLICY.md`和`templates/HANDOFF.md`。
  - G5仅创建学生版独立测评题、自检卡和评分规则设计；不得修改稳定节点ID/学习目标/题号；不得把完整答案或教师评分rubric放进公开仓库或学生文件。
  - 私有答案与评分rubric的存储位置尚待负责人指定；未获指定前不得创建或声称已保存。
  - 不合并PR、不公开仓库、不提前宣称G6/G7通过。


## G4负责人签收与合并授权｜2026-11-19

- 负责人明确回复：“通过，合并然后进入G5”。
- 正式签收记录：`reviews/02-A-g4-owner-signoff-20261119.md`。
- **门禁更新：** G4-owner-accepted；PR #78 merge-authorized；允许进入G5。
- 该签收不等于G6独立审稿、G7发布批准或对外公开。仓库继续Private。
- 下一角色：05练习与自检卡设计师（`prompts/roles/05_ASSESSMENT_DESIGNER.md`）。
- G5保持三个稳定节点、原学习目标与题号不变；学生题目/卡片不得泄漏答案。完整答案和评分rubric只能存放于负责人指定的受控私有位置；位置尚未指定，暂不创建、不声称已保存。
