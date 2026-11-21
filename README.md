# A股投资学习教材与知识网络（V0.2 规划包）

> **状态：设计及第一单元试编准备中。** 本仓库只收录已审校的教材以及标注状态的草稿/结构化数据。尚未建成可运行的学习台，更未验证学习效果。

**优先目标**：一套不依赖ChatGPT、可以直接阅读的中文原创教材；教材内容以稳定的知识节点 ID 拆分，配有概念网络、练习、自检卡、关联资料、原始证据。未来可由独立前端构建“点亮知识网络”的学习台。AI导师、定时任务与角色协作均为**可选工具**。

## 学习资料下载（固定入口）

**[打开「已完成教材」文件夹](finished-lessons/README.md)**：现已归档01-A、01-B、01-C和01-D的学生阅读材料、独立练习与离线学习入口；01-C可直接下载完整PDF，01-D的PDF成品暂通过本次会话附件领取，源码库目录暂未收录二进制PDF。日常学习优先从这里进入。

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

`main`只收录已明确标记审校状态的内容。仓库建议初期Private；如未来公开，须先审核素材许可。


第一单元发布状态（2026-10-30）：01-A至01-F均已有Private学生学习版归档；01-D、01-E、01-F本次完成正式学生版发布。01-G仍在课程设计阶段，未作为教材发布。


## 第二单元发布状态（2026-11-21）

- **02-A《股票代表什么：从持有股票到股东身份》v1.0.0**已由负责人实际使用并验收，PR [#79](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/79) 已合并至 `main`。
- 合并提交：`0b4db634014afdf5c44ce5e9373ec31274d6e701`。
- 正式Release：[02-A-v1.0.0](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/releases/tag/02-A-v1.0.0)，含完整学习材料PDF、教材PDF、课后练习PDF、自检卡PDF和网页ZIP。
- 本仓库保持Private；Release仅对有权限的仓库协作者开放，不代表公开发布。
