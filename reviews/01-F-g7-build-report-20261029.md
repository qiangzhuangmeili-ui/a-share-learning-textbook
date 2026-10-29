# 01-F《一级市场与二级市场》｜G7正式构建候选报告

- 日期：2026-10-29
- 候选分支：`build/01-F-g7-candidate-20261029`
- 基线提交：`6984dbd011cf6796c3cb221844bea21254583dba`
- 构建清单：[manifest.json](../build-candidates/01-F-g7-20261029/manifest.json)
- PDF清单：[pdf-build-manifest.json](../build-candidates/01-F-g7-20261029/pdf-build-manifest.json)
- 状态：**候选构建已生成并完成静态输出验收；尚未标记G7-released。**

## 1. 前置门禁

- G6独立定向复审：94/100，Critical=0、Major=0、Minor=1，满足`G6-content-pass`。
- G3证据：主PR [#72](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/72) 已由仓库负责人 `qiangzhuangmeili-ui` 于 `2026-10-29T11:50:40Z` 合并至 `main`，合并内容包含 `blueprints/01-F-g3.md`。未找到单独的G3签收评论。本轮依据负责人合并行为及其后明确要求开始G7构建，按负责人已采纳蓝图继续准备候选版；此证据边界如实保留。
- 本PR只提交构建候选成品与日志，不等于最终发布批准、公开授权或正式Release。

## 2. 输入冻结指纹

| 输入 | Git blob SHA |
|---|---|
| `lessons/unit-01/01-F.md` | `b06f9e63aa4858e57bdd0756182b98b2b5308e55` |
| `assessment/unit-01/01-F.md` | `8612a8442e5f12b431c28d09dea20429e4d4d021` |
| `cards/unit-01/01-F.json` | `a6f9ea37414f6a056bbd67d891be78c783dd6367` |
| `lessons/unit-01/assets/01-F-market-flows.svg` | `0ee7a45b118415510641eb3bb7fa519580be0981` |

## 3. 网页构建与静态验收

- 已生成：学习包首页、教材HTML、课后练习HTML、六张自检卡HTML、原始SVG资产及离线网页ZIP。
- 输出端检查：教材K/Q锚点存在；练习三个正式题号和迁移任务锚点存在；图示相对路径指向包内SVG；六张自检卡全部生成。
- 对自检卡HTML剥离style/script和标签后检查可见文本：未暴露卡片ID、知识节点ID或来源ID；未发现教师答案、评分密钥或私有教师库内容。教材锚点出现在链接目标属性中，属于正常导航，不作为可见泄漏。
- ZIP包含5个条目：4个HTML页面与1个SVG资产；ZIP头和中央目录结束签名已检查，生成时计算每个条目的CRC32。
- 本轮未执行浏览器真机、打印机或读屏器实测；结论限于源文件、生成HTML/ZIP结构与文本/链接/锚点静态检查。

## 4. PDF实际构建与检查

PDF使用ReportLab Platypus和`STSong-Light`（UnicodeCIDFont）生成，执行环境为本次ChatGPT受控Python工具环境；不是GitHub Actions运行。

| 文件 | 页数 | 字节 | SHA-256 |
|---|---:|---:|---|
| `01-F-教材.pdf` | 5 | 18568 | `753cde1f1bb1fbe8f396de3a002139724dda7b31dcdd9c0d559ff07644476a7f` |
| `01-F-课后练习.pdf` | 2 | 6981 | `cdeae5aec6e8ab4a4682acfe75b845cbc790c42ba64f4d57ab5958cda0d83003` |
| `01-F-自检卡.pdf` | 2 | 6743 | `d6bbe9b4bc303295ca1b996e53a0e185517aeced52456de1ac539ab919f4e6b1` |
| `01-F-完整学习材料.pdf` | 10 | 29340 | `977fcf59e4e325943ad16fb9d16eb6a5ff0d1ea3fe58a57875b0625c5a5823f9` |

- 已使用PDF文本提取检查四个PDF，确认教材、练习和自检卡内容可提取。
- 答案隔离检查以答案/评分标题、内部字段和文本提取为依据；仅出现“学生版不含答案或评分密钥”等免责声明，不视为泄漏。四份PDF均未检出教师答案标题、`answer_ref`、`rubric_ref`或教师评分字段。
- 首轮视觉复核发现列表符号字体缺字、二级市场箭头方向含混、参考资料URL过长且编号重置。已修正为ASCII列表符号、保留原始编号、可点击的官方链接标签，并校正初始登记及卖方到买方的箭头；教材PDF第1、3、4、5页已重新渲染检查。
- 已启用ReportLab invariant模式；相同输入连续构建两次，四份PDF的SHA-256完全一致。教材PDF包含6个可点击的参考资料链接。
- PDF二进制未上传到GitHub，遵循仓库既有01-D做法，作为本次会话附件提供；PDF构建清单记录输入Git blob SHA、页数、字节数及SHA-256。另生成6项PDF便捷ZIP并通过CRC测试；ZIP仅为会话附件，不提交到GitHub。

## 5. GitHub Actions与执行环境

候选构建代码提交 `f95742c53777c5765bb54f5c90c3a13640680385` 对应的 [Actions run #40879707033](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/actions/runs/40879707033) 以failure结束；Job API显示`runner_id=0`、`runner_name=""`、`steps=[]`，因此状态仍为`CI-not-executed`，不能把failure归因于校验脚本。为避免跳过该门禁，已在受控本地Python环境中运行与GitHub主分支blob完全一致的` scripts/validate_curriculum.py`及图谱CSV输入，实际输出为`OK: 21 nodes; 35 typed edges; prerequisite graph acyclic`。这属于本地验证通过，不是GitHub Actions通过。本次HTML/网页ZIP与PDF候选成品另行完成静态、文本和PDF渲染检查。

## 6. 版权与发布范围

- 仓库保持Private；未创建正式Release。
- 7条题卡/节点来源记录的许可字段仍为“未确定”。本候选版仅按个人学习材料准备，不能据此授权公开转载或再分发。
- 学生版不包含教师答案、评分密钥或个人学习数据。
- `finished-lessons/README.md`暂未增加正式发布链接，等待负责人验收候选成品后再归档。

## 7. 结论

**G7构建候选版已生成；网页/ZIP静态检查与本地课程图谱验证通过，四份PDF已构建并通过结构、文本、答案隔离及渲染复核。GitHub Actions仍为`CI-not-executed`（无runner/steps），G7最终发布尚未通过。** 候选版包含HTML与离线网页ZIP；四份PDF及PDF便捷ZIP作为本次会话附件提供。