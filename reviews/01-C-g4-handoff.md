# 01-C｜G4→G5标准交接记录（2026-10-23）

## 课号与任务
- 课程：01-C《股票与债券的本质》，固定知识节点`K-01-C-01/02/03`、题号`Q-01-C-01/02/03`、教材规划60分钟、学生独立作品为股债六维空白对照表。
- 本轮角色：`prompts/roles/04_TEXTBOOK_AUTHOR.md`；下一角色：`prompts/roles/05_ASSESSMENT_DESIGNER.md`。在正式G5前编辑仍需签收G3/G4草稿。
- 原仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`（Private），单课Issue <https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/64>，唯一Draft PR <https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65>；工作分支`lesson/01-C`，base`main`，不得合并或自行发布。

## 中断后复核G3先于G4执行的事实
- 实际核对G3三份既有文件、G2论断台账、图谱节点/关系CSV及PR状态，发现破产案例公司法定组织形式不统一；已提交`6eade7006aaad33f7ab950ef553ccbf5c8299acc`将“岚桥机械有限公司”明确改为假设的“岚桥机械股份有限公司”。
- 复验21节点/35边/30先修边、无重复/悬空/先修环；3个node—Q题号保留；G2可用23条主张覆盖23/23；没有学生作业答案。提交`reviews/01-C-g3-resumption-audit.md`，commit `45e7d4a6c3d9cf7fbd55c8ce70f1a0187b4bd66b`。
- 只批准在Draft分支推进G4编写，**并不假装有外部独立编辑或专业法律签字**。

## G4实际GitHub提交
1. `figures/unit-01/01-C-equity-rights.svg`：股东权利与公司法人财产权，commit `2b8341d9b43a67bfe84aef45ce64fc2fd433ab9f`。
2. `figures/unit-01/01-C-bond-cashflows.svg`：虚构年息4%的两年普通债约定现金流，commit `fc37aa6342435ecaf7294214c67f869c49c87949`。
3. `figures/unit-01/01-C-returns-priority.svg`：三种收益路径及破产担保/一般顺位双支结构，commit `dd2c7094b6c4762fd6cdc084043a9d3cb1dbc38c`。
4. `lessons/unit-01/01-C.md`：完整中文独立阅读教材、三个稳定锚点、原创案例、三个图与逐图文字说明、术语表、四项中国权威法源与无答案六维表，首次commit `65eb2f66e920b9b3ceccbb2a62ab53e91dd2a5a2`；实际发现并修复三处数学标记转义问题commit `b74f55393da9c4a53e518f51f5d560fa27382144`。
5. `reviews/01-C-g4-claim-map.md`：编辑端23条允许claim逐条到学生章的映射，commit `adbf66d1ae34487ab934fc6a1da1b19306f53c46`。
6. `reviews/01-C-g4-draft-check.md`：实际远端文件回读自检、示例算数核对、学生答案/内部ID隔离与未实施的G6/G7项，commit `501a3ac51a44684185db989832dd8d02dc5f260a`。
7. `docs/WORK_QUEUE.md`：01-C工作队列下一步已切到G5，commit `844d3cc3bb9c4e1a9a09148c7e91606aeac00046`。
8. 本交接文件`reviews/01-C-g4-handoff.md`，以远端返回SHA为准。

## G4实际验证及说明
- 远端读取学生章与三个SVG：`node-K-01-C-01/02/03`均存在且各唯一；三幅Markdown图片路径都能找到GitHub源文件，均有`<title>`、`<desc>`、图下正文纯文字替代说明。
- 规范SVG命名空间`xmlns=http://www.w3.org/2000/svg`不是外部资源；修正误报后，未在三份SVG中检测到外链图片、嵌入脚本、事件处理与可执行内容。**仅静态检查，尚未用浏览器/PDF渲染或实际读屏器实测**。
- 三项原创算式：1,000×4%=40元；30万元÷100万元=30%；10万元×30%=3万元，数学正确；学生正文已不存在损坏的LaTeX/方括号标记。
- 四个中国法律/监管原文URL在章节参考资料；每条引用的适用条件从G2继承。公司法3/4/116/147/194—195/210/236/242、破产法109/110/113/132及证监会2023第222号令选定条款本轮也由公开源复核。**2026年企业破产法二审草案不得当作现行法律，正式发布前需重查最新有效法**。
- 学生章节没有任何`SRC-`、`C-01-C-`、`Q-01-C-`、`G0—G7`或编辑Issue/PR标签；无正式题参考答案、真实学生数据或教师资料泄露。本轮未创建正式`assessment`/ `cards`文件。
- 本轮没有GitHub Actions/CI、正式HTML/PDF渲染、独立人类专业审核或G6评分，也未合并/发布私有仓库。

## G5必须执行的下一步及边界
1. 先阅读`lessons/unit-01/01-C.md`、`blueprints/01-C-g3-alignment.md`、`sources/claim-ledgers/01-C.csv`、`reviews/01-C-g4-claim-map.md`、`docs/CONTENT_STANDARD.md`，并核对既有稳定Q题号。
2. 制作三道**新背景**的独立开放性Q题和配套学生无答案自检卡、评分维度提示；正式题情境不得沿用G4示范公司的金额（1000元/4%及100万元/30万元）而泄漏同题答案。
3. 教师答案和可逆推标准答题句式不得存在于本repo、工作分支、PR描述或可追溯Git历史；如无明确受控仓库权限则记为未完成并阻断答案交付，不得用隐藏目录/私有分支冒充独立权限。
4. G6只有在G5完成且冻结内容commit SHA后，才开展真正独立审读。G7需验证SVG图、锚点、版权、版本与导出并由负责人确认，**G4源码提交并非可发布学生完整学习包**。

**阶段状态：`G4-draft-committed / source-and-structure-self-check-pass / editorial-approval-pending`**。下一阶段G5尚未执行；正式审读、G7发布、安全检查仍待做。
