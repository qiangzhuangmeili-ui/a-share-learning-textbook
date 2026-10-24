# 01-C｜G7获用户授权的学生资料正式分发记录（2026-10-24）

> **发行范围明确限定**：`released-to-authorized-private-student-repository`；不是`public-GitHub-release`、GitHub Pages站点、公开Git仓库或公开可访问的PDF镜像。此处的“正式发布”是项目负责人已明确授权并将正式版文件提交到独立学生资料仓库供授权用户阅读。由于当前GitHub连接器**没有创建/公开仓库以及跨库复制二进制文件的动作**，不可冒称已经实现全互联网公开。

## 1. 授权与质量关卡

- 用户于2026-10-24明确：“**可以了，我已经使用过，可以发布了**”，构成01-C正式发行授权；较早的`editor-approved`审批另有记录。
- G6独立定向复核结果按项目方在先前对话提供的摘要：**92/100，Critical=0，Major=0，Minor=4**；原88分报告与受控评分资料整改历史仍在原Private仓库；不得将本记录误当新的独立G6评分。
- 01-C原学生主体/三道独立题未改金融结论或测评能力，HTML只是把“G7候选/未发行”提示改成“正式学习版v1.0.0”，自检卡只移除了与教师私有资料存放相关的内部元数据，保留全部答案字段null。

## 2. 真正交付给学生独立仓库的内容

- **发行仓库**：Private `qiangzhuangmeili-ui/a-share-learning-student-preview`。这不是原教材库的fork，之前为01-A学生预览建立；本次**在其自身既有历史上新增01-C版本**，不复制原教材库历史。由于仍有未独立批准的01-A预览，绝不可直接将整个学生预览仓库设为Public。
- **学生发行版本**：`01-C/v1.0.0`，发布日期2026-10-24；`main`新增提交 `a3e11a1a6649b0ec41549879990971b897d0fa65`，另有 `release/01-C-v1.0.0` 分支精确指向同一提交，供版本回查。
- **发行入口**：`releases/01-C/v1.0.0/README.md`；根目录`README.md`已加入本课正式版入口，仍把01-A标为“未正式批准的历史预览”。
- **学生版交付清单（Git SHA见版本manifest及发布提交）**：`index.html`、`assessment.html`、`lessons/unit-01/01-C.md`、`assessment/unit-01/01-C.md`、`cards/unit-01/01-C.json`、三张原创SVG、`curriculum/01-C-graph.json`、`README.md`、`manifest.json`，加学生仓库根`README.md`、`CHANGELOG.md`，共**13项实际提交**。
- **PDF保留原Private链接**：课程14页`finished-lessons/01-C/01-C-完整学习材料-G7候选.pdf`仍在原教材Private分支。已在先前G7真正核验Git blob `0e614cd29a28e633b5ea69e888cf6b138e8a43e6`、SHA-256 `12e6fc40e8a57f7698a11d4d2abd3e65a1814f35dc87eff0ba08b6184b331129`、14页、7个内部GoTo、4个政府来源HTTPS、0个本地file URI。当前连接器无法从原私库读取/复制二进制blob到学生库，因此**PDF没有在新学生库自包含**，发布入口向拥有原仓库权限的学习者提供源文件链接；不得让其他人误以为无登录限制能访问。

## 3. 安全与核验

- 实际创建学生版Git blob并以一棵含**13个精确白名单条目**的新树原子提交入独立学生仓库main，拒绝复制任何`reviews/`、`rubrics/`、`tests/`、真实学员文件或原源码Git ref/提交历史。
- 实际远端再次读取正式教材HTML（内联3张原创SVG）、试题HTML（3个稳定正式Q锚点）、6卡JSON、发行清单：答案引用`answer_ref/rubric_ref`均null，且不授予自动`mastered`；删去卡片根级内部教师存放状态文字；没有教师Vault直链。
- 三仓库（原教材库、Private教师Vault、学生发行预览库）**全部维持Private**；未merge原PR #65，未更改原库public属性，未向任何私人仓库加陌生协作者。尚未完成全Git refs与App权限的独立安全审计，所以并**未作公开网络发布**。
- 另一个已存在的旧学生预览01-A没有被本次批准升级为正式发行。
- 当前用户可以通过已有授权的学生GitHub仓库阅读正式01-C Markdown/HTML，及在原Private源库下载已验证PDF。

## 4. 发行日适用法规查新范围

2026-10-24外部检索核查：
- 商务部转载国家法律法规数据库2023年《公司法》标记**现行有效**，2024-07-01实施：<https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=98771>。
- 国家法律法规数据库检索2006年《企业破产法》标记**有效**，2007-06-01施行：<https://flk.npc.gov.cn/detail?id=2c909fdd678bf17901678bf63c7c0343>。2026年8—9月的人大审议/公众征求意见材料仍明确称**修订草案二次审议稿**，不能把草案误作新生效法。
- 证监会第222号令公告和PDF入口可读：<https://www.csrc.gov.cn/csrc/c101953/c7438204/content.shtml>。
- 法规检查为本轮能访问到的官方来源与定向搜索，不声称检索了所有立法数据库/司法解释或针对真实个案提出法律结论。

## 5. 尚未完成但不应歪曲的公开发行工作

- **Public发布状态：否**。本连接器不能创建全新公共GitHub仓库、切换既有仓库Public或发布公开GitHub Pages。若下一步要“无登录公开传播”，必须从本独立学生Private库再次筛选**仅01-C**到新的public仓库/站点，绝对不要公开含01-A历史预览的整个现有学生库或污染的原源码库。
- **PDF安全镜像状态：未完成**。新私有学生库没有内嵌PDF二进制。对有原源码权限的项目负责人，原经验证的PDF仍可下载。
- **权限全量审计**：教师Vault与学生私有仓库的协作者/App授权完整审计未完成，不能声称通过公开发行级别的安全审计。
- 未来学习台/手机真机与PDF/UA专项另设适用性测试；不把其未完成反写为G6内容不通过。
- 4项非阻断G6 Minor继续登记，后续版本可定向改稿。任何重大法源变动触发G2/教材/测评定向复核。

**本轮精确状态：`01-C-G7-private-release-v1.0.0-COMMITTED / owner-authorized / learner-assets-verified / public-web-release-NOT-DONE / binary-PDF-in-preview-NOT-COPIED`。**
