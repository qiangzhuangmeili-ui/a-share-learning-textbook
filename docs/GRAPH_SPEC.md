# 知识网络与学习状态结构规范 V0.2

## 节点 vs 连线 vs 学习状态
1. **知识节点**是可理解、可测量的微目标（也可以是`integration`综合技能、`checkpoint`单元验收）。ID稳定，例如`K-01-A-01`，不能因为标题改动改变ID。
2. **图谱关系**有明确语义：`requires`（source是target的前置知识）、`related_to`（关联）、`contrasts_with`（对比）、`applies_to`（应用）。只有`requires`必须无环。后3种边不用于强制课程解锁。
3. **学习状态**是每位学员对节点的学习/测验结果，不是教材事实。生产图谱不保存个人数据。

## 当前数据
- `curriculum/nodes-01.csv`：第一单元21微目标（18个知识点、2个综合技能、1个单元验收关卡），至少包括`node_id,lesson_id,title,node_kind,objective,estimate_minutes,artifact,lesson_anchor,assessment_id,source_ids,status`。
- `curriculum/edges-01.csv`：`source_id,target_id,relation,rationale,status`。`source_id → target_id`若为requires表示先学习前者。
- `schemas/graph.schema.json`：供未来前端/导入工具的JSON结构契约。
- `schemas/progress.schema.json`：仅供未来本地/私有学习数据库使用的记录契约；样本文件没有实际用户数据。

## 展示机制
- 逐个点亮：`not_started`、`reading`、`practiced`、`mastered`。已掌握需要至少一次评估证据，不能仅由查看或自评生成。
- `review_due`为独立属性，可叠加在已掌握状态；复习没做不自动判定已忘。
- 边亮起：当**相关节点有通过证据**时，按连线类型显示更深的亮度；不要把边当作独立学习成绩。
- 节点可以手动提前学习；欠缺先修条件则提示学习建议，不阻止访问。
- 对无障碍用户，状态除颜色外应有文字、形状/图标及表格模式。

## 验证约束
1. 所有边的端点存在，节点ID唯一，节点关联的课号存在；教材锚点在发布前必须解析成功。
2. `requires` 边不得自指、成环；禁止错误的时间/资金流关系被当作前置边。
3. 一个节点至少有一项可检验学习目标，至少对应一道题或一件作品（综合关卡可多个）。
4. 动态制度相关节点必须标注法域与核验日期。
5. 图谱是**经编辑审查的教学模型**，不是人脑神经元或者精准诊断理解程度的科学模型。

## 升级策略
MVP在静态图谱上建立自报/评估数据之后，再考虑统计上校准的掌握度估计；当前不给未校准的0.873掌握概率等伪精确分数。
