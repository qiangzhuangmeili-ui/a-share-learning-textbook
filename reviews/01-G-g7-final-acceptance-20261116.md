# 01-G《知识整合与综合验收》｜G7最终构建与验收记录

- 日期：2026-11-16
- 仓库/分支：\`qiangzhuangmeili-ui/a-share-learning-textbook\` / \`lesson/01-G\`
- Issue / PR：[#74](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/74) / [#75](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/75)
- 候选目录：\`build-candidates/01-G-g7-20261116/\`
- 状态：**G7本地构建与验证通过；负责人已批准提交PR；等待PR审阅/合并。候选仍为Private、未公开发行。**

## 1. 门禁与批准边界

- G0—G5作者侧交付完成；G6独立定向复审90/100，Critical=0、Major=0、Minor=1（非阻断），记录为\`G6-content-pass\`。
- 项目负责人于2026-11-01采纳G6报告并批准进入G7。
- 项目负责人于2026-11-16明确批准将本次G7成果提交PR #75。
- 本次批准范围是**提交到既有PR分支并请求审阅**；不等同于PR合并、仓库公开或公开再分发授权。PR合并仍待独立审阅/后续明确操作。
- 仓库保持Private；不创建GitHub Release；不把CI标记为通过。

## 2. 构建产物

候选包包含：
- 4个HTML页面：首页、教材、课后练习、自检卡；
- 2张SVG关系图；
- 3份CSV图谱快照；
- 4份PDF：教材10页、课后练习5页、自检卡2页、完整合订本18页；
- 1份PDF构建manifest；
- 1份README；
- 1个包含上述16项内容的离线ZIP。

### 构建环境与脚本

- Web/ZIP：Node.js v24.19.0，\`scripts/build_01g_g7_web.mjs\`，独立CLI执行成功。
- PDF：Python 3.14.6、ReportLab 5.1.0、pypdf 6.15.0、svglib 2.4.0、PyMuPDF 2.1；\`scripts/build_01g_g7_pdf.py\`实际执行成功。
- 中文PDF采用ReportLab内置\`STSong-Light\` CID字体，并添加ToUnicode CMap以支持文本抽取。
- 首轮视觉抽查发现SVG中文标签缺字，已修正SVG文字节点字体映射并重新构建；修复后的两张关系图抽样均可正常显示中文。
- HTML构建脚本同步修正了标题层级、移动端长文本换行、离线file协议下SVG加载策略，以及ZIP文件白名单。

## 3. 自动化验收结果

### PDF

\`scripts/validate_01g_g7_pdf.py\`结果：**PASS，0 failures**。

| 文件 | 页数 | 字节 | SHA-256 |
|---|---:|---:|---|
| \`01-G-教材.pdf\` | 10 | 50,997 | \`30a53fcaa17a9afd5a4830c348c82576a644b500499cbc16b77535261a434942\` |
| \`01-G-课后练习.pdf\` | 5 | 20,381 | \`034e7406f5ba51e3f55704ffad00ba8066693ce9621140ca258813e85230ad6b\` |
| \`01-G-自检卡.pdf\` | 2 | 7,915 | \`46f45a287e9b10b8eca61d096956e67ccf2936b2675c79ff0eb117c2770d63b3\` |
| \`01-G-完整学习材料.pdf\` | 18 | 77,661 | \`9431c99ad2be728bb49ec8eaf8b88039a34d7abcb3e774df233a7eaa3ee3b9c3\` |

每份PDF均由PyMuPDF与pypdf双解析器核对页数；逐页文本非空；可抽取中文；存在STSong-Light字体；ToUnicode字体实例数大于0；无原始Markdown链接残留；无文本越界；链接注释数与manifest一致。四份PDF的抽样页面及两张SVG均进行视觉检查。

### HTML / 浏览器

\`scripts/qa_01g_html_browser.cjs\`在Microsoft Edge \`157.0.4341.46\`下完成4页×2视口共8组测试：
- 桌面：1440px；
- 移动：390px。
- 8/8页面响应状态200；
- 8/8无横向溢出；
- 每页恰有一个H1；
- 图片无加载失败；
- 无页面异常或控制台错误。

\`scripts/validate_01g_g7_release.py\`结果：**PASS，0 failures**。检查包括HTML5/中文语言声明/viewport/CSP、无脚本与嵌入内容、相对链接和图片路径、3/3稳定知识节点锚点、3/3正式题目锚点、manifest源文件指纹、HTML/PDF哈希、学生答案隔离、图谱结构与ZIP清单。

### 离线ZIP

- ZIP包含16项学生文件，不包含教师答案、评分rubric、内部视觉抽查图或教师回归材料。
- 使用\`bsdtar 3.8.9\`与Windows \`Expand-Archive\`两种独立解压方式。
- 两种方式均成功解出16个文件；逐文件SHA-256与候选目录原文件一致。
- ZIP SHA-256：\`be1ee9f6e0a5fdfa7d3f68a43df3ea26c8dc5fbed4beff3100b0b32e5fab49d3\`。

### 图谱与答案隔离

- 图谱快照：21个节点、35条关系、30条\`requires\`、21行课程映射。
- 所有边端点存在；未发现\`requires\`有向环。
- 3个稳定节点ID和3个正式题目ID均存在。
- 6张学生自检卡ID唯一，覆盖3个节点；\`answer_ref\`与\`rubric_ref\`均为null。
- 学生ZIP/PDF只包含学生材料；未纳入教师答案、评分合同、关键错误字典或回归作答。

## 4. 版权、隐私与发行限制

- \`sources/sources.csv\`共45条来源记录，其中32条许可状态仍未明确。
- 可访问不等于可复制、翻译全文或再分发。学生材料以原创讲解和图示为主，但现有来源许可状态不足以支持公开发行。
- 本次结论仅支持**Private仓库内部保存和个人学习使用**；不授权公开仓库、公开Release或对外分发ZIP/PDF。
- GitHub Actions/CI：\`CI-not-executed\`。本次通过的是本地可复现构建和等效验证，不宣称CI通过。
- 未进行真实学员试学；课程60分钟仍是教学设计预算，不是实测学习时长。

## 5. 最终结论

**G7构建、学生资料隔离、HTML/PDF/ZIP和本地工程验证均通过；本成果已获负责人批准提交PR #75。**

PR进入审阅状态后，01-G的作者侧交付与G7工程工作可视为完成。PR尚未合并；仓库保持Private；不创建公开Release。若未来需要公开再分发，必须先逐项解决来源许可及素材权利问题。

## 6. 复核入口

- Web/ZIP构建：\`scripts/build_01g_g7_web.mjs\`
- PDF构建：\`scripts/build_01g_g7_pdf.py\`
- PDF验证：\`scripts/validate_01g_g7_pdf.py\`
- HTML/发布安全验证：\`scripts/validate_01g_g7_release.py\`
- 浏览器验证：\`scripts/qa_01g_html_browser.cjs\`
- 候选包：\`build-candidates/01-G-g7-20261116/\`
