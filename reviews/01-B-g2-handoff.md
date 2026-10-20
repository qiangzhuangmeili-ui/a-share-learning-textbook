# 01-B G2→G3 事实核验交接记录（2026-10-20）

- **角色/范围**：02事实核验员；01-B；K-01-B-01、K-01-B-02、K-01-B-03。使用`prompts/roles/02_FACT_CHECKER.md`；本流程由同一AI协作体系完成**原文重新复核**，不等同外部非作者G6审稿。
- **GitHub仓库及状态**：`qiangzhuangmeili-ui/a-share-learning-textbook` Private；上游G0 Draft PR #39、G1 Draft PR #41均未合并；G2 Issue #42 `https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/42`；本次`verify/01-B-claims-2026`基于G1 head `c2172aef934f4557c0d1a79c98381229c2a67cdb`。**不得推断main已有01-A/01-B教材。**
- **本轮已实际提交仓库路径**：`sources/claim-ledgers/01-B.csv`（28条单项主张含blocked反例），`reviews/01-B-source-review.md`（原文重读、条款和风险），`sources/sources.csv`（纠正民法典不可用镜像链接与转载来源、增录SRC-CSRC-ISSUANCE-2012、其余source ID不变），以及本交接单。
- **重要提交SHA（均已GitHub返回）**：`2740db6f8d2bc024697b5bee72d0a7bcea75119d`（初次来源索引修正），`2ff6a7ff2331baa40ad1a491053fdf9ec257ea7c`（28条ledger），`54533e14ccdfa39e4fa5c518eacdca349b788e3d`（G2审查），`72a2505c5fb69f6b6a999d2bcddea95afff24074`（民法典来源署名校正）。PR信息/当前head请以GitHub随后创建的实际记录为准。
- **真实法源核验**：2023第222号令公告链接`https://www.csrc.gov.cn/csrc/c101953/c7438204/content.shtml`，点击正式26页PDF附件、读取全文的相关条款，图像查看第1/4/12页（P0/P3/P11）及修订说明PDF第1页；**第80条明确2021第180号令废止**。2023第205号令公告`https://www.csrc.gov.cn/csrc/c101953/c7121923/content.shtml`，点击正式22页PDF并查看第1/4/6页（P0/P3/P5），第2条明确仅上交所和深交所首次公开发行上市的股票注册适用。公司法2023、证券法2019、商业银行法2015及民法典2020的相关条文通过政府原文HTML复核。2012证监会投教可用于历史定义及术语冲突，而其核准制度和旧资格条件不得作为现行法规。第三方英文资料仅一般理论。
- **独立发现**：直接/间接**融资**不同于证券直接/间接**发行**（承销/自销）；公司债券并非零违约风险且第222号令第39条有自销例外；IPO注册不保证收益；面包店不是自然合格的IPO主体。
- **访问与法律效力限制**：G1旧最高检民法典网页直开失败，改用SAMR官方可读镜像；深交所2019原网页本轮直开失败；证监会法规库第205号令JS正文未完整展开，改用其官方PDF；**未做全部2026新增规范和所有细分板块的完整法律效力审计**；源网页可读不等于已有版权再传播许可。
- **质量检查**：事实台账的28个C-01-B-XXX为编辑内部ID，每条对应已注册来源；blocked行故意保留为不得使用的反例。数值发行条件不应硬塞入零基础G4主线。完整CSV格式和节点覆盖校验结果、GitHub Actions的run状态须在本交接单提交后另行核验更新，不要预写“CI通过”。
- **当前门禁**：G2已形成待审可回查的证据产物；**G2编辑批准待核，G3/G4/G5/G6/G7均未完成**，不合并、不发布、不转换仓库可见性。01-A G6独立审稿仍按Issue #17跟踪。
- **下一角色必读输入**：`prompts/roles/03_INSTRUCTIONAL_DESIGNER.md`和`prompts/roles/06_GRAPH_ARCHITECT.md`、`blueprints/01-B.md`、本28条ledger、`reviews/01-B-source-review.md`、`docs/CONTENT_STANDARD.md` V0.4和稳定`curriculum/nodes-01.csv`/`edges-01.csv`。G3只用`source-text-checked`且法域匹配的正向事实及注明推论性质的`reasoned-supported`，**绝不将blocked语句变为示范结论**。
