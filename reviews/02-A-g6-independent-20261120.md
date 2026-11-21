# 02-A《股票代表什么：从持有股票到股东身份》｜G6独立内容审查报告

- 审查日期：2026-11-20
- 审查性质：`independent-AI-review`（独立AI内容审读；未参与本课G0—G5撰稿与精修；不是持证金融/法律专家意见，也不冒充真人审稿或真实学员试学）
- 仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`
- 分支：`lesson/02-A`
- 关联Issue / PR：Issue #77 / PR #79（Open / Draft；前置G0—G4 PR #78已合并）
- 审查基线提交：`7f8dccaa66f6a4e6748c85dbf9d0df87f4338d7a`
- 结论：**满足 `G6-content-pass` 内容质量条件（96/100，Critical=0，Major=0，Minor=4）；按 `docs/G6_ACCEPTANCE_SCOPE.md` 停止本轮常规内容重审。** 本结论不等同于 `editor-approved`（项目负责人采纳）、`rubric-independently-reviewed`（G5独立盲法重评分签收）或 `G7-released`（静态发布）。

---

## 1. 评分与门禁结论

依据 `docs/G6_ACCEPTANCE_SCOPE.md` 五维权重（20/30/20/20/10）执行独立审查：

| G6评分项 | 满分 | 得分 | 独立审查依据 |
|---|---:|---:|---|
| 金融知识准确性与来源 | 20 | 19 | 现行2023年修订《中华人民共和国公司法》（2024-07-01施行）及中国结算发〔2025〕36号《证券登记规则》核心条文、适用边界和反例限定严谨；全部教学数值演算复算无误。扣1分：参考资料编号与正文引用有轻微未对齐（m1），`curriculum/nodes-02.csv` 仍保留未作正式依据的候选来源 `SRC-SZSE-02`（m2）。 |
| 教学结构与知识完整性 | 30 | 29 | 问题导入→学习目标→01-C非强制先修回顾→青禾食品贯穿三节点→图示汇总→五步完整示范→三组引导练习→启明材料独立应用→误区→回顾→术语表，递进清晰、范围克制（未越界展开02-B治理与分红程序）。扣1分：第182行有一处轻微编辑核查口吻（m3）。 |
| 中文可读性与零基础适配 | 20 | 19 | 逐段精读全篇346行，文体分层符合 `docs/CONTENT_STANDARD.md`（概念定义规范书面语、案例自然适度口语化），术语即用即解，中国内地A股法域视角一致，未检出编辑/机器标签泄露。扣1分对应第182行措辞可进一步自然化（m3）。 |
| 练习、验收及知识图谱 | 20 | 20 | 三个稳定节点、三道新情境正式题（澄远食品/新锐材料/远川设备）、6张自检卡与正文锚点逐项对齐；图谱24节点/39边/32条 `requires` 边无环无断链；学生侧0答案泄露；同步核验隔离Private教师库v4.1评分合同与19案/6 profile回归数据内部一致（0误差）。 |
| 静态图示、资料与版权 | 10 | 9 | 原创SVG矢量图XML合法，具 `title`/`desc`、正文 `alt` 及纯文字核心逻辑替代说明，无外部图片嵌入；引用以官方链接和原创讲解为主。扣1分：SVG三条箭头标签坐标与路径存在轻微视觉重叠风险（m4，待G7浏览器渲染确认）。 |
| **合计** | **100** | **96** | **达到≥90分门槛，且 Critical=0、Major=0。** |

- Critical：0
- Major：0
- Minor：4（非阻断待办，按停止规则不因此重启全篇G6重审）

---

## 2. 冻结审查对象与版本指纹

| 文件 | Blob SHA | 核验状态 |
|---|---|---|
| `lessons/unit-02/02-A.md` | `ef507d30f225945b514dc3916b0dcfb74fa0074a` | 已逐段精读与核验 |
| `assessment/unit-02/02-A.md` | `eadf0d9fbd395f25754a86c5802b3918f597de5f` | 已逐题核验 |
| `cards/unit-02/02-A.json` | `144e0215d8c0da4319e299cc4782226c154f997d` | 已逐卡核验 |
| `figures/unit-02/02-A-equity-relations.svg` | `a6d7c2a2f86628ef23de2722714435982bbb8a0e` | 已做XML及源码静态语义核验 |
| `curriculum/nodes-02.csv` | `8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23` | 已做图谱与锚点核验 |
| `curriculum/edges-02.csv` | `d22194dc5cf34482940a02e8cd865e7c48470f4a` | 已做环检测与端点核验 |
| `reviews/02-A-g5-item-map.csv` | `aacf75abb3623779e258914fe22b198078f4c91d` | 已做映射核验 |

Private 教师库受控核验（不复制任何教师答案或评分细节至本仓库）：
- `qiangzhuangmeili-ui/a-share-learning-instructor-vault` 头提交：`4e0861457c8b5a9a9560ae7e66e21347e587518a`
- `rubrics/02-A.md`（v4.1）：Blob SHA `b944414c7a27824dfd903c4e9d3428d7f9d6cb9c`
- `tests/02-A-rubric-regression.json`：Blob SHA `2f7e5d2466989daa6511fb7c0b8c3aa7ca12f881`

---

## 3. Minor问题（非阻断编辑待办）

### m1｜末尾参考资料编号与正文引用角标轻微不对齐

- **位置**：`lessons/unit-02/02-A.md` 第341—343行及正文内文角标。
- **现象**：末尾「参考法律与官方资料」列出 1、2、3 三条来源，正文使用了 `[1]`（10处）和 `[2]`（3处），未出现 `[3]`；此外第341行参考条文列出了《公司法》第205条，但正文未提及第205条（该条仅在G2证据台账 `CL-02-A-01-015` 后台支撑债券受托管理人概念）。
- **建议**：可将第3条明确标为“延伸时间效力说明”或在正文法律核查说明处补注 `[3]`，并从学生版第341行条文列表中移除正文未直接引用的“205条”（保留在编辑台账即可）。修改后仅需 diff 复核。

### m2｜`curriculum/nodes-02.csv` 保留候选投教来源 `SRC-SZSE-02` 且状态为 `planned`

- **位置**：`curriculum/nodes-02.csv` 第2—3行（`K-02-A-01`、`K-02-A-02` 的 `source_ids` 字段）及 `status` 字段。
- **现象**：`K-02-A-01` 与 `K-02-A-02` 的 `source_ids` 仍包含 `SRC-SZSE-02`（2019年深交所投教材料，网页直连超时，且 `sources/sources.csv` 已注明其中“票面价值代表持股比例”说法不作为本教材主张）。正文 `reviews/02-A-g4-source-map.csv` 与 `cards/unit-02/02-A.json` 均已正确仅依赖现行法律及官方登记规则。
- **建议**：在 G7 发布前清理 `nodes-02.csv` 中未作为正式依据的 `SRC-SZSE-02`，并按发布流程同步更新 `nodes-02.csv` 与 `edges-02.csv` 的 `status`。

### m3｜正文一处存在轻微“编辑核查报告”口吻

- **位置**：`lessons/unit-02/02-A.md` 第182行。
- **原文**：“现有核查没有找到把二级市场受让人支付给卖方的成交金额规定为股东法定责任上限的条文。”
- **建议**：可润色为“现行《公司法》将股东责任界定为‘以其认购的股份为限’，并未将二级市场买入股票支付给卖方的成交金额规定为股东法定责任上限。”既保持相同法律边界，又更符合学生教材书面语体。

### m4｜SVG 箭头文字标签坐标存在与连线视觉重叠风险

- **位置**：`figures/unit-02/02-A-equity-relations.svg` 第34—40行。
- **现象**：三条连线（`y=290` 至 `y=354`）与三个文字标签（`y=325`）在垂直中段相交，未设置白色背景遮罩或横向偏移，浏览器渲染时线条可能穿过文字。
- **建议**：在 G7 静态渲染检查时验证实际显示效果，必要时为三个标签增加浅色/白色背景底框或微调坐标。

### 3.1 Minor 修订 diff 复核记录（2026-11-20｜依停止规则不重开全篇评分）

经用户确认后，已于同日在 `lesson/02-A` 分支完成 m1—m4 四项 Minor 修订，并逐项执行 diff 与自动化复核（未改变任何金融/法律结论、学习目标、正式题目、自检卡或评分合同，维持 `G6-content-pass`）：

| 文件 | 原冻结 Blob SHA | 修订后 Blob SHA | 修订与 diff 复核摘要 |
|---|---|---|---|
| `lessons/unit-02/02-A.md` | `ef507d30f225945b514dc3916b0dcfb74fa0074a` | `b4f03f5d1f8eac21c8baaa6ab6e22c72c9fd24aa` | m1：第208行补注 `[3]`（时间效力规则），第341行移除正文未提及的第205条，内文引用 `[1]`(10)/`[2]`(3)/`[3]`(1)闭环；m3：第182行改为规范教材书面语，法律边界不变。 |
| `curriculum/nodes-02.csv` | `8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23` | `df89f7ee1a9ce81d102cedc99e96936e4fa6743e` | m2：从 `K-02-A-01`、`K-02-A-02` 的 `source_ids` 移除未作正式依据的 `SRC-SZSE-02`；节点 ID、目标、锚点、题号与 `status=planned` 均未变。 |
| `figures/unit-02/02-A-equity-relations.svg` | `a6d7c2a2f86628ef23de2722714435982bbb8a0e` | `07ea9fee964e2cbbc516abcb10b4d92f04f22f63` | m4：为三条箭头文字标签补充白色圆角底框（`rx="6"`），避免连线与文字视觉重叠；XML 解析合法，语义与无障碍元数据不变。 |

> **注**：`assessment/unit-02/02-A.md`、`cards/unit-02/02-A.json`、`reviews/02-A-g5-item-map.csv` 与 Private 教师库文件均未修改。若后续需要同步 `lessons/unit-02/02-A.md` 新 Blob SHA 至 Private 教师库索引或 `reviews/02-A-g5-check.md`，可在 G7 前做元数据对齐。

---

## 4. 已通过的独立核查记录

### 4.1 金融法律事实与数值复算

- **公司法人财产与股东权利边界**：《公司法》第3、4条准确引用，保留“股份有限公司”“认购的股份”“对公司承担责任”及“依法享有”“等权利”限定；明确“持有股份不等于直接共有公司具体资产”为结构性教学解释，未伪装成逐字法条。
- **股份/股票与电子登记边界**：区分股份（第142条）与股票（第147条）及无纸化形式（第149条）；依据中国结算发〔2025〕36号《证券登记规则》第4、5、48条准确区分正式登记记录与网络查询结果，区分登记最小单位与交易申报最小单位，并如实披露PDF未标示具体生效日期。
- **类别股与比例口径**：第116、142—145条引用准确，明确面额股/无面额股并存、面值不是通用比例分母、数量比例不自动等于表决权或利润分配权比例。
- **有限责任与法定例外边界**：准确区分第21条（滥用股东权利损害公司或其他股东利益的赔偿责任）、第23条（滥用法人独立地位和有限责任逃避债务并严重损害债权人利益时的连带责任，并澄清“只有一个股东的公司 ≠ 只买1股”）、第53条及第107条（抽逃出资返还责任及其对股份有限公司的适用，不等于对公司全部债务承担无限责任）；严格排除了“二级市场买入价等于法定责任上限”和“保本/绝对免责”等错误表述。
- **数值复算全部一致**：
  - 正文青禾食品：`2万 ÷ 100万 = 2%`；`2万 × 10 = 20万元`、`2万 × 7 = 14万元`、差额 `6万元`。
  - 正式题 Q-02-A-02 新锐材料：`25,200 ÷ 840,000 = 3%`。
  - 正式题 Q-02-A-03 远川设备：`30,000 ÷ 1,500,000 = 2%`；`30,000 × 12 = 360,000元`、`30,000 × 8 = 240,000元`、差额 `120,000元`。
  - 自检卡 CARD-02-A-04 / CARD-02-A-06 新数字演算亦无误。

### 4.2 图谱、锚点、题卡与泄露扫描

- **图谱检查（`nodes-01.csv` + `nodes-02.csv`，`edges-01.csv` + `edges-02.csv`）**：共 24 个节点、39 条边（含 32 条 `requires` 边）；0 缺失端点，0 依赖环。
- **锚点与相对链接**：`#node-K-02-A-01`、`#node-K-02-A-02`、`#node-K-02-A-03` 均存在于 `lessons/unit-02/02-A.md`；01-C 先修相对链接 `../../finished-lessons/01-C/lessons/unit-01/01-C.md` 及其锚点 `#node-K-01-C-01`、`#node-K-01-C-02` 均真实存在；`Q-02-A-01`、`Q-02-A-02`、`Q-02-A-03` 均存在于 `assessment/unit-02/02-A.md`。
- **卡片结构（`cards/unit-02/02-A.json`）**：6 张卡、估时总计 28 分钟（与声明一致），`answer_ref=null`、`rubric_ref=null`，全部 `retry_link` 锚点及 `source_ids` 均有效。
- **内部标签与答案泄露扫描**：对 `lessons/unit-02/02-A.md`、`assessment/unit-02/02-A.md`、`figures/unit-02/02-A-equity-relations.svg` 扫描 `CL-02-A`、`SRC-*`、`G0-G7`、`PR #`、`Issue #`、`KE-A*`、`instructor-vault` 等敏感词，结果均为 0 命中。
- **跨表映射核验**：`reviews/02-A-g4-source-map.csv`（28行）与 `reviews/02-A-g5-item-map.csv`（3行）引用的全部 `claim_id` 和 `source_id` 均存在于 `sources/claim-ledgers/02-A.csv` 和 `sources/sources.csv`。

