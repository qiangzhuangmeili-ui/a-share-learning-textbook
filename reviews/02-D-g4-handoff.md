# 02-D G4→G5交接记录｜2026-12-10

- 对话角色/本次任务：04中文教材作者；完成02-D学生教材初稿与原创图示
- 日期/课号/节点ID：2026-12-10；02-D；K-02-D-01/02/03
- 仓库/分支/关联Issue或PR：`qiangzhuangmeili-ui/a-share-learning-textbook` / `lesson/02-D` / [Issue #87](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/87) / [PR #88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)

## 实际已读取文件及SHA

- `prompts/roles/04_TEXTBOOK_AUTHOR.md`：`b9d1234e72429b7e4f32bf7f31f5f9f94c629041`
- `docs/PROJECT_WORKFLOW.md`：`49ff635c599599ffb136818df76e65f006b100c6`
- `docs/CONTENT_STANDARD.md`：`3a3e47be1df8dd2d8f147c67dd2981d5ee037a8f`
- `docs/CHINESE_STUDENT_STYLE.md`：本轮读取，已按其要求执行
- `docs/SOURCE_POLICY.md`：本轮读取，已按其要求执行
- `blueprints/02-D-g3.md`：`fde07070703b2e13df7f1b2c808054f8a0594620`
- `sources/claim-ledgers/02-D.csv`：`564927c8dbdd5f2adc005cf319dc9c514f270b01`
- `reviews/02-D-g2-handoff.md`：本轮读取
- `reviews/02-D-source-review.md`：`dc862a5b8eca0ba7b53fb301376295ed0b91c17c`
- `sources/sources.csv`：本轮读取
- `curriculum/nodes-02.csv`：`5db498372cafba9d5b934b8f9b9ad8b188425d67`
- 课程地图PR #71分支02-D行：`53c58bc13dc0ecb341e12284dba7a717bd7b79a7`
- 02-C学生正文：`78a735970fb9793818dbab968fe278d48ab176b3`
- `templates/HANDOFF.md`：`caaea651fb131f9c02a5214b39abdaa017573b88`

## 本次实际创建文件

- `lessons/unit-02/02-D.md`：原始G4提交 `4a12d532035e6b97b9d8fc0c3f2064970f4421eb`；语言修订提交见本记录更新记录
- `figures/unit-02/02-D-price-change-framework.svg`：提交 `03d2d8da2e2cb906c07a8ae6f32756e7b95f6861`
- `reviews/02-D-g4-check.md`：本记录配套自检
- `reviews/02-D-g4-handoff.md`：本交接记录

## 已证实事实及来源编号

- 价格差额、简单价格收益率公式、初始价格分母与百分数表达：SRC-TUP-01、SRC-FJBU-01。
- 市价/成交价、供求、行业、公司、投资者心理：SRC-INVESTOR-01。
- 宏观和公司风险因素：SRC-CSRC-16。
- 特定过度炒作情境：SRC-CSRC-17。
- 误导性披露的历史个案边界：SRC-CSRC-18。
- 个别发行人风险披露：SRC-SZSE-14。
- 含股息收益公式仅作边界对照：SRC-NCEPU-01（元数据有限）。
- SRC-PKU-01未核实，排除。

## 未核问题/假设/阻断错误

- 正文案例均为明确标注的虚构教学假设，不映射真实证券。
- 价格比较假设同一股票、相同计价单位和可比口径；忽略现金分红、交易费用、税费和公司行动。
- 来源再利用许可未取得；仅保留书目、定位、链接和原创概括。
- 独立中文可读性审核与G6内容审稿尚未执行。

## 校验命令及结果

- 重新读取GitHub提交文件，确认正文和SVG已存在。
- 人工核对三个锚点、八个参考链接、公式与演算、练习数据、图示文字替代及G2范围边界。
- 未运行CI、GitHub Actions、单元测试、集成测试或其他程序测试。

## 任务门禁

**G4作者交付完成；依据用户提供的Gemini修订稿完成语言风格调整及证据边界复核；作者自检完成；待G5。**
不代表G6-content-pass、editor-approved或G7发布批准。

## 下一角色、必读输入、仅允许完成的工作

**下一角色：05练习与自检资源设计师。**

必读：
1. `lessons/unit-02/02-D.md`；
2. `blueprints/02-D-g3.md`；
3. `sources/claim-ledgers/02-D.csv`；
4. `curriculum/nodes-02.csv`；
5. `docs/CONTENT_STANDARD.md`、`docs/PROJECT_WORKFLOW.md`；
6. 本交接记录及G3负责人签收记录。

仅允许：
- 围绕三个稳定节点和Q-02-D-01/02/03制作正式学生练习、自检卡及必要的学习反馈提示；
- 每个节点至少有可核查练习，包含计算、符号/时点辨析和多因素迁移；
- 学生版不提前泄漏标准答案；
- 教师答案与评分rubric继续留在独立Private教师仓库；
- 不修改本课稳定节点、目标、题号、60分钟预算和G2证据边界；
- 不合并PR、不发布、不部署。


## G4语言风格修订补充｜2026-12-10

- 最新学生正文已吸收用户提供的Gemini修订稿的语言风格，重点是更自然的中文讲解、设问过渡、案例引导和分步说明。
- 同时收敛Gemini稿中超出来源证据范围的表述，保留单一发行人公告、历史风险案例及来源元数据的适用边界；修复图示Markdown引用。
- 三个稳定节点、正式题号、公式口径、数值、八项来源和G2证据边界均未改变。
- G5必须以当前分支最新版本的`lessons/unit-02/02-D.md`为练习设计依据；本次语言修订不构成G6或G7通过。
