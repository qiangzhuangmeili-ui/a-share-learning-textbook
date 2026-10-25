# 01-D｜G4学生教材初稿审查及证据对照

- **日期**：2026-10-25
- **分支**：`lesson/01-D`
- **Issue / PR**：[Issue #66](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/66) / [Draft PR #67](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/67)
- **阶段输入**：G3蓝图 `blueprints/01-D-g3.md`，SHA `c40f66fdfc42509d7defea7f415fc3aa6ff3b428`；G3编辑复核记录 `reviews/01-D-g3-editor-signoff.md`。
- **G4阅读教材**：`lessons/unit-01/01-D.md`，SHA `5b5a03833ef2f64089f06f5d3c5321aed00372dd`。
- **原创图**：`lessons/unit-01/figures/01-D-two-axes.svg`，SHA `b40fbea27a146fe49751ea087949ef93c95f1f53`。
- **审查身份**：同一执行会话内的作者自检及工程结构核对，非独立中文编辑、G6独立审稿或真人零基础试读。

## 1. 实际交付范围

- 面向中国内地零基础A股学习者的连续中文阅读章，三个稳定锚点齐全；正文遵循“生活问题—规范定义—完整示例—撤除提示—自主应用”。
- 全文采用虚构林女士家庭资产清单与人民币假设例子，区分现钞、存款、债权、权益、实物资产；ETF基金份额与底层投资敞口；收益、市场价格风险、信用/偿付风险与流动性条件。
- 原创双轴SVG解释ETF基金份额与底层敞口的差别；附有完整图示替代文字、图像标题/描述；不使用第三方图片。
- 提供无参考答案的课堂提问、空白分类树/对照表、7天与30天建议复习及术语/中文来源链接。没有创建正式G5题卡、教师评分rubric、教师答案或学员个人记录。

## 2. 学生段落→主张/来源审查映射

| 学生教材正文位置 | 对应主张ID | 主要来源ID | 写作边界 |
|---|---|---|---|
| 导入与第一节第1段：分类依据 | CL-01-D-006、017、026 | SRC-SSE-ETF-CLASS-01；SRC-CFA-REALASSET-01；SRC-NPCSC-FUNDLAW-01 | 教学分类不是法律规定的唯一互斥分类 |
| 第一节第2段：人民币现钞/银行活期存款 | CL-01-D-029、030 | SRC-RMB-REG-01；SRC-COMM-BANKLAW-01 | 不把银行账户余额等同于专属纸币或保本承诺 |
| 第一节第3段：国债及公司债性质 | CL-01-D-027、033、034 | SRC-MOF-TREASURY-01；SRC-MOF-SAVINGSBOND-01；SRC-CSRC-BOND-INTRO-01；SRC-CSRC-CORPBOND-FAQ-01 | 储蓄国债规则限对应品种，约定支付不等于实际履约保证 |
| 第一节第4段：A股普通股与股东权利 | CL-01-D-008、009、031、032 | SRC-COMPANY-LAW-01；SRC-SZSE-02 | 股利与股价上涨不保证；不涵盖特殊类别股 |
| 第一节第5段：金条、住宅实物 | CL-01-D-017、026 | SRC-CFA-REALASSET-01；SRC-NPCSC-FUNDLAW-01 | 实物资产为入门投资分析用语，不扩写收益率、税费和变现时长 |
| 第二节第1段：ETF份额与基金财产 | CL-01-D-001、002、005、006 | SRC-NPCSC-FUNDLAW-01；SRC-SSE-ETF-BASE-01 | 投资者不是每只底层资产的直接权利人；独立基金财产不保本 |
| 第二节第2段及SVG：股票/债券/黄金ETF两轴 | CL-01-D-006、007、010、012、026 | SRC-SSE-ETF-STOCK-01；SRC-SSE-ETF-BOND-01；SRC-SSE-ETF-GOLD-01；SRC-SSE-ETF-CLASS-01 | 虚线为经济敞口相关性，不承诺全部ETF实物持仓或指定金条所有权 |
| 第二节第3段：场内价格、基金净值、申赎 | CL-01-D-023、024、028 | SRC-CSRC-FUNDOP-01；SRC-SSE-ETF-FAQ-01；SRC-SZSE-02 | 1.00元/1.02元是虚构示意，不代表实际市场价差；不泛化所有ETF交易规则 |
| 第二节第4段：货币ETF与银行存款 | CL-01-D-014、015、016、030 | SRC-SSE-ETF-MONEY-01；SRC-MOJ-DEPOSIT-01；SRC-COMM-BANKLAW-01 | 保留投保机构/被保险存款限定；50万元限额须G7复核法规现行文本 |
| 第三节第1-3段：收益、风险与债券案例 | CL-01-D-003、008、009、025、027、028、034、035 | SRC-SZSE-02；SRC-CSRC-BOND-INTRO-01；SRC-CSRC-BOND-STRATEGY-01；SRC-CSRC-CORPBOND-FAQ-01；SRC-CSRC-FUNDOP-01 | 不把风险混成一类；收益或合规注册不构成保证 |
| 第三节第4-5段：存款保险与比较工具 | CL-01-D-001、002、003、015、016、023、025、028、030 | SRC-MOJ-DEPOSIT-01；SRC-NPCSC-FUNDLAW-01；SRC-CSRC-FUNDOP-01；SRC-COMM-BANKLAW-01；SRC-SSE-ETF-FAQ-01 | 资产安全不能按名称排序，流动性不能用本金稳定替代 |
| 课末自主分类与复习 | G0三节点目标与G3练习规格 | blueprints/01-D-g3.md、reviews/01-D-coverage-matrix.md | 不附正式题答案，不提前完成学员综合分类任务 |

六条已阻断的反面命题（CL-01-D-011、013、019、020、021、022）没有作为学生版正面事实使用。

## 3. 实际GitHub远端静态检查

- 学生正文：353行、11,625字符（包含隐藏元数据、Markdown标点与来源链接）。
- 完整存在且仅存在3个稳定锚点：`node-K-01-D-01/02/03`，与nodes-01.csv中的目标一致。
- 学生正文含有可用的原图相对路径 `figures/01-D-two-axes.svg`，该文件已实际提交。
- 正文含17条http(s)格式的参考链接；每条URL均存在于当前G2来源索引的URL集合中。**这只证明索引匹配，不等同于本轮对各网页重新联网点击验证**。
- 自检文本未出现编辑用claim/source编号或G0—G7阶段标签、角色分工、评分密钥；未发现正式答案或教师rubric。
- SVG包含`title`与`desc`、中文文字；轻量标签栈检查无未闭合或错配标签；未使用script、foreignObject或第三方外链图像。**轻量结构核查并非浏览器/真实读屏器兼容性测试**。
- 7天及30天复习建议都已出现在教材正文。
- 本轮不改变G2主张/来源CSV及课程graph文件。
- Github Actions运行状态应单独按PR最新head核对；不将上述静态检查称为Actions/CI通过。

## 4. 待办及阶段门禁

1. **G4作者初稿已落地**，但仍需有独立于撰稿的中文可读性编辑、事实范围/法律时效核对和图示含义审阅；同一执行会话的自检不能冒充独立审稿。
2. 课程最终出版前，必须重新核实存款保险限额与法规版本、2026年基金运作办法征求意见/正式实施状态、动态ETF相关规则，以及来源授权/链接状态。
3. 需要G5根据原有Q题ID独立制作学生题卡与自检卡；教师参考答案和私有评分密钥必须保持受控隔离，禁止进入学生源码/发行物。
4. G4不是G6/G7通过，不生成HTML/PDF发布版本，不变更PR Draft或仓库权限。

**状态：G3-editor-approved / G4-student-manuscript-committed / G4-author-self-check-complete / G4-independent-editor-review-pending / G5-G7-not-approved。**


## 2026-10-25 中文表达改写后复核（覆盖原稿SHA及字数）
- 旧稿SHA`5b5a03833ef2f64089f06f5d3c5321aed00372dd`对应本报告形成时的初稿；**现行正文**已更新为SHA`59bf8138157c034dd4976bb1fa699508737afba4`，373行、10,992字符。
- 改写着重调整导入顺序、术语引入、债权和权益的生活例子、ETF基金份额与底层资产区别、收益和三类风险，详情见`reviews/01-D-g4-language-polish.md`。
- 现行稿3个节点锚点、17条原来源URL、同一原创SVG路径、无答案综合练习及7/30天复习已在GitHub回读后核实仍然存在；全部17条URL在来源索引中有对应记录，未逐页实时核验URL可用性。
- 仍待真正独立中文可读性与金融范围审查；本次作者自改不能视为G4独立审核或G6通过。
