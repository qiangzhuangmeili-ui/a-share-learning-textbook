# 01-C｜G7真实PDF构建、视觉与本地路径安全复核（2026-10-23）

> **仅Private仓库Draft PR #65中的工程验收证据；不是最终发行证明。** 项目负责人此前授权G7验证但未批准`G7-released`、PR merge、原仓库公开或向公众交付。原Git历史已包含教师资料/考试验算等敏感历史，另存在本次G7首次PDF构建的本地`file://`链接旧对象；**禁止直接公开本仓库、refs或PR完整历史。**

## 1. 实际受控执行环境和源完整性

- 执行方式：通过**已授权且在线的Windows计算机**的受控临时构建目录，以Microsoft Edge无头模式`--headless --disable-gpu --no-first-run --no-pdf-header-footer`实际从两份已提交的学生HTML打印PDF；使用该环境的Python 3.14+`pypdf`合并教材和练习、设置两条PDF目录书签，使用`pypdfium2`实际渲染PDF各页以供人工查看。
- 只将学生`index.html`、`assessment.html`从Private GitHub下载到**隔离临时构建目录**；没有读取教师Vault内容，也没有向PDF注入评分资料、真实学员答卷或用户身份。
- 在电脑上按Git标准`sha1(b"blob "+len(utf8_bytes)+NUL+utf8_bytes)`实际计算源文件SHA，与GitHub远端记录一字不差：
  - `index.html`：39246字节，blob `956cca8c466dc74078b1a9c5c8e99cddbc77dc8f`；
  - `assessment.html`：10309字节，blob `4742c937202b42caa2d21adfbb8ad8cb2620b4f2`。
- GitHub Actions既有最近记录`failure`但工作流job没有runner、steps=[]，因此**本次实际构建来自授权电脑的Edge/Python，不是Actions完成，也不是仓库中的WeasyPrint备选脚本已执行**。

## 2. 实际生成、查看和合并的PDF

|本机PDF阶段性文件|页数|字节|SHA-256|状态|
|---|---:|---:|---|---|
|教材单独候选|11|1083902|`9d6ab90607cae536d4058f0ec5cb2430a3e400f74660bce3bb61dfdd2c7fb0fb`|真实Edge打印生成，未单独提交至仓库|
|练习单独候选|3|330755|`67a8c29a996d6650f6dd024fd47bf4e4c4484ffb3c47a6cf4698024877cdef7b`|真实Edge打印生成，未单独提交至仓库|
|首次教材＋练习合并候选|14|1317599|`521b6a3598e80109388b353349f8d5cbb9ac4b81df6eb242fef8173ae593bdd5`|**本地`file://`链接未合规，严禁视为发行候选**；旧blob仍在私有历史|
|**最终本轮私有路径净化候选**|**14**|**1314130**|`12e6fc40e8a57f7698a11d4d2abd3e65a1814f35dc87eff0ba08b6184b331129`|**已实际提交GitHub Private课程分支，供G7进一步验收；仍未正式发布**|

- 最终私有候选：`finished-lessons/01-C/01-C-完整学习材料-G7候选.pdf`。
- 最终GitHub blob SHA1：`0e614cd29a28e633b5ea69e888cf6b138e8a43e6`。首次不安全合并候选blob `97fbaed1d0502fb874d12fcbbe86f7e057755575` 已由后续私有分支commit置换，**其旧Git历史仍存在**，不能公开历史。
- 最终PDF包含书签两项、四个来源政府网站的HTTPS链接、课程正文和三道无答案题；无额外教师评分页。

## 3. 真正发现并修复的PDF内本地路径问题

在合并PDF后实际使用`pypdf`遍历所有页面`/Annots`：
- 首次合并PDF包含**7**个本地`file://`路径（教材→练习、练习→教材及三个知识节点）；这些链接在学生电脑上无法使用，并会暴露本机临时构建位置；
- 保留**4**个合法的`https://`官方法律资料URI；
- 使用`pypdf`将全部**7**处本地URL注释替换为PDF**内部`/GoTo`页目标**；章节定位按相应章节所在页取近似页首，教材和练习的双向跳转准确指向两个部分的起始页；
- **重新打开最终PDF**逐个验证：`internal_goto=7`，`official_https_uri=4`，其它非HTTPS URI=0；在PDF实际字节中扫描`file:///`、构建环境用户名别名和临时目录标识，均未检出。**原有不合规PDF对象保留于原Private Git历史，必须保持原仓库Private**。
- 修正后14页、两条书签和可提取文字的页数仍保持一致，重新生成新SHA-256并用GitHub`create_blob`＋Git树＋fast-forward分支引用真正替换了当前分支中的PDF。

## 4. 实际页面渲染与内容安全抽样

- HTML正文和题目首页：实际用Edge无头浏览器在1220×980视窗生成两张PNG截图，并已视觉查看；中文标题、正文和导航排版正常、无首屏横向溢出。
- **真正渲染全部14页PDF**：用`pypdfium2`转换每一页为缩略图，制作4列的全页排版检查拼图并逐页观察；正文图示的方框/箭头与中文标签均有版面，后页教材术语表、法律引用、三道独立题均可见，未发现整页空白或整张图缺失。
- 使用`pypdf`抽取各页文字，初次14页所有页面均有文字，教材11页、练习3页；通过PDF专用阅读工具再抽查**最终相关页中的中文段落**和章节边界，能读到法律术语、标题和独立练习题面。PDF只含与学生练习一致的题面，不包含教师完整参考答案。
- **验收边界**：该视觉审查是HTML首页屏幕截图＋PDF14页缩略图拼图＋部分页文字抽查；并非逐页100%放大校对、PDF/UA可访问性合规认证或真实移动端/读屏器试验。需要终审时按目标使用场景深化。

## 5. 未完成与禁止事项

1. **合法发布仍未获授权**，不自动Tag/Release、合并PR、将原教材仓库设Public、对外传播本候选。
2. 未实施所有Git refs/完整历史及来源许可证白名单的独立安全审计；旧历史含教师资料和本次修正前的本地URL，不得公开。正式学生版必须通过内容白名单复制到**全新、无继承旧历史**的安全发布仓库并做独立复查。
3. 尚未全面复核教师Vault的所有协作者/App/部署权限，仍需按真正受众确认访问政策。
4. 本次已对2026年破产法进展重新检索，**2026-09-11中国人大公开征集《企业破产法（修订草案二次审议稿）》意见、9月26日截止征求意见**，该消息本身不是修法正式生效证明；未找到可证明截至本次审查时间已公布施行新修订法的官方文件。正式对外发行当天必须重新在全国人大及官方现行法源核对相关条文与生效状态。
5. 四项已知G6 Minor仍属于非阻断编辑任务，不因生成PDF而自动关闭。
6. 不把本次在Windows受控临时目录执行的Edge＋pypdf脚本冒充GitHub Actions或`scripts/validate_01c_release_candidate.py`已执行；所形成的**真实PDF构建/打开/渲染证据**独立成立。A4物理输出与下载接口的实际学生体验仍可进一步核查。

**本轮阶段状态：`editor-approved=YES / G7-14-page-private-PDF-candidate=REAL / source-hash-and-PDF-links=PASS / first-page-and-page-montage-visual-check=PASS-with-scope / release-security-history-and-permissions=PENDING / G7-released=NO`。**
