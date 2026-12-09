# 02-C G7交接记录｜公开发行收尾

- 更新日期：2026-12-09
- 课程：02-C《公司赚了钱，为什么不一定分红》
- 主仓库/分支/PR：`qiangzhuangmeili-ui/a-share-learning-textbook` / `lesson/02-C` / [PR #86（已合并）](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/86)
- 合并时间：2026-12-09 15:56:47 UTC
- 合并提交：`cdf049c2b07ce9b0bd3d1382edb2cad27868eca6`
- G6：92/100，Critical=0，Major=0，Minor=7；负责人于2026-12-01批准 `editor-approved`。
- 发行授权：负责人于2026-12-09明确指示“允许发布并处理完所有收尾问题”，授权范围和排除项见 `reviews/02-C-release-authorization.md`。
- 本记录性质：G7构建与来源使用范围审计更新；GitHub正式Release状态必须以实际tag和资产回读为准。

## 1. 静态交付物基线

上一轮本地G7候选已生成：
- 教材PDF：11页
- 正式练习PDF：3页
- 六张学生自检卡PDF：3页
- 完整学习资料PDF：17页
- 合计34页；34页均有可提取文本，缩略图联系表及重点页完成目视检查。
- HTML：3页；教材锚点3/3、题目锚点3/3、自检卡6/6；本地链接检查通过。
- PDF排版曾修复表头空白和CJK列表符号异常。
- 六张卡 `answer_ref` 与 `rubric_ref` 均为空；学生包不含教师答案和私有rubric。

原候选PDF的内容冻结日期为2026-12-01；2026-12-09对PDF中的4处北交所链接注释完成稳定官方PDF地址替换，页数及正文内容不变。最终ZIP已重新打包并核对完整性及SHA-256。

## 2. 来源与版权收尾

- 02-C claim ledger实际引用20条来源，而不是旧G7记录所写的14条。
- 全课程图谱节点来源登记46条；本课20条claim ledger来源已全部纳入 `reviews/02-C-source-audit.md`。
- 20条来源均已更新访问日期为2026-12-09，并明确标注“未取得转载许可；仅作独立事实性引用并链接原站，不复制来源作品”。
- 本课发行范围仅包括原创教材、原创SVG、原创练习、自检卡、必要事实性信息和来源链接；未复制第三方原文、PDF、图片、图表、网页截图或附件；未声称取得第三方转载许可。
- 原北交所HTML链接存在重定向问题，教材与来源登记均已改用北交所官方稳定PDF：`https://www.bse.cn/uploads/6/file/public/202504/20250426144801_vt6e17hf4v.pdf`。官方索引显示北证公告〔2025〕21号、2025-04-25施行、现行有效。
- CAS31旧页面本次网页抓取未成功；财政部官方准则目录仍列CAS31，2026版CAS30第3条继续引用CAS31；本次未发现财政部官方废止公告。第三方数据库的失效日期不作为官方废止依据。
- 2026版CAS30的分批施行时间继续按财政部通知表述，不写成2026年所有A股公司统一适用。

## 3. 已更新的构建器

`tools/build_02C_static.py` 已更新：
- 构建日期与来源截止更新至2026-12-09。
- 同时输出46条完整图谱来源登记和20条02-C claim ledger来源登记。
- 自检卡类型显示中文标签。
- HTML不再设置noindex/nofollow。
- 输出SOURCE-AUDIT.md并更新版权说明。
- 保留不运行CI/GitHub Actions/单元测试/集成测试/自动化程序测试的项目约束。

## 4. 当前发布范围

- 学生教材、正式练习、自检卡、原创SVG、来源元数据和来源审计：可公开。
- 教师答案、rubric、评分密钥、教师回归样例：继续只在Private教师仓库。
- 学习者个人数据：不进入仓库。
- 不声称真实学员计时、移动真机、读屏器或跨浏览器测试已完成。
- 不声称CI或自动化测试通过。

## 5. 当前实际状态

- G6与负责人内容批准：完成。
- G7本地静态构建及34页PDF人工版面核对：上一轮已完成。
- 20条来源使用范围审计：完成。
- 发行授权：已取得。
- PR #86：已于2026-12-09合并至main，merge SHA `cdf049c2b07ce9b0bd3d1382edb2cad27868eca6`。
- 最终本地学生资料包：`02-C-学生学习资料包-v1.0.0.zip`，100,156 bytes，SHA-256 `492d821a26c319418b95d4db2bdae2664bee2ed8076b9a7f4d469753132a73c5`；4份PDF共34页，4处北交所旧URL链接注释已替换。\n- GitHub正式Release tag与二进制资产：尚未创建/上传/回读；当前已完成的是main分支源码和审计记录公开归档，不得误称为GitHub Release。
- 因此当前不得标记 `G7-released`；PR合并已完成；只有在Release tag及PDF/ZIP资产上传并核对SHA-256后，才能更新为正式发行。


## 6. GitHub合并记录

- PR #86：已合并，状态Closed/Merged。
- 合并提交：`cdf049c2b07ce9b0bd3d1382edb2cad27868eca6`。
- 主分支已包含学生教材、练习、自检卡、原创图示、20条来源登记、来源审计、授权记录和G7交接记录。
- PR文件清单人工检查未发现名称包含rubric、answer-key、teacher-answer、instructor-vault或regression的教师专属文件。
- Issue #85保持Open，等待GitHub Release tag和PDF/ZIP二进制资产上传、回读SHA-256后再关闭。
