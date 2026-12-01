# 02-C G6 Minor定向修订与复核记录

- 日期：2026-12-01
- 课程：02-C《公司赚了钱，为什么不一定分红》
- 主PR：[a-share-learning-textbook#86](https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/86)
- 分支：`lesson/02-C`
- G6独立审稿报告：`reviews/02-C-g6-independent-review.md`
- G6基准提交：`f4d42925357b859c457a9cb926b320ea03b011de`
- G6结论：**92/100；Critical=0；Major=0；Minor=7；`G6-content-pass`**。
- 本记录只处理七项Minor及其直接关联文件；不重开五维全文审稿，不改变G6基准评分。

## 学生主仓库Minor处理

| 编号 | 修改文件 | 处理结果 | 定向复核 |
|---|---|---|---|
| M-01 | `figures/unit-02/02-C-profit-cash-dividend.svg` | 右侧虚线改道绕开公式子框；“资金状况参考”标签移至框外；左侧标签上移；底部箭头与结果框留出间距 | 1400×1180静态PNG渲染并人工目视核对；右侧连接箭头改为向下进入现金安排框，未见原有重叠或触边 |
| M-02 | `lessons/unit-02/02-C.md`、`assessment/unit-02/02-C.md` | K-02-C-03补入节内引导练习；教材§七说明读后练习与正式练习的区别并增加跳转；正式练习文件增加返回教材链接并明确Q题用途 | 核对三节点练习结构、相对链接路径、正式练习15分钟仍计入60分钟课程 |
| M-03 | `curriculum/nodes-02.csv` | K-02-C-01目标统一为“期末现金及现金等价物余额”，并提示与资产负债表“货币资金”的口径区别 | CSV行与教材、图示、正式练习术语一致 |
| M-04 | `sources/sources.csv` | 保留财政部原URL；已直接打开官方页面，确认页面标题为财会〔2014〕7号2014版CAS30，正文条款与来源定位匹配。财政部2026版已由既有`SRC-MOF-04`单独登记，按其分批施行安排适用 | 官方页面可读取；该URL虽沿用旧目录路径，但不是2006版旧文本。详见本记录“来源核验” |
| M-07 | `lessons/unit-02/02-C.md`、`reviews/02-C-g5-public-review-brief.md` | 为“摊销、减值、库存股、其他风险警示（ST）”增加极简说明；将7/30天复习明确标为项目建议节奏；修复审稿任务单的Markdown反引号与括号 | 逐项检查术语首次出现处及任务单第12—15项格式 |

## 私有教师仓库Minor处理

教师答案和评分密钥仅在Private教师仓库处理，没有复制到主仓库。

| 编号 | 私有文件 | 处理结果 |
|---|---|---|
| M-05 | `rubrics/02-C.md`、`tests/02-C-rubric-regression.json` | rubric升级至v0.1.1；节点掌握阈值改为整数；Q3-C3改成三个明确的0/1分条件，消除半分插值歧义 |
| M-06 | 学生正式练习、私有rubric与回归样例 | Q3第4问明确提示法定执行期限；教师回归样例按新评分合同重新逐项核对并更新分项、题分及组合profile |

私有教师侧文件SHA：
- `rubrics/02-C.md`：`8357707e80ed03cd2735098aaeb3cea2074dcead`
- `tests/02-C-rubric-regression.json`：`c69d41459214fb891e8f0f2e907e665dad84ca28`
- 私有跟进记录：`reviews/02-C-g6-minor-followup.md`
- Private PR：[#5](https://github.com/qiangzhuangmeili-ui/a-share-learning-instructor-vault/pull/5)

## 来源核验：SRC-MOF-03

财政部会计司官方页面已打开，页面标题为《企业会计准则第30号——财务报表列报（财会〔2014〕7号）》，正文第23条列示“货币资金”，第27条列示“未分配利润”，第45条载明2014年7月1日起施行。页面发布日期为2014年2月17日。原URL路径中的`200806`属于旧目录路径，不代表页面正文是2006版准则。

财政部2026年修订版另见`SRC-MOF-04`，其施行安排为：特定境外上市企业自2027年起、其他境内上市企业自2029年起、非上市企业自2030年起执行，并允许提前执行。不能把2026版提前写成2026年12月所有A股公司均已适用。

## 本轮更新后的学生文件SHA

| 文件 | G5冻结SHA | Minor修订后SHA |
|---|---|---|
| `lessons/unit-02/02-C.md` | `c86c1c51079d3e62f9ab0b68b07cfef81252abb8` | `68b53cd6b292d758c1aa7661509dd22a24f84688` |
| `figures/unit-02/02-C-profit-cash-dividend.svg` | `9bcfa4f1d2255e549a3e4541d9f5213ecc1fd192` | `0bb1ba4b3f9f513099ae018e413bb4973cdefe73` |
| `assessment/unit-02/02-C.md` | `d59228a3b8d33551310141064d97ce5c53eec380` | `1b76ef468f6d76b9792264dcf46757b81526c554` |
| `curriculum/nodes-02.csv` | `3ae9e4d416169bf9bc19f0369f70d6cafd2494a2` | `c404c1a983edd931acb5450913955d261566c5d9` |
| `sources/sources.csv` | `74cb6aed82a9eb4916028997e49c153f4b725c43` | `3d99704560823b3cf70382a085c8bea9536a0e66` |
| `reviews/02-C-g5-public-review-brief.md` | `76ea6e73ecea6ff44bc4d61e1ba8d18bb3e9a976` | `06ef3acbb83415730d56a0d646d50b525e50b341` |

学生卡片JSON未改动，SHA仍为`e4c158d8343ea1f47e9ca5fdb2664d66e5607b79`。

## 当前门禁状态

- G0—G5：已完成。
- G6：**`G6-content-pass`，92/100，Critical=0，Major=0**；Minor以定向diff处理，不重开全文审稿。
- `editor-approved`：等待项目负责人明确确认。
- G7：尚未开始；尚未生成正式HTML/PDF发行包或Release。
- PR #86：保持Open/Draft，不合并。
- 主仓库：按负责人授权临时Public，整本教材完成后由负责人改回Private。
- 教师答案和rubric：继续仅存于独立Private教师仓库。
- 未运行CI、GitHub Actions或自动化程序测试；未合并PR、未发布Release。
