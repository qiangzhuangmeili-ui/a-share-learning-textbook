# 01-G《知识整合与综合验收》｜编辑批准与G7启动记录

- 日期：2026-11-01
- Issue / 主PR：#74 / #75
- 分支：`lesson/01-G`
- G6定向复审报告：`reviews/01-G-g6-targeted-rereview-20261101.md`（blob SHA `69b98a27f1b43e67459a459ae9812272e0a20e97`）
- 首次G6全量评分：90/100；Critical=0、Major=1、Minor=5。
- 定向复审：M1及m1—m5关闭；无新Critical/Major；M6仅为非阻断台账同步事项。
- **G6状态：G6-content-pass。**
- **编辑批准：项目负责人于2026-11-01明确要求进入G7。本记录将该指令作为对G6定向复审报告的采纳授权，状态由pending editor-approved转为editor-approved。**
- **G7状态：in progress。** 本记录只授权启动G7候选构建与技术/保密/版权检查，不授权合并main、公开仓库、创建Release或向公众再分发。
- 状态流转：`G6-content-pass → pending editor-approved → editor-approved → G7-in-progress`。

## G7范围

1. 构建静态HTML教材、练习和自检卡页面。
2. 复制两张原创SVG与图谱CSV快照，生成版本manifest。
3. 检查本地链接、页面锚点、图片路径、题目ID和稳定节点映射。
4. 检查学生包不包含教师答案、rubric、关键错误字典或回归作答。
5. 检查来源链接、素材许可和再分发边界；来源可访问不等于获准全文复制或公开再分发。
6. 构建PDF与离线ZIP；记录可复现构建命令、输出SHA、文件清单和日志。
7. 最终由项目负责人审阅G7报告后，另行决定是否归档Private学生版。未经单独授权不得公开仓库或创建公开Release。

## 当前已知约束

- 学生正文以原创中文转述为主，包含官方来源链接；来源索引中的多数来源没有明确授予全文翻译或再分发许可。
- G7候选可留在Private编纂仓库用于内部验收；不得把候选构建当成公开再分发许可。
- GitHub Actions未执行的历史状态不得改写为CI通过。
- 教师评分合同和答案继续只存独立Private教师仓库PR #3；学生构建不读取教师仓库。
- PR #75保持Open/Draft/未合并；本轮不合并main、不创建Release。
