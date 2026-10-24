# 01-C｜G7学生HTML构建候选与源码级校验（2026-10-23）

> **门禁结论：`G7-HTML-candidate-CREATED / source-and-navigation-static-check-PASS / PDF-not-built / browser-render-not-tested / release-security-blocked / G7-released-NO`**。本记录不是正式静态发行许可。所有变更继续留在Private仓库Draft PR #65之`lesson/01-C`分支，无合并、Release、Tag或公开。

## 1. 构建目标、来源冻结与真实产出

原学生内容候选`939506bf06801eb2260bdf7e2ba715bfc9cfe01d`，项目方独立定向G6归档结论92/100且Critical/Major=0，负责人于2026-10-23在对话回复“同意”而触发`reviews/01-C-editor-approval.md`内容采纳和G7工程验收许可（不是发布授权）。

**本轮通过GitHub Private连接器实际获取以下源码**：

|源文件|Git blob SHA1|
|---|---|
|`lessons/unit-01/01-C.md`|`a48322476cded9961922f42ba647773eff09f4e2`|
|`assessment/unit-01/01-C.md`|`b8de7c000097e0c7f75b1054c37ead83b5e719b6`|
|`figures/unit-01/01-C-equity-rights.svg`|`d83a569465e4ee16f3b7bb48e84b937d146f9bca`|
|`figures/unit-01/01-C-bond-cashflows.svg`|`29cffecc8c1b9114c0ff063ddbe844979b9fbfb9`|
|`figures/unit-01/01-C-returns-priority.svg`|`e7af2d72866a6a2e0e1721fb03d757500dfd4682`|
|`cards/unit-01/01-C.json`|`61a3f6f178522afc2a17dc54e2483c6a4ca1f945`|

**实际GitHub已提交**：
- `finished-lessons/01-C/index.html`：自包含学生HTML章节，**原3张SVG直接嵌入**，含CSS、阅读结构、练习相对链接、打印样式；创建commit `56ffc06066455bc7b829fccf4ae4393822359397`；回读blob `956cca8c466dc74078b1a9c5c8e99cddbc77dc8f`。
- `finished-lessons/01-C/assessment.html`：自包含无答案学生练习HTML，可返回教材锚点；创建commit `d492be2386bac83bf6011161f108e869ca891a03`；回读blob `4742c937202b42caa2d21adfbb8ad8cb2620b4f2`。
- `finished-lessons/01-C/manifest.json`：两HTML的精确Git blob SHA1、源文件blob、PDF标记为`not_generated`、安全白名单、发行授权缺项、源码级验证与未实测范围；首建commit `594450ebd14e17858256f85bed4da7f6c8b26bca`，添加受控校验/PDF候选脚本引用commit `a9bb5813d161eacaf05e6dd74e47157b914f9161`。
- `finished-lessons/01-C/README.md`：Private试运行说明、内部页面入口、未发布说明、受控本地校验/PDF生成命令及禁止直接公开原历史；创建commit `2236ca8700195d6fff66cd22db2517ef762eb8df`、改订commit `878c909e8c52311618a244b5625cde713482b669`。
- `scripts/validate_01c_release_candidate.py`：只用标准库对私有本地checkout中的课程网络、页面HTML锚点/链接、卡片答案字段和源/输出Git blob SHA进行可复跑核查；可选用已安装的WeasyPrint产生两份**仅供候选**PDF。首次commit `312fdcbaae4a5615c3b7b307c730f5c0675e7eca`；修正SHA1 Git blob NUL分隔符和检查状态顺序commit `8d32c10fddc1c0f61889ed7750a3041d2afbf6c8`，回读blob `321559a9397b8bafdb78de21054a23aeafdfc4ba`。

### 输出构建事故与恢复

首次HTML构建尝试在**提交前静态自检**发现：3张SVG直接以内联方式合并后，其内部`id`有重复，可能使DOM ID不唯一。工具在提交前**主动终止**，没有上传这次错误产物。随后为各SVG内部id与相应的引用加不同前缀（不改图的语义/图形内容），重新生成并成功在Private课程分支实际提交以上两页。

