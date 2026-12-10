# 02-D G6-R1作者整改交接单

- 日期：2026-12-10
- 仓库/分支：`qiangzhuangmeili-ui/a-share-learning-textbook` / `lesson/02-D`
- 主PR：[#88](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/88)（Open / Draft，base=main）
- 初次G6审查：`reviews/02-D-g6-independent-review.md`，82/100，Critical=0，Major=3，Minor=5；结论仍为`G6-not-passed`。
- 本单记录作者G6-R1整改，不是独立复审结论，不得据此标记`G6-content-pass`或`editor-approved`。

## 一、学生侧整改

1. **M-01：练习独立性**
   - Q-02-D-02改用新的初始价/观察价组合，不再复用正文20.00→18.80的引导练习，也不复用正文示范的+12%/-6%结果。
   - Q-02-D-03改为清屿设备收购方案、行业需求预测与同期宽基指数变化的新情境，不再复刻正文已解答的云岚家电案例模板。
   - CARD-02-D-03、CARD-02-D-04、CARD-02-D-06更换数值或情境。
   - Q-02-D-01情境A人物名改为周女士，避免与正文林女士重名。
   - 对于正文练习与卡片仍共享知识技能的情况，保留必要的技能复习，但不复用完整示范答案或相同数值组合。
2. **M-02：公式可读性**
   - 教材中原有23处LaTeX表达式统一改为Unicode数学符号与纯文本表达。
3. **m-01至m-05**
   - 三个节点锚点移至对应章节节首；
   - 第一节点补充上涨/下跌两组引导练习，第三节点增加三栏分类引导思考；
   - 增加正式练习与六张自检卡入口及用途说明；
   - 消除正文“北辰照明”与独立练习重名；
   - 补充复权调整、财政和货币政策、系统性/非系统性风险、风险偏好首次出现处的白话注解及术语表；
   - 图下补齐四项推断限制；
   - 图谱关系状态与工作队列已更新。

## 二、当前冻结学生文件Blob SHA

| 文件 | Blob SHA |
|---|---|
| `lessons/unit-02/02-D.md` | `fd9896af41094a99f689b56361a94e0d6f9537e2` |
| `assessment/unit-02/02-D.md` | `70062883125b45872af973a0ca38395b3c0b5a52` |
| `cards/unit-02/02-D.json` | `226bfe5a5048a5ca16e5341425ec2f2b348e207d` |
| `reviews/02-D-g5-item-map.csv` | `249518c8cf6290e5319bd9f780dd0609f8bdeb7d` |
| `figures/unit-02/02-D-price-change-framework.svg` | `9177653babf399f4fb9c662dd1955401ea90ae9c` |

## 三、相关管理记录

- `reviews/02-D-g3-graph-review.md`：修正第三条关系边状态为approved。
- `docs/WORK_QUEUE.md`：从main当前版本同步，并更新02-D为G6-R1作者整改完成、待独立定向复审。
- `reviews/02-D-g5-item-map.csv`：更新私有评分合同版本状态。
- `reviews/02-D-g5-assessment-contract-summary.md`：更新阶段状态及学生文件SHA。
- 原始G6审查报告保留为历史记录，不覆盖、不改写。

## 四、尚未完成的独立门禁

- 私有教师评分合同及回归样例的整改见Private仓库`reviews/02-D-g6-r1-rubric-handoff.md`。
- 需由未参与本轮整改的独立审稿上下文，按M-01/M-02/M-03执行定向复审。
- 本轮未运行CI、GitHub Actions或程序测试；没有开展真人学员校准、真实设备或读屏器测试。
- 未合并PR #88、未创建Release、未部署。
- 教师答案与评分合同仍只存放在独立Private仓库。

## 五、main基线同步

- 已将PR #88的base切换为`main`。
- 已将main提交`645675bd0e4f2ba7b94a4948b747a5e730a61cf9`合入`lesson/02-D`，同步提交为`93f4e07ea00cfc8b97086192b0aeda0c070e05e6`；该合并提交以main为第一父提交，并保留原02-D工作分支为第二父提交。
- 同步时以main当前版本为底，保留02-D新增节点、关系、来源记录和课程文件；工作队列从main版本更新，避免回退02-C最新状态。
- 当前PR仍为Open / Draft，未合并。GitHub比较结果显示分支相对main无behind提交；本次不代表G6通过或G7发布批准。
