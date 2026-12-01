# 02-B G7私有发布记录

- 日期：2026-12-01
- 课程：02-B《股东能做什么：权利、义务与治理基础》
- 版本：v1.0.0
- 法律与来源核对截止：2026-11-26
- 发布范围：**Private仓库内的学生版材料；不公开仓库、不公开部署。**

## 负责人批准与内容门禁

课程负责人于2026-12-01明确指示“发布，并做完收尾工作”，授权完成学生PR #82及项目流程调整PR #83的合并和私有发布。

G6独立定向复审结论维持：
- 98/100
- Critical=0
- Major=0
- Minor=2
- 报告：`reviews/02-B-g6-targeted-rereview-20261127.md`
- 冻结学生内容Blob：
  - 教材：`f40ee9fad00179e2c0ab3461992c04e4123737e9`
  - 练习：`eb4f68d1e9525353fa3db271c19fb898a2cbb307`
  - 自检卡：`2a3aa96d63b18b9633864eeae3e4041d3cf80a02`
  - SVG：`2267546d4a349f3322cee77e21db6eea0edda160`

## 学生交付包

G7本地构建日期：2026-11-27。构建产物及SHA如下：
- 网页学习包ZIP：`c1a15e01f359b6a4330dbfaa5dd6291c4f09df4508d283fe12a6f99abbfa719c`
- 完整PDF：`946e1e01799f542d0d85ff55ed99c2b69641e765b06e87845c16efe4f1373594`
- 教材PDF：`b4f24de41af3e6c1518d13d4bcef90ff4c400aec119ad45a0af8f09cbbf7dbb4`
- 练习PDF：`666218215a9510b1e98dbe63603c455e9232ffbe133e1d10269bc2bd1f0211fa`
- 自检卡PDF：`d48ce69e4bcf5e494564325b61ff62119a7e3bbdf7993266fecd9a76d499bc02`
- 构建清单：`finished-lessons/02-B/BUILD-MANIFEST.json`

本次对话已提供上述ZIP和PDF下载附件。**2026-12-01已完成GitHub Release `02-B-v1.0.0`及tag创建。** 五项二进制资产均已上传，GitHub返回的SHA-256与本记录和构建清单一致。Release地址：https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/releases/tag/02-B-v1.0.0 。ZIP资产在GitHub上使用ASCII文件名`02-B-web-study-package.zip`（显示标签：Web study package），文件内容哈希与原始`02-B-网页学习包.zip`一致。

## 版权与发布范围

- 学生包包含课程正文、项目SVG及其PDF用派生PNG、练习、自检卡、图谱快照、来源元数据与官方来源URL。
- 未将第三方法规PDF、交易所规则PDF或来源网页全文复制进学生包。
- `sources/sources.csv`中来源license字段仍为“未确定”。基于当前包仅包含来源链接与必要的来源元数据，本次授权范围严格限定为Private仓库和本项目对话中的私有交付。
- 不公开仓库、不启用公网部署、不对外发布下载链接。公开分发前须逐项完成来源许可核查，并重新确认素材使用范围。

## 学生与教师资料隔离

- 学生PR #82只合并学生教材、练习、自检卡、图谱、来源与审查记录及构建器。
- 教师参考答案、rubric、评分密钥和回归样例继续位于独立Private仓库 `qiangzhuangmeili-ui/a-share-learning-instructor-vault`。
- 教师PR #4仍为Draft/Open，尚未独立复审；本次不合并、不公开，也不复制任何教师文件到学生仓库。

## 项目流程调整

- PR #83合并后，项目流程明确取消GitHub Actions/CI、单元测试、集成测试及其他GitHub自动化程序测试。
- 这些项目不配置、不运行、不重跑，也不作为G6/G7门槛。
- 静态教材产物的人工交付核对保留；不得把人工核对描述为程序测试通过。

## Release最终状态

- GitHub Release：`02-B-v1.0.0`，已发布；tag指向合并提交`106bc3efc57dc91a65073c82cc355673db1157c0`。
- 五项资产全部上传，SHA-256与G7构建清单一致；Issue #84在完成核验后关闭。
- 来源license字段仍未确定；公开发布被禁止，直至完成许可审计。
- 真人学员试学、真实计时、评分者一致性研究、移动真机及读屏器测试尚未开展；按项目规则列为后续真实使用/平台专项，不反向阻断本次内容通过。
