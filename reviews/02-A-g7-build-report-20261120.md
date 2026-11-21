# 02-A G7 静态构建与技术验收报告

- 日期：2026-11-20
- 课程：02-A《股票代表什么：从持有股票到股东身份》
- 学生仓库/分支：qiangzhuangmeili-ui/a-share-learning-textbook / lesson/02-A
- PR：#79（Open / Draft；未合并）
- 构建基线：b61f08db0e30c0cf9739f664e740cbc26d531bbd
- 候选输出：build-candidates/02-A-g7-20261120/
- 当前状态：**G7-build-pass / private candidate / not merged**；不标记G7-released。

## 1. 负责人审批与验收口径

- 负责人于2026-11-20明确授予 `editor-approved`，允许进入G7。
- 负责人决定不再安排19份虚构答卷的逐份盲法重评分，接受现有19案/6 profile独立程序化一致性复核结果用于本项目个人学习用途。
- 此决定是项目范围豁免，不把程序化复核改称盲法独立重评分；不标记 `rubric-independently-reviewed`。
- 负责人确认来源/版权/教师库权限事项已有通过结果，本轮不重复审计；本报告不声称重新核验了官方来源实时可访问性、许可或Private库权限。
- 负责人豁免真人试学、移动端、读屏器、前端反馈门控及相关自动化运行测试；本轮未执行这些测试。
- 不因本次 `editor-approved` 自动推定已批准合并main或公开发布。

## 2. 冻结输入与版本指纹

| 输入文件 | Git blob SHA | 本轮核验 |
|---|---|---|
| `lessons/unit-02/02-A.md` | `b4f03f5d1f8eac21c8baaa6ab6e22c72c9fd24aa` | 匹配 |
| `assessment/unit-02/02-A.md` | `eadf0d9fbd395f25754a86c5802b3918f597de5f` | 匹配 |
| `cards/unit-02/02-A.json` | `144e0215d8c0da4319e299cc4782226c154f997d` | 匹配 |
| `figures/unit-02/02-A-equity-relations.svg` | `07ea9fee964e2cbbc516abcb10b4d92f04f22f63` | 匹配 |
| `curriculum/nodes-02.csv` | `df89f7ee1a9ce81d102cedc99e96936e4fa6743e` | 匹配 |
| `curriculum/edges-02.csv` | `d22194dc5cf34482940a02e8cd865e7c48470f4a` | 匹配 |

正式题目、自检卡及G5题目映射未被本次构建修改。G6报告与m1—m4 diff复核记录继续作为内容验收依据。

## 3. 构建工具链

- Node.js `v24.19.0`
- markdown-it `14.3.2`
- Puppeteer `25.13.0`
- pdf-lib（用于PDF结构解析与页数核验）
- Microsoft Edge Headless `Edg/157.0.4341.60`
- HTML在1440×1000桌面视口渲染；SVG在1440×1020视口渲染。
- 构建由负责人授权的桌面环境执行；不是GitHub Actions运行。CI状态仍为 `CI-not-executed`。

## 4. HTML、SVG、链接与图谱验收

- 四个HTML页面均成功加载：`index.html`、`教材.html`、`课后练习.html`、`self-check.html`。
- 四页均各有一个H1；浏览器控制台错误、页面异常和请求失败均为0；1440px视口下无水平溢出。
- 教材图示图片加载成功，naturalWidth=1440；页面正文可见文本长度8238字符。
- SVG由Edge实际渲染，viewBox为 `0 0 1440 1020`，包含38个可见text元素，保留title/desc；浏览器预览截图已归档。m4白色圆角标签底框显示正常，未见连线穿过标签文字。
- 输出端链接检查：36个内部链接/资源引用，0个本地目标缺失；3个外部URL语法有效；三个K节点锚点、三个Q题目锚点全部存在，01-C先修回顾链接锚点存在。
- 按负责人范围决定，3个外部官方来源URL未做实时联网可用性重抓；不把语法检查表述为在线可用性验证。
- 全课程图谱：24节点、39条边、32条requires；重复节点0、缺失端点0、自环0、非法关系类型0、requires环0；02-A三个节点均存在。

## 5. 学生侧答案/内部元数据泄露扫描

- 对四个HTML页面、SVG和学生README检查13类内部标记：Private教师库路径、answer/rubric字段、评分轨迹、部分分审计、虚构答卷、KE/CL/SRC编号、G0—G7阶段标签、PR/Issue编号等。
- 命中数：**0**。
- 网页ZIP仅包含6项：四个HTML页面、SVG资源、README；不包含教师评分合同、答案、题目映射CSV、教师回归数据或私有资料。
- ZIP使用UTF-8文件名标志及CRC32；PowerShell `Expand-Archive` 实际解压成功，6/6文件完整。

## 6. PDF构建与完整性

| PDF | 页数 | 字节 | SHA-256 |
|---|---:|---:|---|
| `02-A-教材.pdf` | 12 | 995297 | `cc270062790d8a1bff03812f406b7251519448dc3a9db43113d1aa27672c4823` |
| `02-A-课后练习.pdf` | 2 | 230744 | `2952ebb5a4967cde38fe02b8b600296d0d6d816f57eae82373016e905273ad5a` |
| `02-A-自检卡.pdf` | 3 | 182571 | `64217cc6c075dfb49eab8a5c7785a20e70fdd2b844e5897ddb55a3590db868b5` |
| `02-A-完整学习材料.pdf` | 17 | 1091469 | `631fe5e60d56cd01be8c4ce293c2638df9c43e8f3e540c31e8d03953cccbc51d` |

- 四份PDF均通过PDF结构解析；PDF头、EOF标记、页数均正常。
- 四份PDF均检测到嵌入式字体流和ToUnicode映射；未依赖阅读器外部安装中文字体。
- 对完整学习材料PDF的第1页及第17页执行文本提取，中文正文和末尾自检卡内容可读。
- 页面数、SHA-256、字体检查结果记录于候选目录 `pdf-build-manifest.json`。

## 7. 输出文件

- 网页学习包：`02-A-网页学习包.zip`（65150 bytes；SHA-256 `e5194d3f312f07f180d628593961c98f92108bf5f04824fde7d0a394acb06842`）。
- HTML：学习包首页、教材、课后练习、自检卡四页。
- PDF：教材、课后练习、自检卡、完整学习材料四份。
- SVG源图及浏览器预览截图、教材页面预览截图。
- `manifest.json`：SHA-256 `86eb6a8dffb74b8f68c64658e60145ee50f5ae94cfc04214f4f4c78d31dac5ef`。
- `pdf-build-manifest.json`：记录四份PDF页数、字节、SHA-256、字体流和Unicode映射检查。

## 8. 未执行项目与状态边界

- 官方来源实时可访问性、来源许可、Private教师库权限和备份权限：按负责人决定不重审；沿用负责人已确认的状态，不声称本轮重新验证。
- 真人试学、移动端布局、读屏器、前端反馈门控、自动化测试：按负责人决定豁免，未执行。
- GitHub Actions：未运行成功，保持 `CI-not-executed`；本地构建通过不等于CI通过。
- PR #79仍为Open / Draft，未合并main；未创建Release；未把候选输出写入 `finished-lessons/02-A`。

**结论：G7静态构建与本轮约定的技术验收通过。状态为G7-build-pass候选版；是否合并main或进一步发布仍由负责人另行决定。**
