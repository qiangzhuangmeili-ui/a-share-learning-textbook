# 02-B《股东能做什么：权利、义务与治理基础》｜G7静态构建验收报告

- 日期：2026-11-27
- 版本：v1.0.0（G7 private build candidate）
- 当前门禁：**G7-static-build-validated / release-pending-owner-approval**
- 仓库/分支：qiangzhuangmeili-ui/a-share-learning-textbook / lesson/02-B
- 学生PR：#82（Open / Draft / 未合并）
- 教师PR：qiangzhuangmeili-ui/a-share-learning-instructor-vault #4（Open / Draft / 未合并 / Private）
- 本报告不授予公开发布、合并或创建release tag的权限。

## 1. G6准入依据

G6独立定向复审报告 reviews/02-B-g6-targeted-rereview-20261127.md，Blob SHA：

75ccd211f1df5a1fe892b85684cb6b72cc942112

结论：**G6-content-pass，98/100，Critical=0，Major=0，Minor=2**。五维评分为20/20、30/30、20/20、18/20、10/10。课程负责人已记录 editor-approved，并明确授权启动G7静态发布校验。

两项Minor保留：
- Minor-R1：静态单页Q3存在轻微同题线索，G6认定为非阻断；后续分步呈题可消除。
- Minor-R2：教师回归样例目前是作者人工推演，尚未完成独立盲法重评分或程序化JSON回归；不阻断G6，但仍是后续改进项。

## 2. 冻结输入版本

本次构建使用G6复审冻结版本，没有修改教材正文、正式题目或自检卡内容。

| 输入 | Git Blob SHA |
|---|---|
| lessons/unit-02/02-B.md | f40ee9fad00179e2c0ab3461992c04e4123737e9 |
| assessment/unit-02/02-B.md | eb4f68d1e9525353fa3db271c19fb898a2cbb307 |
| cards/unit-02/02-B.json | 2a3aa96d63b18b9633864eeae3e4041d3cf80a02 |
| figures/unit-02/02-B-shareholder-rights.svg | 2267546d4a349f3322cee77e21db6eea0edda160 |
| curriculum/nodes-01.csv | ef484b9e63c20ba872b70686226ec64d7a78cdb2 |
| curriculum/edges-01.csv | 6fdaab5bf4bffa77b0e42ed8049464a8a75f5832 |
| curriculum/nodes-02.csv | a5fdcded0d6c53351befdc376b4cb8eacc9ec83f |
| curriculum/edges-02.csv | 33daebee6b59c32072fba27f724547b72e92a971 |
| reviews/02-B-g5-item-map.csv | a4b6c733fb4f392c60c60aff918c4cf7fc8b513f |
| sources/sources.csv | 00289a00dacffcfa0e041b011dc9657e986e0f6e |

## 3. 构建产物

构建命令：

python tools/build_02B_static.py --root . --out finished-lessons/02-B

构建环境：
- Python 3.13.5
- mistune 3.2.1
- ReportLab 4.4.9
- CairoSVG 2.8.2
- BeautifulSoup4 4.14.3
- pypdf 5.9.0

已生成：
- index.html：教材静态网页
- assessment.html：正式练习网页
- self-check.html：六张自检卡网页
- styles.css：响应式与打印样式
- 02-B-textbook.pdf：9页
- 02-B-assessment.pdf：3页
- 02-B-self-check-cards.pdf：2页
- 02-B-complete-study-material.pdf：14页
- 02-B-网页学习包.zip：完整学生包
- data/graph.json及节点/边CSV快照
- data/source-registry.csv：34条图谱来源元数据
- 原始教材、练习、卡片JSON及SVG副本

文件SHA-256及输入Blob SHA见 finished-lessons/02-B/BUILD-MANIFEST.json 和 BUILD-HASHES.txt。

## 4. 本地构建与静态校验结果

| 检查项 | 实际结果 |
|---|---|
| 图谱节点 | 27 |
| 图谱关系边 | 45 |
| requires边 | 37 |
| 图谱缺失端点 | 0 |
| requires环 | 0 |
| 图谱来源登记 | 34条，全部source_id可解析 |
| 教材节点锚点 | 3/3存在 |
| 正式练习题目锚点 | 3/3存在 |
| 自检卡 | 6张 |
| HTML本地链接 | 全部通过 |
| 图片替代文本 | 存在 |
| PDF文本提取 | 4份PDF所有页面均可提取非空文本 |
| PDF替代字符 | 0个U+FFFD |
| ZIP CRC | 通过 |
| 学生卡答案引用 | 6张卡的answer_ref均为null |
| 学生卡评分密钥引用 | 6张卡的rubric_ref均为null |
| 教师答案文件 | 0个进入学生包 |

