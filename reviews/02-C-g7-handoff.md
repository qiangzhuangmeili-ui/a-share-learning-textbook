# 02-C G7交接记录｜本地静态构建候选

- 日期：2026-12-01
- 课程：02-C《公司赚了钱，为什么不一定分红》
- 主仓库/分支/PR：`qiangzhuangmeili-ui/a-share-learning-textbook` / `lesson/02-C` / [PR #86](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/86)
- 前置门禁：`G6-content-pass`（92/100，Critical=0，Major=0，Minor=7）；负责人于2026-12-01批准进入G7，批准记录为 `reviews/02-C-editor-approval.md`。
- 本记录性质：本地构建与人工交付核对记录；**不代表G7整体通过、PR合并或正式发行**。

## 1. 本地交付物

本地候选目录：`/mnt/data/02-C-G7-candidate/`

- `index.html`：学生教材网页
- `assessment.html`：正式练习网页
- `self-check.html`：六张学生自检卡网页
- `02-C-textbook.pdf`：教材PDF，11页
- `02-C-assessment.pdf`：正式练习PDF，3页
- `02-C-self-check-cards.pdf`：六张自检卡PDF，3页
- `02-C-complete-study-material.pdf`：完整学习资料PDF，17页
- `02-C-网页学习包.zip`：离线网页学习包
- `BUILD-MANIFEST.json`：输入版本、构建统计、限制与文件SHA-256
- `data/graph-02-C.json`、`data/source-registry-02-C.csv`：02-C课程子图及14条相关来源元数据
- `assets/02-C-profit-cash-dividend.svg`：原创SVG原件
- `source/`：学生教材、正式练习、自检卡JSON的构建输入副本

## 2. 已完成的静态核对

### HTML
- 3个HTML页面均生成。
- 教材3个节点锚点存在：`node-K-02-C-01/02/03`。
- 正式练习3个题目锚点存在：`Q-02-C-01/02/03`。
- 六张自检卡均存在；图片替代文本存在；本地相对链接及锚点检查通过。
- 页面设置 `noindex,nofollow`；不作为已部署网站。

### PDF
- 四份PDF均成功生成；34页均可提取非空文本，未发现替换字符。
- 对全部34页生成缩略图联系表并人工检查；另对教材关系图页、练习表格页、自检卡首尾页进行较大尺寸目视检查。
- 发现并修正两项排版问题：表格标题行空白；CJK字体不支持的列表符号显示异常。修正后表头可见，列表改用可读的破折号标记。
- PDF中的关系图使用ReportLab矢量重绘及STSong-Light中文CID字体；原始SVG保持不变并随包保留。

### 数据与隔离
- 本地ZIP压缩包完整性检查通过。
- 本地包内含02-C子图：3个节点、3条关系边、14条课程相关来源元数据。
- 完整单元图谱快照另存于分支 `finished-lessons/02-C/data/`：30个节点、50条边、39条 `requires` 关系；完整来源登记为46条。本ZIP通过 `data/README.md` 提供仓库链接，**没有声称将完整单元图谱复制进ZIP**。
- 六张卡的 `answer_ref` 与 `rubric_ref` 均为 `null`；未发现教师答案、评分密钥或教师回归文件进入学生包。

## 3. 版本指纹

- 版本：`v1.0.0`（本地G7构建候选）
- 来源核对截止：`2026-12-01`
- ZIP大小：151,061 bytes
- ZIP SHA-256：`5deb9e56d81b3f9f7704515fcdb14186c815497e010c152cf21da59841d17231`
- `BUILD-MANIFEST.json` SHA-256：`f0844e81898be4dd371d5cb0f6056fd5be7c1c725d609ad600f098362f8adccc`

## 4. 未解除的发布阻断

1. 完整来源登记46条的 `license` 状态均为“未确定”；02-C相关14条来源也均未确定。包内未复制第三方全文或图片，仅保留来源元数据及链接，但“仅链接”是否满足各来源适用条件仍需逐项核查。
2. `SRC-BSE-03`北交所规则页直接打开仍存在重定向循环，发布前需要稳定官方副本或再次完成官方索引复核。
3. `SRC-MOF-01`（CAS31）存在第三方数据库失效日期与财政部官方目录、2026版CAS30交叉引用的元数据冲突；教材保留了限定，仍应在发布前完成来源元数据复核。
4. 尚未取得本次公开分发/发行的单独授权。此前授权仅为启动G7，不包括合并PR、创建Release、公开分发或公网部署。
5. 未进行真实学员试学、计时研究、移动真机、读屏器或跨浏览器兼容测试；本次没有把这些项目描述为已通过。
6. 按项目政策未配置、未运行GitHub Actions/CI、单元测试、集成测试或自动化程序测试。

## 5. 当前结论

- **静态构建：完成。**
- **本次人工版面核对：完成，已修复发现的PDF排版问题。**
- **学生/教师隔离：本地包核对通过。**
- **来源许可与发行授权：未完成。**
- **G7整体门禁：未通过/阻断中。** 当前只能称为“本地静态构建候选”，不能标记为 `G7-static-build-validated` 或 `G7-released`。
- PR #86继续Open/Draft；未合并、未创建Release、未部署公网。教师PR #5及Private教师仓库未修改。
