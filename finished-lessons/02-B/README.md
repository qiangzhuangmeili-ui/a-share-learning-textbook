# 02-B｜股东能做什么：权利、义务与治理基础

**版本：** v1.0.0（G7静态构建候选）  
**状态：** 2026-12-01已完成私有发布（GitHub Release `02-B-v1.0.0`）；仓库保持Private，不公开部署。学生PR #82与流程调整PR #83已合并至main。  
**构建日期：** 2026-11-27  
**法规与来源核对截止：** 2026-11-26

## 学习入口
- 构建后生成 index.html（教材）、assessment.html（课后练习）、self-check.html（六张自检卡）。
- 生成 02-B-textbook.pdf、02-B-assessment.pdf、02-B-self-check-cards.pdf、02-B-complete-study-material.pdf。
- 完整学生包为 02-B-网页学习包.zip。
- HTML/PDF/ZIP二进制构建产物已上传至[私有GitHub Release `02-B-v1.0.0`](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/releases/tag/02-B-v1.0.0)。ZIP资产文件名为`02-B-web-study-package.zip`（显示标签：Web study package），其SHA-256与原始中文文件名ZIP一致。可按下方命令在仓库内重建。

## 学习安排
- 正文课程建议约60分钟。
- 正式练习建议约15分钟。
- 六张自检卡约22分钟，属于课后补充，不计入60分钟。
- 时间为教学设计估计，尚未经过真实学员计时校准。

## 数据与版本
- 知识图谱快照：27个节点、45条关系边，其中37条 requires 边。
- 关联来源登记：34条（只保留来源元数据和官方链接，不包含内部claim ledger）。
- 原始教材、练习、卡片JSON保存在构建包 source/；SVG原件保存在 assets/。
- 完整构建指纹和输入SHA见 BUILD-MANIFEST.json。
- 构建报告见 reviews/02-B-g7-build-report-20261127.md。

## 学生/教师隔离
- 本包仅包含学生教材、练习和自检卡。
- 不包含教师参考答案、评分密钥或私有rubric。
- 六张卡的 answer_ref 与 rubric_ref 均为空。
- 静态HTML无法强制实现“提交后才释放反馈”；自检标准默认折叠，真实提交与反馈门控仍需学习平台实现和测试。

## 来源与版权边界
- 课程正文与SVG为项目教材内容；SVG在构建时保持原件不变。
- 官方法规、交易所规则、公告和服务入口仅提供超链接及来源元数据，不将第三方文件复制进本包。
- 来源登记中的授权/许可状态尚未逐项取得明确授权结论；本候选包保持Private。任何公开分发前，须完成逐项许可核查或确认仅链接使用的适用条件。

## 本地重建
```bash
python -m pip install -r tools/requirements-g7.txt
python tools/build_02B_static.py --root . --out finished-lessons/02-B
```

## G7工作方式
- 本项目不配置、不运行GitHub Actions/CI、单元测试、集成测试或其他GitHub自动化程序测试。
- G7由本地构建生成静态产物，并人工核对页面可读性、图片、链接/锚点、图谱快照、学生/教师隔离、版权与发布授权。
- 人工交付核对不表述为CI或程序测试通过。

## G7状态
本目录为02-B v1.0.0私有发布记录。学生PR #82经负责人于2026-12-01明确批准合并；项目仓库继续保持Private。教师PR #4仍留在独立Private教师仓库，不合并进学生仓库。由于来源license字段仍为“未确定”，本次仅限私有分发；任何公开分发前须另行完成许可审计。HTML/PDF/ZIP二进制已上传至私有GitHub Release `02-B-v1.0.0`；五项资产SHA-256均与G7构建清单一致。