### 4.3 Private 教师库 v4.1 回归一致性独立复核

在独立只读核验中，对 `qiangzhuangmeili-ui/a-share-learning-instructor-vault` 的 `rubrics/02-A.md`（v4.1）与 `tests/02-A-rubric-regression.json` 运行独立脚本校验：
- 60 项正式原子 ID 注册表（Markdown 与 JSON 一致）；
- 19 份虚构答卷分项加总与预期总分全部一致（0 误差）；
- 39 条非零部分分审计记录原子得分/满分加总全部一致，16 个零分评分项无多余原子审计且均在 `scoring_trace` 留有具体理由；
- 79/79 条正分原子 `evidence_quote` 逐字存在于对应答卷；82 个零分原子中 13 条引用反证原文（均逐字存在）、69 条给出 `absence_note`；
- 6 个组合 profile（含 `PROFILE-02-A-38_5-CROSS-NODE-RATIO-ASSET` 总分 38.5/40 但因跨节点关键错误阻断全部三个节点）全部与判定规则一致。

---

## 5. 核验边界与未开展专项验收（如实声明）

1. **网络来源访问边界**：本轮独立审查在受限沙箱环境下基于仓库内已核验的 `sources/sources.csv`、`sources/claim-ledgers/02-A.csv`、`reviews/02-A-source-review.md` 与现行法律条文对照执行，未在公网重新逐页抓取三个政府/中国结算网页；`sources/sources.csv` 中来源 `license` 字段仍标为“未确定”，须在 G7 发布及任何对外公开前做版权与链接可访问性核查。
2. **G5 独立盲法重评分边界**：PR #79 自身注明“G5作者修订v4.1完成；独立盲法复核待进行”。本轮已完成对 v4.1 评分合同与 19 案/6 profile 回归数据的程序化一致性复核，但**未替代**按 G5 要求进行的逐份盲法重评分签收，故不主动标记 `rubric-independently-reviewed`，交由课程负责人决定是否单独安排盲评或采纳当前复核。
3. **非 G6 门槛的后续专项验收（均未开展，不得声称已验证）**：
   - 真人零基础学员 60 分钟试学、正式题 20 分钟及卡片 28 分钟真实计时、32/40 通过门槛信度/效度校准；
   - 浏览器/HTML/PDF 静态构建渲染、移动端 320/390px 布局与真实读屏器测试；
   - 前端反馈门控运行测试及 Private 教师库协作者/备份权限审计；
   - GitHub Actions 仍为 `CI-not-executed`（既有 workflow 仅覆盖 unit-01，不覆盖 02-A）。

