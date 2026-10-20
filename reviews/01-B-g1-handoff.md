# 01-B G1→G2 跨角色交接单（2026-10-20）

- **执行角色**：01权威资料研究员；依照`prompts/roles/01_SOURCE_RESEARCHER.md`，未跨阶段执行02事实核验员的claim ledger。记录为同一ChatGPT协作系统生成的来源研究，**不是独立人类专业审稿**。
- **课程/知识节点**：01-B《资金如何流向企业？》；K-01-B-01/02/03；学生学习状态没有改变。
- **任务/项目**：Private仓库`qiangzhuangmeili-ui/a-share-learning-textbook`；G1 Issue #40；分支`source/01-B-authoritative-inventory`，基于G0 PR #39 head `6c44b660dfd3ea7da8cc80894e4489b9f9ccc974`。**PR #39尚未合并main**，不能假定G0已签收。
- **已读项目规范**：`AGENTS.md`、`docs/SOURCE_STANDARD.md`、`docs/SOURCE_POLICY.md`、`prompts/roles/01_SOURCE_RESEARCHER.md`、`sources/sources.csv`、`blueprints/01-B.md`、`reviews/01-B-g0-check.md`、`docs/WORK_QUEUE.md`（以G0 head为基线）。新建文件的实际路径如下。
- **本轮实际写入GitHub**：`sources/cards/01-B-bank.md`（commit `f834bbf77c0c10dad5cd72c99863dc5acef13a0d`）、`sources/cards/01-B-financing-paths.md`（`e026e9b130b7421e62df8bb94580ca5b85b7221a`）、`sources/cards/01-B-instruments.md`（`0429609064fd86071f10c831dbc7261a5e44e70d`）、`sources/sources.csv`仅新增7个source ID（`540c6055f173cdf929bc6b6cb82212c006c2cf3c`）、`reviews/01-B-source-inventory.md`（`3529f09b6cf2f104bee8091b84d395516336b3c5`）以及本文件。没有写学生练习答案、个人信息或教师量规。
- **本轮主要法源原始入口**：中国2023公司法、2019证券法、2015修正商业银行法、2020民法典借款合同、中国证监会2023年第205/222号令、中国证监会2012投教及深交所2019文章；IMF/英国央行仅作为一般金融机制的补充。精确条号、官网URL、版本和限制逐项见三张来源卡及G1审查记录。
- **来源真实性界限**：已在官方HTML定位主要法条及公布公告；第222号令**2023 PDF附件没有逐页复读**，旧2021第180号令不作替代；深交所官网搜索有原文片段但直接打开失败。来源能访问及出版许可均未全部核实；任何旧版数字/费率不得视为2026现行制度。
- **结构与数量自查**：7个唯一source ID新增，已有IMF/BoE/SZSE ID继续复用；CSV保留原有行。图谱原有21节点、35边未修改；G1未触碰题号、课程图谱和G0范围。CSV唯一ID/字段列数/课程关联系统校验应在提交后复核，CI结果须以实际Actions结果为准，不能提前标绿。
- **G1门禁结论**：材料已达可审阅草案；**G1编辑放行待确认**，G2核证未开始；不授权自动合并或发布学生版教材。
- **下一角色**：02事实核验员（先读`prompts/roles/02_FACT_CHECKER.md`、三张来源卡和`reviews/01-B-source-inventory.md`），在新Issue/分支/PR严格逐条建立`sources/claim-ledgers/01-B.csv`、`reviews/01-B-source-review.md`，给每个claim明确原文精确定位、法域、支持强度、反例及许可。**首先复核2023年第222号令实际附件内容**，验证2026生效状态及深交所原文。不得提前生成G4学生正文或将未核来源标`verified`。