原始SVG SHA与G6冻结SHA一致；PDF中的PNG只是由该SVG派生的渲染文件，不替换原始SVG。

## 5. 官方来源链接复核

本课13个直接相关的官方来源链接均已在2026-11-27进行可访问性复核：
- 10个链接可由网页直接打开；
- 3个链接的直接打开受到缓存/重定向限制，但可通过对应官方站点的检索结果定位到同一官方文件；
- 没有将直接抓取失败误判为来源失效。

复核范围包括：
- 国家市场监督管理总局转载的《公司法》及《证券法》页面；
- 中国证监会《上市公司股东会规则》《上市公司治理准则》及法规元数据页面；
- 深交所主板、创业板规范运作规则及会议通知样本；
- 北交所股票上市规则及会议通知样本；
- 上交所网络投票入口及公告/章程样本。

G2来源核验截止日期仍为2026-11-26；本次复核只确认链接可定位，不改变G2法律主张及适用范围。

## 6. 学生/教师隔离与版权边界

- 学生包不含教师参考答案、评分密钥、私有rubric或教师仓库文件。
- 学生卡片仅保留题面、提示、自检标准及常见错误；没有标准答案。
- 静态网页不能技术性强制执行“独立作答提交后才释放反馈”；自检标准默认折叠，正式反馈门控仍需由学习平台实现和测试。
- 官方法律、监管规则、交易所文件和公司公告只提供链接及来源元数据；没有把第三方PDF或整篇网页复制进学生包。
- 原始来源登记的license字段仍为“未确定”。因此本包只作为Private学生版构建候选；任何公开分发前必须完成逐项许可核查或确认仅链接使用的适用条件。

## 7. GitHub Actions状态

最近一次 Validate curriculum graph workflow run：
- Run ID：45942938996
- Job：structure
- 状态：completed / failure
- 返回的step列表：null
- logs_url：null
- 无可读取的执行日志，无法确认失败根因。

因此：
- **不宣称GitHub Actions通过。**
- 本次构建由本地可复现脚本执行，并通过本报告第4节列出的独立静态校验。
- CI状态仍为待恢复/待重跑；不得用本地校验冒充GitHub Actions结果。

## 8. G7结论与发布限制

**结论：02-B的G7静态构建候选已生成，本地构建、图谱、HTML锚点、PDF文本及学生答案隔离校验通过。**

当前状态不是 G7-released，原因如下：
1. GitHub Actions失败且无可用日志，CI仍待重跑或排查；
2. 来源许可字段未确定，公开分发前须完成许可审计；
3. 尚未执行真实学员试学、真实设备/读屏器测试和实际平台反馈门控测试；
4. 项目负责人尚未在本次G7构建结果后批准合并或发布。

PR #82与教师PR #4继续保持Draft/Open/未合并；两个仓库继续Private；不创建公开release、不部署公网、不更新finished-lessons/README.md的正式发布索引。

## 9. 下一步

- 项目负责人审阅本报告与构建附件。
- 决定是否先重跑/修复GitHub Actions。
- 若计划公开发布，先完成34条图谱来源中涉及本课的许可状态审计；本课13个直接来源只链接、不复制。
- 经负责人明确批准后，再合并学生PR；教师PR继续按私有权限单独处理。
- 只有在正式发布动作完成后，才记录 G7-released。


## 10. 构建脚本、二进制交付与CI复核补充

- 仓库内已提交构建器：tools/build_02B_static.py（Blob SHA：22a25a69a83494b01cec5163f7668c0d5472219d）。
- 依赖锁定文件：tools/requirements-g7.txt（Blob SHA：3f67346b0ef7c80baa86a3d8081d6d18eb678a0f）。
- finished-lessons/02-B当前提交README、Changelog、BUILD-MANIFEST和BUILD-HASHES；HTML/PDF/ZIP构建产物作为本次对话交付附件提供，尚未作为二进制文件提交到GitHub，也未创建GitHub Release。
- README已说明如何在仓库根目录重建静态包。构建器生成完整HTML/PDF/ZIP及图谱快照；提交候选仍保持Private。

**最新CI复核：** 在后续G7记录提交后，GitHub Actions再次触发：
- Run ID：45946881479（run number 748）。
- Job：structure，结论仍为completed/failure。
- steps字段为null，job logs端点返回BlobNotFound，未获得可读执行日志。
- 该结果不能证明脚本或图谱校验本身失败，也不能判定为runner故障；根因未明。
- 本地构建和静态检查通过不等于GitHub Actions通过。CI仍列为待排查项。
