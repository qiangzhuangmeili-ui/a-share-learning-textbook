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
- 学生显示层未暴露卡片ID、知识节点ID或来源ID；未发现教师答案、评分密钥或私有教师库内容。
- ZIP包含5个条目：4个HTML页面与1个SVG资产；ZIP头和中央目录结束签名已检查，生成时计算每个条目的CRC32。
- 本轮未执行浏览器真机、打印机或读屏器实测；结论限于源文件、生成HTML/ZIP结构与文本/链接/锚点静态检查。

## 4. PDF实际构建与检查

PDF使用ReportLab Platypus和`STSong-Light`（UnicodeCIDFont）生成，执行环境为本次ChatGPT受控Python工具环境；不是GitHub Actions运行。

| 文件 | 页数 | 字节 | SHA-256 |
|---|---:|---:|---|
| `01-F-教材.pdf` | 5 | 17644 | `65e3c4a41cdb8737ac794bc661e4ebebb788b3b11b10a6bb7189dc0fe76a503f` |
| `01-F-课后练习.pdf` | 2 | 7014 | `6fa732f43871886ec3679a5e12994dbbc7e6590c762ac415f551c97eaeab4aba` |
| `01-F-自检卡.pdf` | 2 | 6809 | `6df8a3bb46d080aebc55b5b3e21e40fab5271fac3c42c634bba28c391fc7f59f` |
| `01-F-完整学习材料.pdf` | 10 | 53508 | `e447f9debbd9557ff349d455d9f39d01dea9193635aceb714f8ac352cf0cca23` |

- 已使用PDF文本提取检查四个PDF，确认教材、练习和自检卡内容可提取。
- 答案隔离关键词扫描命中仅来自“本PDF不含答案或评分密钥”等明确免责声明；逐项检查命中上下文，没有发现答案、标准作答或评分rubric内容。
- PDF中使用与原SVG语义一致的简化矢量重绘；HTML网页包使用原始SVG。
- PDF二进制未上传到GitHub，遵循仓库既有01-D做法，作为本次会话附件提供；GitHub内的`pdf-build-manifest.json`记录页数、大小和SHA-256。

## 5. GitHub Actions与执行环境

最新Actions运行 [#40874299326](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/actions/runs/40874299326) 以failure结束，当前Job返回`steps=null`；此前运行 [#40867763628](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/actions/runs/40867763628) 的Job显示`runner_id=0`、`runner_name=""`、`steps=[]`。这些记录不足以证明校验脚本实际执行，因此CI仍记为`CI-not-executed`，不宣称GitHub Actions通过。本次HTML/ZIP与PDF候选成品在受控工具环境中独立生成并进行静态/文本检查，构建脚本和哈希清单已提交。

## 6. 版权与发布范围

- 仓库保持Private；未创建正式Release。
- 7条题卡/节点来源记录的许可字段仍为“未确定”。本候选版仅按个人学习材料准备，不能据此授权公开转载或再分发。
- 学生版不包含教师答案、评分密钥或个人学习数据。
- `finished-lessons/README.md`暂未增加正式发布链接，等待负责人验收候选成品后再归档。

## 7. 结论

**G7构建候选版已生成，静态构建验收通过；G7最终发布尚未通过。** 候选版包含HTML与离线网页ZIP；四份PDF已生成并检查，PDF二进制作为本次会话附件提供。