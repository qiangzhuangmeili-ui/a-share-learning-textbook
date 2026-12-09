# A股投资学习教材与知识网络（V0.2 规划包）

> **当前状态（2026-12-09）：** 02-C学生版v1.0.0的学生源码、来源审计和授权记录已合并进入main；20条实际引用来源完成公开使用范围审计，教师资料仍为Private。34页PDF人工版面核对完成。正式GitHub Release tag及PDF/ZIP二进制资产仍待创建和回读。尚未建成可运行的学习台，也未验证真实学员学习效果。

**优先目标**：一套不依赖ChatGPT、可以直接阅读的中文原创教材；教材内容以稳定的知识节点 ID 拆分，配有概念网络、练习、自检卡、关联资料、原始证据。未来可由独立前端构建“点亮知识网络”的学习台。AI导师、定时任务与角色协作均为**可选工具**。

## 学习资料下载（固定入口）

**[打开「已完成教材」文件夹](finished-lessons/README.md)**：现已归档01-A至01-F及02-A、02-B学生材料；02-C学生版v1.0.0的教材、练习、自检卡和来源审计已公开归档，PDF/ZIP正式Release资产待完成。日常学习优先从这里进入。

## 快速开始

1. 看 [PROJECT_PLAN.md](PROJECT_PLAN.md)：目标、阶段、G0–G7生产流程、验收门槛。
2. 看 [docs/CONTENT_STANDARD.md](docs/CONTENT_STANDARD.md)：读者版教材和自检卡的设计约定。
3. 看 [docs/GRAPH_SPEC.md](docs/GRAPH_SPEC.md) 和 [curriculum/nodes-01.csv](curriculum/nodes-01.csv)：节点ID、依赖和关联边。
4. 看 [docs/FIRST_SPRINT.md](docs/FIRST_SPRINT.md)：01-A按10个角色逐步交接、验收与发布。
5. 看 [docs/PLATFORM_SPEC.md](docs/PLATFORM_SPEC.md)：未来学习台MVP功能和分期边界。
6. 看 [prompts/roles/README.md](prompts/roles/README.md)：全部AI角色及可复制提示词。
7. 先从01-A开始进行**来源→证据→教学蓝图→教材→卡片/测评→独立审稿→发布**的试点。

## 既有课程约束
- 52周、39单元、356个**学员学习小时**，不等于教材编写工时。
- 第一单元01-A～01-G，7节课、21项微目标，其中01-G为2个综合能力节点与1个单元验收节点。
- 课程可以一章通读，**不要求每个知识节点都是独立完整课本**；节点精确链接到正文锚点、练习与来源。

## 不要混淆的三类数据
- **教材/课程**：`lessons/` + `curriculum/`；公开知识，Git管理。
- **证据与测评题库**：`sources/`、`assessment/`；答案与评分rubric应独立于学生版。
- **个人学习记录**：未来学习台独立存储，**不能公开commit到本仓库**。示例文件仅用于说明结构。

## 现状
已有39单元索引、01号单元21微目标、第一批原始来源的种子清单、21节点与关系数据、角色指令及标准化模板；01-A至01-D的学生版学习材料已归档到供个人学习的[已完成教材目录](finished-lessons/README.md)；尚未开发独立运行的学习台。

`main`只收录已明确标记审校状态的内容。仓库可见性（2026-12-01）：经项目负责人明确授权，本仓库当前临时设为Public，供外部AI审稿人读取教材、来源与学生测评材料。整本教材全部完成后，由负责人将仓库改回Private。Public审稿访问不等于G6通过、负责人批准或G7正式发布；正式对外发行仍须完成素材许可与发布授权核查。教师答案和评分密钥继续存放在独立Private教师仓库。


第一单元发布状态（2026-10-30）：01-A至01-F均已有Private学生学习版归档；01-D、01-E、01-F本次完成正式学生版发布。01-G仍在课程设计阶段，未作为教材发布。


## 第二单元发布状态（2026-11-21）

- **02-A《股票代表什么：从持有股票到股东身份》v1.0.0**已由负责人实际使用并验收，PR [#79](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/79) 已合并至 `main`。
- 合并提交：`0b4db634014afdf5c44ce5e9373ec31274d6e701`。
- 正式Release：[02-A-v1.0.0](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/releases/tag/02-A-v1.0.0)，含完整学习材料PDF、教材PDF、课后练习PDF、自检卡PDF和网页ZIP。
- 02-A-v1.0.0最初在仓库Private期间创建。自2026-12-01起，主仓库按负责人决定临时Public以便外部AI审稿；本次可见性调整不新建Release、不代表任何课程取得新的发布批准。整本教材完成后再由负责人统一改回Private。


## 02-C公开学生版归档（2026-12-09）

- [02-C课程入口](finished-lessons/02-C/README.md)
- [20条来源与公开使用范围审计](reviews/02-C-source-audit.md)
- [负责人公开发行授权记录](reviews/02-C-release-authorization.md)
- [G7交接记录](reviews/02-C-g7-handoff.md)
- [学生主PR #86](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/86)

教师答案和评分密钥仍留在独立Private教师仓库；本次公开范围不包含教师资料。
