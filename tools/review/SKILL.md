---
name: review
description: 阶段门禁自动检查工具。在美赛（MCM/ICM）建模流程的阶段切换（建模分析→代码实现→论文终稿）时，对被审产物做客观、可验证的检查（模型选型合理性、数据有效性、结果可追溯性与合理性、格式与一致性、页数与官方合规），输出 PASS/FAIL 报告。供独立审查 agent 与指导教师使用。
---

# 门禁自动检查工具（可验证检查）

在阶段门禁中，先把"判断项"交给客观检查脚本：脚本只做可验证的核对（文件是否存在、结构是否完整、数值是否可追溯、格式是否达标、是否触碰官方红线），产出的 `[PASS]/[WARN]/[FAIL]` 报告作为独立审查 agent 与指导教师的**证据基础**。凡是脚本能证伪的，不再依赖主观印象。

## 用法

```bash
# 建模分析门禁：检查 题目分析报告.md / 术语表格.md / data/
python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage modeling --project <项目目录>

# 代码实现门禁：检查 results/ / figures/ / README.md / qN_solve.py
python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage programming --project <项目目录>

# 论文终稿门禁：检查 paper.md（Summary / 必写章节 / APA 参考文献 / 页数估算 / 英文 AI 味 / 图表引用 / 数值溯源）
python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage paper --project <项目目录>

# JSON 输出（供审查 agent / 程序化汇总）
python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage paper --project <项目目录> --json

# 可选：重跑求解脚本验证可运行性（仅 programming 阶段；不做数值相等比对）
python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage programming --project <项目目录> --rerun
```

`--project` 缺省为当前目录。

## 检查内容

| 维度 | 检查项（全部可验证） | 输出级别 |
|------|--------------------|---------|
| **模型选型合理性** | 识别所选模型/算法；**不要求命中预置算法库/推荐表**（模型能力 + 文献）；**2.1 Justification of Model Choice 是否有实质内容**；参考文献信息是否记录 | FAIL / WARN |
| **验证计划完备性** | 建模阶段的 Validation Plan 是否覆盖 **error / sensitivity / stability** 三件套 | FAIL / WARN |
| **数据有效性** | data/ 文件可解析；行列数；缺失值；重复行；空列；预处理是否文档化 | FAIL / WARN |
| **数据来源可追溯** | `数据来源台账.md`/`data/README.md` 是否存在；含 Dataset/URL/Access date/License/Citation；外部数据缺来源 FAIL | FAIL / WARN |
| **图表计划** | `figure_plan.md` 是否存在；是否规划 Figure 1 Our Work、子问题图与源数据；`Palette:` 是否记录且全文只用一个配色组 | WARN |
| **叙事主线（建模）** | `题目分析报告.md` 是否含 `§8 Narrative Spine`（一句话论证 / headline strength / claim–evidence 表） | WARN |
| **三档方案（建模）** | `题目分析报告.md` 是否含 `§2.5` 三档方案（创新 / 中庸 / 保守）与用户选择（Selected） | WARN |
| **O 奖调研留痕** | `优秀论文调研笔记.md` 是否存在（Hard step H1） | WARN |
| **AI 留痕 / 报告** | `ai_usage_log.md` 与 `AI_Use_Report.md` 是否成对（Hard step H9） | WARN / FAIL |
| **结果正确性/合理性** | `results/*.csv` 可解析、非空、数值有限（无 NaN/Inf）；每个 `qN_solve.py` 有对应结果；误差/敏感性/稳定性三张图齐全；`--rerun` 可重跑 | FAIL / WARN |
| **Our Work 框架图** | `figures/figure1_our_work.*`（或 overview/framework 命名）是否存在；Mermaid `.mmd` 或 HTML `.html` 源是否有 SVG/PDF + PNG 渲染产物 | WARN |
| **结果可追溯** | 论文中的数据型数值能在 `results/` 或 `data/` 中找到 | WARN（需人工复核） |
| **官方合规（硬约束）** | 全文无中文字符与中文标点；含 `Team # <控制号>` 页眉串；无身份信息字样；**页数估算 ≤25**（>30 FAIL，>25 WARN）；Summary ≤1 页且含数值（<3 为 WARN）+ Keywords | FAIL / WARN |
| **参考文献** | 条目数 ≥5 为**质量门槛（不足判 WARN，不判 FAIL）**；**使用 AI 时必须列出所用 AI 工具条目**（COMAP 要求，判 FAIL） | FAIL / WARN |
| **状态文件** | `project_state.md` 是否存在（跨阶段状态：阶段 / 剩余时间 / claim 表 / 页数预算） | WARN |
| **英文 AI 味** | `delve / underscore / pivotal / vital role / testament / landscape` 等高频词；`Firstly/Secondly/Finally` 连用 ≤2；`leverage / synergy / closed-loop / paradigm shift / empower` 等（NOAI §九）；翻案句 / 伪对仗 `not X but Y` 等 ≤2 | WARN |
| **反防御写作** | 自弱词 `unfortunately / merely / only achieves / fails to / we could not / due to time constraints` 等 | WARN |
| **去报告化** | 过程流水账 `we first ... then ... finally`；以 `As shown in Figure/Table` 开头的图先行段落（≥3） | WARN |
| **图表与一致性** | `figures/` 引用的图片均存在、`figures/` 无未被链接的孤儿图；Our Work 框架图/示意图配对；符号前后一致；正文模型与建模阶段记录一致 | WARN |
| **数据来源（论文）** | 有 Data Sources/Data Preparation 段落；与台账一致；外部数据点名机构/访问日期 | WARN |

