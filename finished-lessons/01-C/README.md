# 01-C｜股票与债券的本质：私有G7构建候选

> **状态：`unreleased / private-G7-rc1`。** 内容经项目负责人批准，但**尚未完成G7工程/安全验收，也没有获得最终出版授权**。本目录仅位于Private仓库的课程Draft PR工作分支上，不是已公开的教材，也不是经验证的最终发行包。

## 可查看的候选页面

- [教材HTML（index.html）](index.html)：依据`lessons/unit-01/01-C.md`生成，三张G4原创SVG以内嵌方式包含于页面；图示的内部ID已隔离避免碰撞。
- [独立练习HTML（assessment.html）](assessment.html)：依据`assessment/unit-01/01-C.md`生成，保留三个正式题的隐藏稳定锚点，**无参考答案**。
- [构建与来源清单（manifest.json）](manifest.json)：记录源文件/网页的Git blob SHA、G7已执行的源级检查和PDF、浏览器渲染及安全审核缺项。

已实际生成 **[01-C完整学习材料｜14页PDF候选](01-C-完整学习材料-G7候选.pdf)**（教材11页＋练习3页）。本文件为**仅在Private分支中的G7构建候选，不是已批准发行的PDF**。经原文件SHA核对、PDF全文抽检、14页实际渲染拼图查看，并将7处构建机`file://`超链接改为PDF内跳转，保留4条官方HTTPS引用；详细SHA-256和校验状态见[manifest.json](manifest.json)。

## 可复现的本地校验与PDF候选构建

项目维护人在**已授权的Private本地检出目录**中安装合适的Python和WeasyPrint后，可先执行：

```bash
python scripts/validate_01c_release_candidate.py
```

这会比对Git blob内容SHA、两张HTML之间的相对链接/锚点、课程图谱和学生答案隔离字段。若环境具备WeasyPrint，且前述校验成功，可按需另外生成**仍需人工视觉核查**的两份PDF候选：

```bash
python scripts/validate_01c_release_candidate.py --pdf-out /private/verified-candidates
```

请使用您真正有权读写、不会自动共享的私有目录替换示例输出路径。**此备用WeasyPrint命令仍未实际执行**；本次14页候选PDF是在连接的授权Windows设备中由Microsoft Edge无头打印两张HTML、再用pypdf合并、改写本地超链接并使用pypdfium2渲染检查生成。**GitHub Actions与原仓库的通用本地复核脚本仍没有运行成功的证据**；最终验收需独立可复现日志及安全副本审计。

## 私有发行候选限制

1. 本目录目前不是独立离线包：两张HTML自身的图及样式已嵌入，互相导航使用相对链接，**仍需在真实浏览器中实际打开、离线点击和视觉检查**。
2. 来源法律引用指向权威政府网站，需联网阅读，并必须在真正发行时再次核实最新生效法条；2026《企业破产法》修订草案不能替代现行法。
3. 学生学习材料**绝不包含**教师完整参考答案、评分键、评分样例、真实学员数据或Private教师仓库直链。
4. Git源码旧历史包含跨课教师评分或编辑验算记录，**不得直接把本教材仓库或全Git历史设为Public**。正式对外发行只能审查后按**学生文件白名单**产生全新、独立的无敏感历史副本。
5. 最新GitHub Actions图谱工作流曾报告failure，但runner为空、steps=[]，因此没有实际Python校验结果。已有JS源级结构验证不是CI完成的证据。
6. 只有HTML/PDF真正构建/检查、图片/链接/锚点实际通过、版权与法规时效确认、教师答案隔离和历史安全核查后，再由项目负责人**另行批准**最终发行。

相关审批与工程检查证据分别见`reviews/01-C-editor-approval.md`和`reviews/01-C-g7-preflight.md`。本文件不改变`G6-content-pass`及`editor-approved`的已记录治理状态；`G7-released`仍为**NO**。
