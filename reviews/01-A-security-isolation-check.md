# 01-A 安全隔离实际核查（G6 #32）

> 检查日期：2026-10-20｜对应 PR #36、Issue #32｜**G7未授权，不代表教材已出版**

## 本轮真实执行

### A. 教师资料迁移

- 通过用户授权的GitHub连接创建私有仓库 `qiangzhuangmeili-ui/a-share-learning-instructor-vault`。
- 将原私有编纂分支的教师量规逐字复制至`rubrics/01-A.md`，模拟回归资料复制至`tests/01-A-mastery-regression.json`。
- 通过GitHub重新读取，两个文件的**源与目标内容相同、Git blob SHA逐一相同**，迁移前后保留可核对的版本。
- GitHub仓库元数据确认`private=true`，当前访问成员清单只有仓库所有者一个；不存在已经授权给学生的独立读权限。
- 原编纂整改分支的`reviews/01-A-instructor-rubric.md`已从**当前树**删除。原仓库和此前的PR分支历史依然可能访问历史答案，**原仓库绝对不能直接公开**。
- 原编纂仓库CI现使用无答案的`reviews/01-A-grading-contract.json`，不再要求教师正文存在。

### B. 干净Git历史的学生预览仓库

- 创建`qiangzhuangmeili-ui/a-share-learning-student-preview`作为全新**Private**仓库；没有从原库fork，也没有合并原历史。
- 仓库只有5条当前文件路径：`README.md`、01-A中文教材、学生题目、7张自检卡JSON以及原创SVG图。
- 导入时删除了Markdown的隐藏编辑注释，去除学生题卡中的`answer_ref`与错误标记等编辑字段；每个文件上传后再次读取并核对内容一致。
- 独立用GitHub API重新查询**全部6个学生仓库提交**：提交变更路径共6次、唯一文件路径5个，全部位于允许列表。
- 又针对这6个提交可达的全部**6个唯一Git blob**逐个读取并解码扫描，未发现`reviews/`、`instructor-rubric`、`private-key/`、`claim_mapping:`、`C-01-A-`、`SRC-`、`answer_ref`、`common_mistake_tags`等教师/编辑标记。
- GitHub确认该学生仓库也为Private，访问成员只有仓库所有者一个。

### C. 源仓库自动校验与局限

- 01-A三个稳定节点和正式题号保留。
- `scripts/validate_assessment.py`核对学生自检卡、学习锚点、无答案评分合同及“本分支不再存在教师答案文件”的要求。
- `scripts/validate_mastery_gates.py`仅验证**已人工标注的模拟评分**与结构规则，不会擅自给真实学员的文字或图片答案自动判分。
- `scripts/build_student_bundle.py --check-only`在CI内扫描学生ZIP的路径、隐藏编辑文本与题卡字段。ZIP是**预览数据包**，没有发布为公开正式教材。

## 发布前仍未通过的门槛

1. **原教材仓库历史中有旧答案**：现有旧仓库继续private，不能直接改public；未来若要公开源码，只能经独立的、干净历史学生仓库发布，并在公开前重新审计所有分支、refs、历史、权限及工作流。
2. **学生预览仓库不是经G6批准的公开成品**：目前两套新库都private；没有真实网页/PDF部署，也没有验证所有公开下载和缓存。
3. **评估服务未实现**：教师答案的私有仓库可被授权评估者读取，但尚无经鉴权的在线判卷后端；前端不得直接访问教师库。
4. **教学审稿未完成**：独立于作者的专业/中文审查、真实中文初学者计时试读以及G6发布质量重新评分仍未完成。此前75/100的G6初评不能因技术迁移自动提升至90/100。

**结论**：教师资料复制、当前分支移除、学生干净历史和历史内容扫描均已**实际执行并验证**；#32安全隔离的主要技术路径已落实。但未进行正式公开构建和G6独立出版验收，因此Issue #32维持open，G7继续阻断。
