# 01-C｜G1→G2标准交接（2026-10-23）

## 课程、任务与边界
- 课号：01-C《股票与债券的本质》；节点：`K-01-C-01`权益／股东权利，`K-01-C-02`债权／约定偿付，`K-01-C-03`收益来源／清偿顺序；测评ID：`Q-01-C-01/02/03`保持未变。
- 主仓库：`qiangzhuangmeili-ui/a-share-learning-textbook`，仍为Private；工作分支 `lesson/01-C`，base `main`。
- 原有唯一单课Issue：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/issues/64>；原有唯一单课Draft PR：<https://github.com/qiangzhuangmeili-ui/a-share-learning-textbook/pull/65>。**没有创建新PR、没有merge/发布**。
- 当前角色：`prompts/roles/01_SOURCE_RESEARCHER.md`；下一角色：`prompts/roles/02_FACT_CHECKER.md`。用户“进行下一步”授权本轮G1采集，**不冒充独立的G0/G1编辑放行签字**。

## 已实际读取的主要文件与分支
- `blueprints/01-C.md`、`reviews/01-C-g0-check.md`、`reviews/01-C-g0-handoff.md`、`docs/WORK_QUEUE.md`、`docs/SOURCE_STANDARD.md`、`prompts/roles/01_SOURCE_RESEARCHER.md`、`curriculum/nodes-01.csv`、`sources/sources.csv`。
- 读取未合并的01-B `release/01-B-g7-candidate`、`fix/01-B-v0.2-review-usability` 及 `source/01-B-authoritative-inventory` 中来源索引，核对既有ID，防止新课重复造号。
- 外部权威来源的本轮可复核链接与精确条号见 `sources/cards/01-C-*.md` / `reviews/01-C-source-inventory.md`。其中深交所2019股票、2021债券投教是**搜索摘要可读、独立URL打开超时/缓存失败**；其他中国法规的选定HTML条款已读；证监会第222号令官方PDF仅第1—2页截图目视核对。

## 本轮已实写GitHub文件（**新增或修改**）
1. `sources/cards/01-C-equity.md` — commit `944476e857885f36b9e97ce8f346cbf146be21b3`，普通股与分红/公司财产权。
2. `sources/cards/01-C-bonds.md` — commit `f86d2c56ab4f13977bacc3e05e28e28c6af4a3dd`，公司债权利与信用风险、第222号令原附件。
3. `sources/cards/01-C-liquidation.md` — commit `4bb8d0eb396a4acf9a5a0f1e5221616adb3a8998`，普通清算与企业破产清偿差异。
4. `sources/sources.csv` — commit `703ebdb12627c4867ad6b508a1856fe6e4ab896e`，旧12条未变，新增4条（3个复用01-B ID＋1个破产法新ID）。
5. `reviews/01-C-source-inventory.md` — commit `7447762d25c58b7aeae77e1e59ae761338c0acc0`，G1访问状态和七项后续缺口。
6. `docs/WORK_QUEUE.md` — commit `526d915421581e49c83abcac88590b63da6f7e90`，保持双队列、将01-C下一步更新为G2核证。
7. 本文件 `reviews/01-C-g1-handoff.md` — 最后一项G1阶段commit；最终commit SHA以GitHub回读为准。

## 本轮结构检查
- 从远端来源索引重新取出检查：16条来源记录，11列表头，旧12条逐行保留；重复ID 0、字段数异常 0。
- 三张来源卡含六个唯一 `source_id`，索引中缺失ID 0；没有修改既有21节点/35边，亦未作学员测试。
- 这些是本轮内存JS结构校验，**不是GitHub Actions、不是独立G6或专业法律审计**；不能声称G2事实审定。

## 未解风险与下一步G2交接要求
1. 2023公司法第3/4/116/144—147/194—195/210—212/236—237/242条分别核实股东权利、普通股、债券约定、分红与清算；避免将股东误写为公司单项资产所有人。
2. 2023证监会第222号令附件PDF已经取得，**尚需对拟引用条款逐页复核及检验2026适用规则**；不得用2021第180号令。
3. 破产法第109/110/113条与公司法普通清算法条的不同适用场景须清楚标出，并核对担保优先、费用、劳动债权、税款及普通债权；不绝对化“债券优先/保本”。
4. 2019/2021深交所两篇历史投教的完整原页打开失败；对只靠搜索片段支持的主张标记`needs-full-text`或换权威同类来源。
5. 文章中固定利息与其他付息结构并存，禁止据此断言所有债券固定利率；用发行文件说明具体条款。第三方版权许可未确认，学生成品禁止整篇译载。
6. G2专属交付：`sources/claim-ledgers/01-C.csv`、`reviews/01-C-source-review.md`、`reviews/01-C-g2-handoff.md`；继续在**PR #65同一分支**阶段commit，单项事实必须有原文定位、适用期、支持力度和待核状态，禁止G1直接进正式教材。
7. 学生自测题答案只在独立受控位置；不读/写真实学员成绩、个人信息，不公开Private源码或旧Git历史。

**阶段结论**：`G1-artifacts-committed / editorial-review-pending`；G2待做，G3—G7尚未开始。
