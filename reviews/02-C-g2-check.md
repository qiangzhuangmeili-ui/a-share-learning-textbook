# 02-C G2证据核查交付自检｜2026-12-01

- 课程：02-C《公司赚了钱，为什么不一定分红》
- 仓库/分支：qiangzhuangmeili-ui/a-share-learning-textbook / lesson/02-C
- Issue/PR：#85 / #86
- 阶段结论：G2-pass-with-scope-restrictions

## 1. 文件交付
- `sources/claim-ledgers/02-C.csv`：35条主张记录，9列字段。
- `reviews/02-C-source-review.md`：独立事实核查报告。
- `reviews/02-C-g2-check.md`：本自检记录。
- `reviews/02-C-g2-handoff.md`：G2→G3交接。
- `sources/sources.csv`：G2来源状态更新并新增3个来源ID。
- `sources/02-C-g1.md`：更正证监会2025年第5号公告附件1-1修改项目序号。

## 2. 证据核查覆盖
- 会计：CAS30（2014/2026）及CAS31；权责发生制/收付实现制；现金流分类；利润与经营现金流差异；货币资金与未分配利润项目区分。
- 公司法：第210—212条及股份有限公司股东会/董事会职权衔接。
- 证监会：2023年现金分红指引及2025年第5号公告修改后的合并文本。
- 交易所：沪市主板、科创板、深市主板、创业板、北交所分别核对。
- 个案：株冶集团和中粮科工董事会预案及股东会决议原始PDF。
- 时间效力：2026版CAS30施行日期及2025/2026证监会修改文件。

## 3. CSV完整性
- Claim ledger header与docs/SOURCE_POLICY.md一致。
- 每条claim恰有9列。
- 所有source_id均存在于sources/sources.csv。
- 来源索引每条source记录恰有11列。
- 新增来源ID：SRC-SSE-13、SRC-SSE-14、SRC-CSRC-15，各唯一一次。
- 未修改知识节点ID、正式题号或edges文件。

## 4. 限制与阻断项
- 没有阻断核心知识节点进入G3的缺证据项。
- CAS31第三方数据库失效日期与官方资料冲突，标为qualified-status。
- SSE DOCX附件与BSE规则页未直接解析二进制/网页正文，相关条文依据官方规则页元数据和官方搜索索引文本核对，并保留访问限制。
- 不把30%阈值泛化为A股统一最低分红率。
- 不把80/40/20比例解释为净利润派息率。
- 不把创业板/北交所孰低口径泛化到所有板块。
- 未撰写学生教材、练习题、答案或评分rubric。
- 未运行CI、GitHub Actions、单元测试或程序测试；项目已明确不设置该类门槛。
- 未合并PR、未创建Release、未改变仓库Private状态。

## 5. 结论
G2证据核查通过并带范围限制。允许G3教学与图谱设计启动。G3必须依据claim ledger选择学生版所需的最小规则集，并将板块差异留作注释或教师提示，避免超出60分钟初学者课程的认知负荷。