**必写章节的判定口径**：Summary / Assumptions / Notation / Model / Results / Sensitivity /
Strengths & Weaknesses / References 按**标题级**匹配（要求作为 `#` 标题真实存在）——
标题命中 → PASS；仅在正文出现而无独立章节 → WARN（人工确认是否并入其他章节）；
标题与正文都没有 → FAIL。这样既不会再出现"正文提一句就算有这一章"的假 PASS，
也不会因官方不规定章节名而误伤结构不同的合规论文。

## 输出与退出码

- 每项一行：`[PASS] / [WARN] / [FAIL]`。
- **退出码 0**：无 FAIL（WARN 项仍需人工/审查 agent 复核）。
- **退出码 1**：存在 FAIL，**不得进入下一阶段**，退回产出方修正。
- `--json`：结构化输出 `{fail_count, items:[{level, message}]}`。
- **FAIL 的口径**（避免"为过检查而注水"）：FAIL 只留给**官方硬约束 + 诚信 + 阶段必产出物缺失**；
  "Summary 数值数量 / References 条数 / 防御词 / 反 AI 味 / 页数估算 25–30"等**质量判断一律 WARN**，
  由审查 agent / 人工判断。不要为了消 WARN 编数字或凑文献。
- **内部链接自检**：`python <SKILL_ROOT>/tools/review/scripts/check_links.py`
  （检查 `SKILL.md` / `playbooks/` / `project_state.template.md` 引用的文件是否存在）。

## 页数估算口径（仅供预警）

脚本按 `正文词数/480 + 图数×0.35 + 表数×0.2` 粗估页数。
这是**保守估计**，不能替代最终 PDF 的真实页数——**提交前必须用真实 PDF 核对总页数 ≤25 页**（含 Summary、目录、参考文献、附录与代码）。

## 与独立审查 agent 配合

> **Full 档可选多视角审查**：2–3 个独立 agent 各审一个 lens（证据/数值一致性、文献/引用可核验性、COMAP 合规 + 叙事/反 AI 味），主 agent 按证据合并、不投票；见 `references/多agent协作指南.md` C 模式。

1. 指导教师先运行本脚本，得到自动检查报告。
2. 启动独立审查 agent（`subagent_type: math-reviewer`），把**自动检查报告**与其**无法覆盖的判断项**一并交给它做证据化审查（提示词模板见 [审查agent提示词模板.md](审查agent提示词模板.md)）。
3. 自动检查负责"证伪硬伤"，审查 agent 负责"证据化判断"——两者互补，任何一条结论都必须能引用到证据。

## 交接后的口径变化（重要）

执行 `references/终稿导出与交付冻结.md` 的终稿导出后，`paper.md` 冻结、改动进入所选那条线的源文件
（A 线 `完整论文-LaTeX/*.tex`；B 线 `完整论文.docx`）—— **本脚本读的是 Markdown，读不到终稿源改动**，
因此 `--stage paper` 从此**不再是终审依据**（保留用于交接前的历史核验与 md 侧一致性检查）。交接后的终审改由：

- **A 线**：`tools/latex/scripts/latex_paper.py validate`（页数、字体嵌入、内嵌 DPI、子问题覆盖、源码-PDF 哈希一致）+ PDF 逐页人工抽检；
- **B 线**：`tools/docx/scripts/paper_format.py validate --contest mcm-icm` + `tools/docx/scripts/office/validate.py`（OOXML 结构）+ 用户在 Word 中确认页数与排版
承担。

## 已知边界（诚实说明）

- **数值量级合理性**只能做启发式（有限、非全零、非极端量级），无法知道题目真实合理区间——由审查 agent 结合题意判断。
- **非确定性算法**的结果重跑可能不同，`--rerun` 只验证"可运行"，不验证"数值相等"。
- **页数估算**基于词数启发式，最终以生成 PDF 为准。
- **模型/算法依据**：以 `2.1 Justification` + 文献（DOI）+ 本题数据/机理/约束为准；脚本不维护"题型→推荐算法"表，也不检查是否在预置算法库中。
- 脚本覆盖不了语义类问题（如结果解读是否自洽、模型推导是否正确、英文表达是否地道）——这些必须由独立审查 agent 基于证据判断。
- **反防御 / 去报告化**检查是**词面启发式**：能抓 `unfortunately / we could not / we first ... then ...`、`As shown in Figure N` 开头等线索，但判断不了 Weaknesses 是否真的写成"适用边界"、Results 是否真的按 claim 组织、claim 是否与证据对齐——这些由审查 agent 按 `references/论文叙事/自查清单.md`（N/D/M/P/F）取证判断。WARN 是线索，不是判决。
