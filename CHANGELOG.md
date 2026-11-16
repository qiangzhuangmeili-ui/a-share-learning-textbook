## 2026-11-01 — 01-G G6通过并启动G7

- G6首次全量审查90/100；2026-11-01独立定向复审关闭M1及m1—m5，Critical=0、Major=0，M6仅为非阻断台账同步项，授予G6-content-pass。
- 项目负责人于2026-11-01明确指示进入G7，按流程记录editor-approved；G7候选构建与发布安全检查已启动。
- 01-G G7候选已生成4个HTML页面、2张SVG、3份图谱CSV快照及11项离线ZIP候选包；15/15公开来源链接打开成功；HTML导航、锚点、图片路径、学生答案隔离及图谱端点/requires无环静态检查通过。G7预检与交接记录见reviews/01-G-g7-preflight-20261101.md和reviews/01-G-g7-handoff-20261101.md。ZIP外部unzip/7-Zip兼容性抽测、PDF构建、Node脚本独立复跑、最终版权/再分发权限审查及G7最终验收尚待完成。PR #75保持Open/Draft，仓库保持Private，不合并main、不创建Release。

## 2026-10-30 — 01-D与01-E Private学生学习版正式发布

- 01-D：G6 95/100；更新学生版manifest与README，补充G7验收报告。HTML、11项ZIP、9张无答案卡、17个外部来源链接完成检查。17页PDF在原构建会话生成，未上传GitHub。
- 01-E：G6 90/100；归档13项离线ZIP、13页PDF、manifest、README与G7报告；补齐三个正式练习题锚点。8个官方链接已核实。PDF最终阅读器视觉抽查仍待完成，HTML为主阅读版。
- 仓库保持Private；GitHub Actions未执行测试步骤（CI-not-executed）；不创建公开Release。

# ChangeLog

## V0.2 · 2026-10-20 · 规划文件
- 从GPT辅助授课优先转为自主阅读教材优先；未来学习台为结构化扩展。
- 增加01单元21个微目标节点与类型化连线，MVP说明及进度Schema。
- 增加自检卡样本、统一教材标准、交接协议和10个角色的完整Prompt。
- 尚未完成任何单课正式教材的事实及教学审稿；GitHub远程仓库未由本包自动创建。

## V0.1 · 2026-10-20
- 初始课程编纂方案及第一单元种子数据。