---

## 6. 跨对话交接单（按 `templates/HANDOFF.md`）

- **对话角色/本次任务**：07 独立质量审稿人｜02-A G6 独立内容审查（`independent-AI-review`）及 Minor m1—m4 修订 diff 复核
- **日期/课号/节点ID**：2026-11-20｜02-A｜`K-02-A-01`、`K-02-A-02`、`K-02-A-03`
- **仓库/分支/关联Issue或PR**：`qiangzhuangmeili-ui/a-share-learning-textbook`｜`lesson/02-A`｜Issue #77 / PR #79（Open / Draft）；受控只读核验 `qiangzhuangmeili-ui/a-share-learning-instructor-vault`（`main`）
- **实际已读取文件及SHA**：
  - `lessons/unit-02/02-A.md`（原 `ef507d30f225945b514dc3916b0dcfb74fa0074a` → Minor 修订后 `b4f03f5d1f8eac21c8baaa6ab6e22c72c9fd24aa`）
  - `assessment/unit-02/02-A.md` (`eadf0d9fbd395f25754a86c5802b3918f597de5f`)
  - `cards/unit-02/02-A.json` (`144e0215d8c0da4319e299cc4782226c154f997d`)
  - `figures/unit-02/02-A-equity-relations.svg`（原 `a6d7c2a2f86628ef23de2722714435982bbb8a0e` → Minor 修订后 `07ea9fee964e2cbbc516abcb10b4d92f04f22f63`）
  - `curriculum/nodes-02.csv`（原 `8d9ab6c771e399d2f33c40d6d3e12cf6efd09b23` → Minor 修订后 `df89f7ee1a9ce81d102cedc99e96936e4fa6743e`）
  - `curriculum/edges-02.csv` (`d22194dc5cf34482940a02e8cd865e7c48470f4a`)
  - `reviews/02-A-g5-item-map.csv` (`aacf75abb3623779e258914fe22b198078f4c91d`)
  - `reviews/02-A-g4-source-map.csv`、`reviews/02-A-g4-check.md`、`reviews/02-A-g4-owner-signoff-20261119.md`、`reviews/02-A-g5-check.md`、`reviews/02-A-g5-handoff.md`、`reviews/02-A-source-review.md`、`sources/claim-ledgers/02-A.csv`、`sources/sources.csv`
  - Private 教师库：`rubrics/02-A.md` (`b944414c7a27824dfd903c4e9d3428d7f9d6cb9c`)、`tests/02-A-rubric-regression.json` (`2f7e5d2466989daa6511fb7c0b8c3aa7ca12f881`)
