# 01-B G7 构建与发布交接记录（2026-10-21）

## 一、本轮目标与身份

- **课号**：01-B《资金如何流向企业？》；三个节点`K-01-B-01/02/03`。
- **受托任务**：根据用户2026-10-21“把G6的调整正式纳入，然后收尾，执行G7”执行新规纳入、01-B末端非实质修订、静态学生包生成与工程发布检查。
- **身份**：版本发布和工程实现协作，不虚构真人金融专业审稿或零基础学员试读。不再重新给G6打分。
- **仓库**：`qiangzhuangmeili-ui/a-share-learning-textbook`，仓库Private；教师完整答案位于另一Private Vault。
- **规范落地**：用户明确授权后，安全从原Draft PR #56提取**仅五份标准文件**形成PR #59，实际`squash merge`到main，合并commit `5298d72068d18626e55e13b87a9eb52ea2aebffe`。原PR #56仍是历史Draft（堆叠在01-B旧分支），其规范已通过新PR纳入main，不能双重再合并。
- **候选仓库分支**：`release/01-B-g7-candidate`从正式main创建；G7 Issue #60、工程阻断Issue #62，G7 Draft PR #61。

## 二、冻结审稿版本与非实质差异

- G6原独立AI内容报告：PR #58、`reviews/01-B.md` blob `5a60a8f09b69cd3250a4f3fc48d38ec3b0775b71`，审查基线政策头`37877ae7`、学生教材blob `30b242dd670748620f584528ff17106b060e31af`，结果93/100、Critical0/Major0/Minor3。
- 经用户工作指令接受已并入main的新G6停止规则：内容达标即停止整轮反复评分，Minor可做编辑修订并仅检查diff；这不追认持证金融/法律专业资格，也不能写为真实学员测试。
- 在发布候选稿仅修改三Minor：面包店实际与银行签约主体明确为**开办店铺的公司**；解释资本/流动性/清算时增加应付付款和承受损失的日常语言；第三题表头指定**资金提供方风险**，并保持表格三行九项、不降低考试难度。三个节点/三考题/7卡、原SVG、来源与评分技能不改变。更新后的学生教材blob `cb516d377664d70bde780f1b56cfa7a3ab4783dc`，测评blob `0533a28dc75a230ae3350e4ab11405ad86b5bd0d`。
- 三处变化属于报告建议的Minor修复，不构成原独立AI报告已直接阅读新SHA；不能把原93分冒称修订稿重新人工复审。修复前后SHA保留在manifest与changelog。

## 三、本轮实际落地成品

- `dist/01-B/index.html`：完整01-B中文阅读教材，含术语解释、融资比较表、两原图、文字替代和学生课堂→测评导航。
- `dist/01-B/assessment.html`：三道正式题及课外综合选做，不包含标准答案。
- `dist/01-B/figures/01-B-contracts.svg`与`01-B-financing-routes.svg`：G6同版原创图，保留title/desc与箭头文本。
- `dist/01-B/cards.json`：7卡；从学生导出完整删除全部`answer_ref`和教师私有路径。
- `dist/01-B/graph.json`：使用G6冻结的真实节点和边CSV（初次发现main的edge SHA较旧，已先纠正为G6版本），21节点35边29 requires、拓扑无环。
- `dist/01-B/manifest.json`：学员发布白名单、各文件Git blob、G6来源截至日期、状态分层、实际尚未构建PDF的标记。
- `dist/01-B/CHANGELOG.md`与`README.md`：版本变更和离线阅读及安全边界。
- `scripts/g7_build_01_b.py`：Python可复现实物检查和WeasyPrint PDF生成脚本，**已提交，但本轮没有真实执行过此脚本对本仓库源文件的PDF构建**。

## 四、校验与证据

1. GitHub远端读取实际学生HTML、测评HTML、2张SVG、卡片JSON、图谱JSON及源文件后，执行独立JS结构检查 **14/14通过、0失败**：唯一3节点锚点、2SVG打包路径和替代、7卡不含答案指针、21/35/29图谱关系与Q3风险题口径、网页互相跳转、未见G阶段/Q机读标签等。
2. G6内容与源证据范围仅据PR #58现存报告，不把本G7预检虚报为全28条法律逐项专业复核。
3. **新PR #61 GitHub Actions run `39549155828` 为`completed/failure`**；structure job `119054117186` 是`steps=[]`、`runner_name=""`。这说明没有可用的Python实际校验通过证据，真实原因仍需调查。详见工程Issue #62。
4. **PDF尚未生成**：没有可以验证的`dist/01-B/01-B.pdf`或`01-B-assessment.pdf`，没有实际页级查看、字体/图片在PDF中的渲染结果、PDF哈希，也没有成功Python构建日志。不可将“有脚本”写成“PDF交付完成”。
5. **版权及答案隔离**：学生白名单只允许独立HTML、两个SVG、去教师引用7卡、无答案图谱。完整编纂仓库/其Git历史含受限01-A教师资料，不能改为Public，也不能导出完整历史；教师端完整参考答案仍仅独立Private Vault。对外正式分发前须独立检查清洁资产包和版权许可。

## 五、状态与下一角色交接

- **政策**：PR #59已正式合并main。
- **01-B内容**：独立AI审稿93/100、Critical0/Major0符合G6内容条件，Minor已局部修正；本次未重新给修订版本打分。
- **G7静态HTML等**：已在Private Draft PR #61构建，14项结构预检通过。
- **G7发布**：仍为`g7-private-candidate-not-released`，**不能合并发布为正式批准成品**，不可更改仓库可见性。
- **下一个执行动作**：在有仓库源代码和字体/PDF渲染引擎的授权环境真实运行`python scripts/g7_build_01_b.py`（并行执行原结构校验）；PDF实际页级渲染检查、内容安全审计/哈希回写manifest之后，由负责人确认G7审查证据，再批准合并/清洁学生包发行。GitHub Actions如继续无runner，可据已经并入main的V0.5工作流采用**真实可复核的等效本地构建**，不能简单豁免验证。
- **后续专项**：真实初学者试学/正式题用时/手机真机/读屏器在实际使用场景验收，与G7静态工程区别记录；不得冒充已完成。

**本次没有创建外部公开GitHub Release，没有宣称G7-released，也没有公开教师答案或整个仓库。**
