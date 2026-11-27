# 02-B G6-R1修订记录｜2026-11-27

- 课程：02-B《股东能做什么：权利、义务与治理基础》
- 工作分支：lesson/02-B
- 学生仓库：qiangzhuangmeili-ui/a-share-learning-textbook（Private）
- 教师仓库：qiangzhuangmeili-ui/a-share-learning-instructor-vault（Private）
- 首轮审稿：用户提供的antigravity-neon意见，见reviews/02-B-g6-review-antigravity-neon-20261127.md。
- 当前结论：**G6-R1作者修订完成；独立复审待进行。不得标记G6-content-pass。**

## 1. 学生侧实际修改

| 审稿项 | 实际修改 | 文件 |
|---|---|---|
| M1 | 改为股份有限公司股东原则上以其认购的股份为限对公司承担责任；将法定责任与其他法定责任情形分开表述 | lessons/unit-02/02-B.md |
| M2 | 自检清单删除“连续180日、3%以上”数字提示，改为检查资料类别和适用条件的概念表述 | assessment/unit-02/02-B.md |
| M3 | Q3八项资料顺序打乱；不再把资料预先称为两组；要求学习者自行归类并比较查阅/复制范围 | assessment/unit-02/02-B.md |
| M4 | Q2明确询问章程修订议案的法定通过比例及分母口径 | assessment/unit-02/02-B.md |
| M5 | Q1新增固定现金分红保证关键错误ID，并同步到题目映射表 | reviews/02-B-g5-item-map.csv |
| m1 | 累积投票表述限定为中国证监会以及G2已核对的深交所主板、创业板和北交所规则，不再泛称沪深北各交易所 | lessons/unit-02/02-B.md |
| m2 | 将原始LaTeX公式改为“100 × 3 = 300” | lessons/unit-02/02-B.md |
| m3 | 明确青禾食品是沿用02-A中的虚构案例 | lessons/unit-02/02-B.md |
| m4 | 弱化CARD-01/03提示；CARD-02换为信息获取边界的新情境；CARD-05打乱八项资料并删除分组提示 | cards/unit-02/02-B.json |
| m5 | 正文独立应用改为江城机电/赵女士；正式Q1保留远峰材料/周女士；Q3改为山海科技/郑女士；教师答案同步 | lessons/unit-02/02-B.md；assessment/unit-02/02-B.md；Private rubric |
| m6 | 将两处口语化表达改为规范教材书面语；在股东会通知阅读要点处补充参考资料[7]角标 | lessons/unit-02/02-B.md |
| m7 | 从02-B三个节点来源映射移除SRC-SSE-06、SRC-SSE-07、SRC-CSRC-12；Private评分合同中的学生item-map SHA更新为当前版本 | curriculum/nodes-02.csv；Private rubric |

## 2. 学生侧文件版本与GitHub提交

| 文件 | 新Blob SHA | 本次提交SHA |
|---|---|---|
| lessons/unit-02/02-B.md | f40ee9fad00179e2c0ab3461992c04e4123737e9 | 66147f90b37828933d0761471954a8b4319735dd |
| assessment/unit-02/02-B.md | eb4f68d1e9525353fa3db271c19fb898a2cbb307 | 31452e721b1a663e092cfb64d42e25efd28411e4 |
| cards/unit-02/02-B.json | 2a3aa96d63b18b9633864eeae3e4041d3cf80a02 | 2687cfc663725ce9c2cf16e71ebbd27bc3c32e76 |
| reviews/02-B-g5-item-map.csv | a4b6c733fb4f392c60c60aff918c4cf7fc8b513f | f95cadf440c1154eb9298655399b3b621fe84d48 |
| curriculum/nodes-02.csv | a5fdcded0d6c53351befdc376b4cb8eacc9ec83f | ed42447a5db4ee85fd8d8d3aa7df64a8ae878e9c |

## 3. 教师侧私有修改

教师仓库已核实为Private，分支lesson/02-B-g5-private-rubric，PR #4保持Draft/Open/未合并。

| 文件 | 新Blob SHA | 本次提交SHA |
|---|---|---|
| rubrics/02-B.md | 5caa899658c35afcee5480b1589dec716fbd7aa7 | 2627caec753b410912d3d670515e6a9873b57067 |
| rubrics/02-B-regression-cases.md | 913d10deabf09cdaa8e02bc7ec924bfa2dc315a1 | b9886986d2e96b130bbc03ba416ae7de5358150f |

教师评分合同修订内容：
- 新增KE-02-B-01-GUARANTEED-DIVIDEND，即使Q1为9/10，未纠正该关键错误也不得将K-02-B-01标记为mastered。
- Q3 C1改为正确资料归类（2分）+“查阅/复制”权利范围差异（1分）。
- C2统一为六项各0.5分：连续180日、3%默认门槛、单独或合计持有、章程可降低比例、书面请求、目的说明。
- C3、C4、C5和B2均明确0.5分粒度的部分得分规则。
- 十项关键错误均增加触发与不触发边界样例。
- 私有回归文件包括9组虚构答卷部分得分/关键错误测试，覆盖9/10仍被关键错误阻断的场景。
- 教师参考答案与评分密钥没有进入学生仓库。

## 4. 已执行的作者侧静态校验

- 学生练习Q-02-B-01/02/03题号保持不变，仍对应K-02-B-01/02/03。
- Q2题干现在明确询问特别决议通过比例。
- Q3资料列表顺序已打乱，题干未再给出两组名称。
- 学生练习自检清单不再出现“连续180日”或“3%以上”的数字答案提示。
- 正文独立应用、正式Q1、正式Q3使用不同的人物/公司组合。
- SVG原文件未修改，图示仍对应三类权利及四步核对逻辑。
- 学生卡片JSON可解析；六张卡仍保留原card_id、node_id、answer_ref=null、rubric_ref=null及反馈释放条件。
- Q1题目映射已加入固定现金分红关键错误ID。
- 02-B节点来源列表已移除三项指定来源。
- 教师评分合同记录的四个学生文件SHA均与当前学生分支一致。
- 教师答案和回归样例只存在于Private教师仓库。

## 5. 未完成与禁止宣称的事项

- antigravity-neon首轮审稿意见已归档；当前修订者没有冒充首轮独立审稿人。
- **G6独立复审尚未完成；不得标记G6-content-pass。**
- 虚构答卷回归为作者人工规则推演，不等于自动化CI或评分者一致性实测。
- 初始24/30总分、每题8/10门槛尚未通过真实学员样本校准。
- 尚未开展真实学员试学、计时、真实设备或读屏器测试。
- 尚未运行HTML/PDF构建或GitHub Actions；不得宣称构建/CI通过。

## 6. 下一步

交由未参与本轮修订的07_INDEPENDENT_REVIEWER独立复审。必须读取本记录、首轮审稿意见、当前学生文件SHA、G2 claim ledger/source review、G0/G3蓝图、SVG，以及Private教师评分合同和虚构答卷回归样例。逐项核验M1—M5和m1—m7，不得直接采信作者自查结论。

**门禁状态：G6-R1作者修订完成；G6独立复审待进行；学生PR #82和教师PR #4均保持Draft/Open/未合并。**