- **本次实际创建/修改文件（含路径）**：
  - 新增：`reviews/02-A-g6-independent-20261120.md`
  - 修改（Minor 项）：`lessons/unit-02/02-A.md`、`curriculum/nodes-02.csv`、`figures/unit-02/02-A-equity-relations.svg`
- **工具执行结果（若未真实提交，明确写未提交）**：已通过 `git` 提交并推送至 `origin/lesson/02-A`，并在 PR #79 发表审查结论评论；PR #79 保持 Open / Draft，未合并 `main`。
- **已证实事实及来源编号**：`SRC-SAMR-02`（2023修订《公司法》）、`SRC-CSDC-02`（中国结算发〔2025〕36号《证券登记规则》）、`SRC-CSRC-08`（证监会令第197号）、`SRC-SPC-01`、`SRC-NPC-01` 等均与正文和 G2 台账一致。
- **未核问题/假设/阻断错误**：0 Critical、0 Major；4 项 Minor 已修订并完成 diff 复核；G5 逐份盲法重评分签收、真人试学计时、浏览器渲染及 `sources.csv` 许可审计仍待后续环节。
- **校验命令及结果**：独立 Python 脚本复核 24 节点/39 边（32 条 `requires` 边无环、0 缺失端点）、正文引用 `[1]`/`[2]`/`[3]` 闭环、全部正文/01-C/题目/卡片锚点匹配、学生侧 0 敏感标签泄露、SVG XML 合法、Private 教师库 60 原子/19 案/39 条部分分审计/79 条逐字引用/6 个 profile 0 误差。
- **任务门禁**：**`G6-content-pass`（96/100，Critical=0，Major=0，Minor m1—m4 已 diff 修订）**；按停止规则结束常规 G6 内容重审。尚未获负责人 `editor-approved`，未合并 PR #79，未启动 G7 发布。
- **下一角色、必读输入、仅允许完成的工作**：
  1. **项目负责人**：审阅本报告与 PR #79，决定是否同步更新 Private 教师库对 `lessons/unit-02/02-A.md` 的新 SHA 引用、是否单独补做 G5 逐份盲法重评分签收，并确认是否授予 `editor-approved`。
  2. **08 发布工程师（仅在负责人 `editor-approved` 后启动 G7）**：读取冻结文件与本报告，执行静态 HTML/PDF 构建、SVG 实际渲染检查、链接/锚点/答案防泄漏检查及来源许可审计。