## 2. 实际执行的校验与证据

- 使用GitHub连接器对两份生成HTML再次`fetch_file`读回，获取上述精确输出blob SHA1。
- 从回读HTML提取所有`id`、`href`，验证两页面内部相对路径和碎片定位均指向存在页面/唯一锚点；教材的`node-K-01-C-01/02/03`和练习的`Q-01-C-01/02/03`各存在且唯一。
- 自包含教材页嵌入**3**张真实原创SVG；为避免ID冲突分别作前缀命名；再次检查文档所有HTML/SVG `id`无重复，检查SVG内`url(#...)`引用没有悬空，图示带原有title、desc、role语义。
- 实测源级文本片段包含本课不同情境公司、核心现金流概念；独立HTML页包含三组新试题的虚构企业名称。Card JSON学生侧`answer_ref=null`、`rubric_ref=null`、`teacher_key_location=null`，没有把教师标准答案路径或内容嵌进输出。
- 自检未发现`<script>`、`<iframe>`、教师`rubrics/01-C`直链或`../../`等未转换原文相对路径。教材原始4项官方来源HTTP链接仍保留；这项验证是**源文件/字符串/链接结构检查**，不是联网用户实际点击或浏览器渲染效果审查。
- 原G7首轮预检的21节点、35边、30 requires无环等结构结果仍适用；本轮HTML内容没有改写图谱或正式题目的评分能力要求。

**实际未执行**：
1. 没有在实际浏览器中打开两张生成HTML并做截图/版式与A4分页检查，因此不能报告`browser-render-PASS`。
2. 没有从构建候选实际生成PDF；PDF文件不存在，没有可复核PDF页数、UTF8中文字型、表格、图片/分页或实际SHA256；不得报告`PDF-PASS`。
3. GitHub Actions最近查到runner为空、steps=[]、结论failure；Python CI脚本未执行。新提交的`validate_01c_release_candidate.py`只在GitHub创建/审阅，**没有在包含完整Private仓库的本地checkout里真正运行**，不得宣称它的执行结果PASS。脚本也仅验证已生成的HTML，不是本轮HTML渲染器源码的完整重演。
4. 未完成所有Git ref/历史扫描、教师仓库全部协作者/App权限审计，也未审计发布用的新安全历史。已知跨课旧Git历史存在教师答案/部分考试验算；**严禁公开本Private源码仓库**。

## 3. 安全与法律边界

- 实际HTML候选只由**教材+练习+三幅原创SVG**按白名单生成，不纳入`reviews/`、`sources/`、`rubrics/`、教师Vault资料、学生作答数据、Git历史。
- 教材引用的四个法源保持为**官方原始链接**，2026企业破产法修订二审稿不能直接认作生效新法；2026-10-23正式时效检索是有界资料检查，**发行日需重新核对**。
- 版本`01-C-G7-rc1`为**私有工程构建候选**，不是`G7-released`发行版；无最终发布授权，未生成正式HTML/PDF离线包下载链接或公开发行路径。
- 4项G6 Minor为非阻断待办，教材正文与原SVG原语义保持，未偷偷变更教学或试题标准。

## 4. 下一步的定向验收顺序

1. 在具权限的私有 checkout 下真正执行`python scripts/validate_01c_release_candidate.py`，保留结果日志；用WeasyPrint等经过记录的renderer从真实两份HTML产出PDF候选、记录SHA256。
2. 对两HTML与PDF**实际**进行浏览器/离线链接、每页视觉、字体、表格、三幅图与无障碍文字替代检查；失败则定向改构建器与产物，不改G6核心内容。
3. 审查学生白名单、新发行repo及其全部可见历史、教师Vault访问边界、官方法令发行时点和转载许可；在**与原Git历史隔离**的新私有发行路径做候选验证。
4. 向项目负责人呈送完整G7证据与余项，取得**额外明确的发行许可**后方可制作正式`G7-released`；不得仅凭已生成HTML自行merge、Publish或切Public。

**真实可确认的成果是：两份私有HTML候选已存在并从GitHub远端核对；PDF与正式G7发行均未完成。**
