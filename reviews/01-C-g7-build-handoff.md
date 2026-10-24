# 01-C｜G7私有HTML候选工程交接单（2026-10-23）

- **角色/目标**：08版本发布/构建，执行受控Private学生HTML候选构建与源码级回归；不进行对外发布或合并。
- **课程/节点**：01-C《股票与债券的本质》，`K-01-C-01/02/03`、`Q-01-C-01/02/03`。
- **仓库/分支/追踪**：Private`qiangzhuangmeili-ui/a-share-learning-textbook`、`lesson/01-C`，Issue #64、主Draft PR #65；不改变base main和权限。
- **授权**：用户于2026-10-23“同意”批准`editor-approved`和G7技术/安全验证；没有授权`G7-released`、merge、public/tag/release。
- **本轮实际文件**：`finished-lessons/01-C/index.html`（blob`956cca8c466dc74078b1a9c5c8e99cddbc77dc8f`）、`finished-lessons/01-C/assessment.html`（blob`4742c937202b42caa2d21adfbb8ad8cb2620b4f2`）、`finished-lessons/01-C/manifest.json`、`finished-lessons/01-C/README.md`、`scripts/validate_01c_release_candidate.py`、`reviews/01-C-g7-html-candidate.md`和本交接，队列同步更新。GitHub各文件提交、正文和最终blob应以实际远端`fetch_file`结果为准。
- **输入文件**：`lessons/unit-01/01-C.md`、`assessment/unit-01/01-C.md`、三原创SVG、`cards/unit-01/01-C.json`、`curriculum/nodes-01.csv`与`edges-01.csv`、`reviews/01-C-editor-approval.md`、`prompts/roles/08_RELEASE_ENGINEER.md`、`docs/PROJECT_WORKFLOW.md`。
- **已执行校验**：两HTML均已实际由原生Markdown/SVG生成并提交Private GitHub；初次SVG内部ID合并冲突已在未提交前拦截，修复后重新构建；远端回读验证HTML ID唯一、跨页相对链接/碎片标识有效，3个嵌入原生SVG、课程3K+正式题3Q各唯一、全部卡片无教师答案直链。源图谱无环的JS静态检查沿用G7 preflight。
- **未执行项目**：尚未在真正浏览器打开或截图；未真实生成、打开、渲染01-C PDF；`scripts/validate_01c_release_candidate.py`已写入仓库但没有在持有完整Private代码的本地checkout中运行；最近Actions失败时runner为空且steps=[]，不能称Python验证执行；没有对原Git refs/历史与教师Vault全部协作者/App/备份做最终审计。
- **实际法律状态观察**：G7本轮可确认2023公司法、2006破产法及证监会222号令官方页面存在；2026年8月人大仍审议企业破产法修订草案，2026-09媒体仍讨论二审稿；**发行当日继续查新**。
- **G6 Minor**：1开篇金额、2共益债务解释、3第三题负荷、4图3价款箭头，为非阻断；暂未修改学生教材/练习/原创图语义，不重启整本G6。
- **安全**：HTML只取学生正文、正式练习和3幅原创图；不包含受控教师答案。Git历史既有教师答案和部分验算历史风险，**不得将原Private源码仓库切Public**。正式学生仓库必须是使用安全白名单、全新无污染历史构建的独立副本。
- **门禁**：`editor-approved=DONE`，`G7-html-candidate-CREATED`，`G7-source-navigation-PASS`，`G7-PDF-and-real-render=PENDING`，`G7-safe-publication=BLOCKED`，`G7-released=NO`。
- **下一步**：在真正授权的Private checkout中执行新的验证脚本并留运行日志、用WeasyPrint等生成PDF候选并视觉验收、检查所有HTML/图/锚点的真实浏览器呈现、记录二进制哈希与安全白名单、最终复核法规时效；把证据报告提交给项目负责人单独决定是否准予发布。未经明确授权不对外发行。
