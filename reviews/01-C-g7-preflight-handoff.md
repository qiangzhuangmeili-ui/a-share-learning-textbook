# 01-C｜G7首轮预检交接单（2026-10-23）

- **角色/本次任务**：项目负责人内容采纳记录＋G7版本发布与构建工程首轮验证，角色08约束`prompts/roles/08_RELEASE_ENGINEER.md`；不合并、不公开、不发行。
- **日期/课号及节点**：2026-10-23；01-C《股票与债券的本质》，`K-01-C-01/02/03`。
- **仓库与状态**：`qiangzhuangmeili-ui/a-share-learning-textbook`，Private，`lesson/01-C`，Issue #64、Draft PR #65；教师评分仅在另一Private教师仓库。
- **用户授权**：用户对“项目负责人确认`editor-approved`、随后G7验证”的提议答“同意”；`reviews/01-C-editor-approval.md`已实际提交commit `79358cba71e7196e352f602de05b8a40451c78ba`。同意**不等于正式合并或发布授权**。
- **G6交接依据**：`reviews/01-C-g6-targeted-review-record.md`归档项目方报告的92/100、Critical0/Major0/Minor4结论；初审88分报告留存，独立定向报告完整签名/五维分项仍未提供。学生内容候选commit `939506bf06801eb2260bdf7e2ba715bfc9cfe01d`。
- **本轮实际新建**：`reviews/01-C-editor-approval.md`、`reviews/01-C-g7-preflight.md`（commit `7d12d55f2a3ae8dfcc4bf3665767d2a03fe63227`）、`docs/WORK_QUEUE.md`更新（commit `0342af212132ddf35774ff5ad006d5b2bb66b0dd`）、本交接单。实际落地以GitHub返回SHA为准。
- **真实读取与静态校验**：教材、三正式题/六卡、3原创SVG、nodes/edges、审批/G6报告、源码规范与Python工作流。JS核21节点/35边/30 requires无环；三K及三Q锚点各唯一；教材/试题9个相对链接存在；六卡对应题号的重学/题目链接可定位；SVG具title/desc及图注文字；卡片教师答案引用均null。初次脚本错误地取整个`lesson_anchor`路径，已修正按`#`取真正ID，3/3锚点复检通过。**这不是HTML/PDF渲染或真实CI执行**。
- **最新法律外部观察**：官方中国公司法2023现行有效网页、审计署2006破产法文本、证监会222号令公告、北京市2019证券法有效页可打开；2026-08-25新华社二审报道及2026-09-30上海发改委转载仍讨论**破产法修订草案**，并非已生效新法。未穷尽截至本次实际发行日的一切立法变动；最终G7发布仍须再次核法。
- **实际Actions情况**：从GitHub REST读取Run ID `39939790750`，`completed/failure`；其`structure`job`runner_name`为空且`steps=[]`，所以没有Python校验脚本运行证据。不能说教材CSV校验failed或Python CI pass。需工程方排查无runner/无step原因，并取得可复现验证日志。
- **安全硬约束**：当前源码Private历史已有01-A教师评分历史和01-C部分正式题验算旧编辑记录；**绝不可直接公开这个Git仓库或其Git历史**；学生发布副本必须仅含白名单资源、使用新安全历史，并验证教师答案/所有敏感字段零泄露。教师仓库全部协作者、App/部署权限未专项审计。
- **未完成**：未真正构建、打开或验收01-C HTML/PDF，未生成正式manifest/版本SHA256/Changelog或发布包；未完成全Git历史/公开副本安全扫描、实际工程CI、法律发行时点终核及用户最终发布批准；未打Tag、Release、未并main、未改Public。
- **门禁结论**：`editor-approved=DONE`、`G7-static-source-preflight=PASS`、`G7-build/PDF=NOT EXECUTED`、`G7-security-and-CI=BLOCKED/PENDING`、`G7-released=NO`。
- **下一步由角色08/维护人执行**：固定学生白名单和候选版本；在受控构建环境真实运行`scripts/validate_curriculum.py`或可复现等效脚本，生成并人工打开静态HTML/PDF，逐项检查图片和链接/锚点；签署版权、法令时效及无答案安全；仅在这些完成并再次获得项目方**独立发布授权**后才安排Tag/Changelog/发行或合并。
