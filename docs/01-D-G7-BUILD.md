# 01-D G7学生版工程候选（未发布）

## 版本与范围
- 本脚本适用于当前分支源文件。**2026-10-25分类框架修订后，原G6 95/100仅适用于修订前SHA；新版本定向复核未完成前，构建产物只能标记为修订候选，不是已批准教材。**
- 候选状态为`classification-revision-pending-targeted-review`，构建完成后仍为未发布候选。2026-10-25项目负责人已确认审稿通过且可进入G7，但**并未授权将私有源码/教师答案公开，也未签署G7实际发行决定**。
- 脚本严格白名单打包学生文件，不读取教师专用私有仓库；产物为三份HTML、三份PDF及ZIP，仅用于工程与编辑验收。

## 可复现构建
从教材仓库的`lesson/01-D`分支根目录执行：

```bash
python -m pip install -r scripts/requirements-g7.txt
python scripts/build_01d_g7.py --out-dir dist/01-D-candidate
```

结果应包含`index.html`、`assessment.html`、`self-check.html`、`01-D-阅读教材.pdf`、`01-D-独立练习.pdf`、`01-D-自检卡.pdf`、`01-D-student-candidate.zip`与`manifest.json`。需要先在适用构建环境安装可显示中文的字体（建议Noto Sans CJK SC），PDF必须实际渲染核对，不得仅凭“存在%PDF头”声称版式合格。

本仓库尚未建立可靠GitHub Actions runner。**首次实际构建日志需由执行上述步骤的人员附带环境、依赖版本、控制台输出及文件指纹；脚本提交本身不等于已经执行。**

## 工程校验与安全
- 读取当前节点/先修CSV，检查21节点、30条requires边、无悬空节点或环。
- 三个教材知识锚点、三个正式Q题锚点、卡片9个唯一ID及Q映射。
- HTML内部相对链接和HTML锚点，图示文件存在；外部网址只计数，不自动证明所有可用。
- 三份PDF均真实写出PDF字节并纳入ZIP候选（但需人工/render检测断页、字体、图像）。
- 仅从白名单复制学生资料；JSON`answer_ref`必须全部为null，不允许教师钥匙进入学生文件。

## 已独立提交的Private静态预览
- 独立学生预览仓库下的`previews/01-D-candidate/`含已实际构建的3份HTML及学生源材料；**这不是正式发行目录**。
- HTML页面结构已静态核验三个知识锚点、三个Q题锚点及SVG链接；未声明移动端真机、PDF或CI已通过。
- 历史G6记录：`reviews/01-D-g6-targeted-review.md`，95/100、Critical=0、Major=0、Minor=2。该分数与放行意见只对应修订前SHA；当前两轴分类修订涉及学习产出、题目措辞及判分合同，需定向复核后才能重新确认内容放行。

## 仍需G7放行验证
1. 实际在有中文字体的环境运行本脚本，保存控制台日志和输出HTML/PDF/ZIP SHA-256；将PDF逐页栅格化检查无乱码/裁剪/溢出。
2. 检查所有外部参考链接、法规在发行日期的有效版本；2026-10-09证监会基金运作规章修订目前为征求意见，2026-11-08反馈截止，不能当已生效。
3. 审查学生仓库白名单与教师Vault隔离、Private协作者/部署权限、公开发行时全部Git历史与第三方许可。
4. 在上述证据可复核后，向负责人提交G7发行建议；**未经单独授权不合并主PR、不创建正式Release/tag、不将任何仓库设为Public**。

适用要求：`docs/PROJECT_WORKFLOW.md`，`prompts/roles/08_RELEASE_ENGINEER.md`。
