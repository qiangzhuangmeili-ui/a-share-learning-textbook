# 01-B G4→G5/G6 跨角色交接单（2026-10-21）

- **对话角色/本次任务**：角色04中文教材作者；依据G3蓝图V0.2与G2事实台账完成`01-B 资金如何流向企业？`中文连续阅读正文及两幅**原创SVG源文件**。不编写G5正式测评答案、不代替G6真人独立审稿。
- **日期/课号/节点ID**：2026-10-21；01-B；`K-01-B-01`/`K-01-B-02`/`K-01-B-03`，保留未来`Q-01-B-01`/`Q-01-B-02`/`Q-01-B-03`考核ID。
- **仓库/分支/关联Issue或PR**：Private仓库`qiangzhuangmeili-ui/a-share-learning-textbook`；G4 Issue **#46**：https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/46 ；新分支`draft/01-B-reader-textbook`从G3 PR #45 head `cf364b4065eebe26ff57f46f4230cd96aee0dda5`创建，PR #45和上游PR #39/#41/#43均未合并。本G4 Draft PR后续创建及编号须以实际GitHub返回为准。
- **实际已读取文件及SHA**：`prompts/roles/04_TEXTBOOK_AUTHOR.md`（具体SHA本次未回读，记未知）；`docs/CONTENT_STANDARD.md` V0.4：blob `1aca7eae28800a47af6c0daa41561c4dd7fa28e5`；`lessons/unit-01/01-A.md` V0.3：blob `379c27b5370beff106016b1a2f0643d971664ed2`；`blueprints/01-B.md` V0.2、`blueprints/01-B-alignment.csv`、`reviews/01-B-design-check.md`、`reviews/01-B-source-review.md`、`sources/claim-ledgers/01-B.csv`（blob `d94ce1fe6b6a892e0a857c742860b14e8c095c4d`）、`sources/sources.csv`（blob `5bf9fdc1e13ca34cebf4862ff6c5dc02c3b46bfb`）、`curriculum/nodes-01.csv`（blob `5602857026cc52835e8bb5f5ad2ba297a57709a3`）、`docs/PROJECT_WORKFLOW.md`、`docs/SOURCE_POLICY.md`、`templates/HANDOFF.md`。未获取或未写下的其它文件SHA均不臆造。
- **本次实际创建的6个文件及提交**：
  1. `lessons/unit-01/01-B.md` 学生连续阅读教材V0.1，commit `e61bcecd39a4bb4d00f778fe8b47c4a16e1f9236`、blob `908e7f771322357c0e87aa73b322d008a545cc5f`。
  2. `figures/unit-01/01-B-contracts.svg` 双合同原创图，commit `3b89f769bf9a9b2e10a6b59af12b17e4e46e31bf`、blob `a93c153b91b2b5fb7262c651a705259b91870998`。
  3. `figures/unit-01/01-B-financing-routes.svg` 融资路径及服务边原创图，commit `d7b65f405664aef77e4068dc7e5af72be7a785d6`、blob `8b596998919cc3b71a69c30f7a024f4bac8ef3b7`。
  4. `reviews/01-B-reader-editorial-map.md` 原创段落→源法条与G2主张定位，commit `dc4b310561c09a7ea94713a3c3da05744376fb34`、blob `a960929d08d144275dc6ae5835c8ff200391e9ae`。
  5. `reviews/01-B-g4-preflight.md` 作者自查与发布前阻断，commit `be54643bfa5df2a0d7de52f61a2b39b00a681b9e`。
  6. `reviews/01-B-g4-handoff.md` 本交接单，提交SHA以GitHub写入响应为准。
- **工具执行结果**：Issue#46和独立分支创建成功。前5文件均已由GitHub实际落库；原始教材与两SVG、证据映射等已通过GitHub回读。是否有新的Draft PR、以及CI测试是否结束，待本文提交后**实际查询**，绝不提前声称CI绿色。
- **已证实事实及来源编号**：C-01-B-001至006支撑银行两合同（其中005是教学性合同推论，006是英国央行一般机制有限对照）；C-01-B-008至014分别支撑融资路径、券商服务、发行与转让差异（2012材料仅历史概念）；C-01-B-015至021及023/024支撑普通股、公司债券与相关发行条件（205号令限沪深IPO，222号令2023第80条废止180号令）。所有主张的精确条号请看 `sources/claim-ledgers/01-B.csv`；编辑映射记录正文表述和适用限制。
- **未核问题/假设/阻断错误**：上游G0–G3 Draft未经正式审批；C-01-B-007/022/025/026/027/028均属禁止肯定写入学生正文的G2反例。尚未完成真实中文母语金融独立编辑、初学者60分钟计时试读、真实设备屏幕阅读器、手机/纸张及PDF导出版式检查；版权与历史答案泄露审计未完成；有九条来源链接但本G4未对外部网站2026全部法规进行新一轮穷尽法律效力复核。
- **校验命令及结果**：在GitHub回读三份学生/图示和编辑映射，再由JS扫描：学生正文9427字符；三个锚点准确且与`nodes-01.csv`匹配；两条相对SVG链接文件都存在；9个参考资料URL；学生可见段落未含G0–G7或内部G2主张/来源ID；两SVG均有title/desc及一个关闭根标签。本轮`studentAnswerLeak`字面匹配“参考答案”的唯一原因是章末写明“**不附参考答案**”，并未披露任何答案。GitHub Actions CI要在PR创建后另查，另行记录。
- **任务门禁**：**G4已完成可审核学生正文和原创图实物，但最终审稿未通过**；不得关闭G4发行为完成，不合并main、不公开Private历史编纂仓库、不自动给用户标`mastered`。
- **下一角色、必读输入、仅允许完成的工作**：G4需经过编辑确认后，角色05测评设计师使用`prompts/roles/05_ASSESSMENT_DESIGNER.md`、`lessons/unit-01/01-B.md`、`blueprints/01-B-alignment.csv`、`sources/claim-ledgers/01-B.csv`、`reviews/01-B-g4-preflight.md`，在**另一个Issue/独立Draft PR**生成新的学生迁移测评/自检卡，教师参考答案与评分规范只写入现有私有受控教师库；不复用教材示范作为正式题。G6独立人类审阅需另外完成原文、可读性、视觉和版权验证，≥90且无重大阻断才可审议G7。
