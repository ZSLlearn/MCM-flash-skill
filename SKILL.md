---
name: mcm-math-modeling-flash
description: 本技能应在用户要求"数学建模"、"建模比赛"、"数模论文"、"数学建模竞赛"、"建模分析"、"建模求解"、"美赛"、"MCM"、"ICM"、"COMAP"、"美国大学生数学建模竞赛"，或要求用英文撰写数学建模论文/求解建模题、查找公开数据集、绘制论文示意图（总体框架/数据管线/算法架构/机理/决策流程）时使用。专用于美赛（MCM/ICM）。Flash 精简版：薄入口 + playbooks + project_state + 门禁分档（Full/Sprint/Emergency）。
agent_created: true
---
# 数学建模技能 - Math Modeling (MCM/ICM 专用 · Flash 精简版)

美赛（MCM/ICM）三阶段工作流：**建模分析 → 代码实现 → 论文撰写**，阶段切换有质量门禁。
**本文件是路由器**：不展开细则。每个阶段只读 `playbooks/<阶段>.md` + 1–2 个按需文档（见"资源路由"）。

## 优先级链（冲突时从上到下）

1. **当届官方规则**（用户提供 / COMAP 页面）
2. **事实与诚信**：数值可追溯、文献真实、不编造、不删影响结论的证据
3. **COMAP 必写内容**：Assumptions + justification / model justification / error–sensitivity–stability / strengths & weaknesses / Summary / References / AI 披露
4. **反防御 / 叙事**：不主动示弱、不写过程流水账、claim-first、Results 按 claim 组织
5. **风格偏好**（反 AI 味、排版、措辞）

> 反防御 / 去报告化不能覆盖 1–3：不能为了叙事改数据、删证据、弱化已暴露的硬伤。
> **Weaknesses 必须写**（COMAP 必写内容）；反防御只改变写法（适用边界），不改变"要写"。

## 不可跳过的步骤（Hard steps）

> 下文"按需"只针对**深入参考**；下面这些步骤**每一步都要做**，完成即在 `project_state.md` 的 `阶段记录` 追加一行。
> 跳步 = 门禁不通过；`✓` 表示 `check_review.py` 能查到（FAIL 或 WARN）。

| # | 步骤 | 产出 / 证据 | 自动检查 |
|---|---|---|---|
| H0 | 确认当届官方规则 + 时间档位 | `project_state.md` §1–2 | — |
| H1 | O 奖调研（同题型 1–2 篇，只学结构） | `优秀论文调研笔记.md` | ✓ WARN |
| H2 | Narrative Spine：一句话论证 + headline + claim 表 | `题目分析报告.md §8` + `project_state.md` §3 | ✓ WARN |
| H2b | 三档方案（创新 / 中庸 / 保守）+ 用户选择 Selected | `题目分析报告.md §2.5` + `project_state.md` §3.5 | ✓ WARN |
| H3 | 术语表格（英文 + 单位） | `术语表格.md` | ✓ FAIL |
| H4 | `figure_plan.md`：每图一条 claim + `Palette:` | `figure_plan.md` | ✓ WARN |
| H5 | 外部数据台账（有外部数据时） | `数据来源台账.md` | ✓ FAIL/WARN |
| H6 | 每阶段门禁跑 `check_review.py` | 报告 + `project_state.md` §6 | —（自执行） |
| H7 | 写作 Audit mode：定稿前打开 4 个清单 | `paper.md` 修订 | —（自执行） |
| H8 | Summary 两阶段闭环（起草 → 二次验证 → 定稿） | Summary 单页 | —（自执行） |
| H9 | AI 留痕 + `AI_Use_Report.md`（用了 AI 时） | `ai_usage_log.md` | ✓ WARN/FAIL |
| H10 | 终稿导出校验（页数 / 字体 / DPI / 合并） | `<控制号>.pdf` | ✓ 导出脚本 |

## 三阶段与默认手册

| 阶段 | 默认手册 | 必产出 | 门禁 |
|---|---|---|---|
| 0 赛前 | `playbooks/gates.md` | 官方规则核验、时间锚点、`project_state.md` | — |
| 1 建模分析 | `playbooks/modeling.md` | 题目分析报告（§2.5 三档方案 + 用户选择、§8 Narrative Spine）+ 术语表格 + 数据来源台账 + figure_plan | `--stage modeling` |
| 2 代码实现 | `playbooks/coding.md` | `qN_solve.py` + `results/` + `figures/` + `README.md` | `--stage programming` |
| 3 论文撰写 | `playbooks/writing.md` | `paper.md`（Summary Sheet 最后写） | `--stage paper` |
| 4 AI 报告 | `playbooks/gates.md` + `references/AI使用报告/README.md` | `ai_usage_log.md` + `AI_Use_Report.md` + 正文/References 引用 | 条件触发 |
| 5 终稿导出 | `playbooks/gates.md` + `references/终稿导出与交付冻结.md` | A 线 LaTeX→PDF / B 线 Word→用户转 PDF | 用户触发 |

**门禁档位**（看剩余时间，细则见 `playbooks/gates.md`）：
- **Full**（距截止 > 36 h）：自动检查 + 独立审查 agent（`math-reviewer`），三个阶段都跑
- **Sprint**（6–36 h）：自动检查 + 自查清单；独立审查只保留论文阶段
- **Emergency**（< 6 h）：只修 FAIL + 人工核对官方硬约束，保一个可提交版本

**角色可以重叠，不必纯串行**：建模第一问确定后，编程手即可搭框架；论文手可先写 Introduction / Assumptions / Notation 占位（Results 出来后必须回填）。阶段门禁仍然要过。

## 官方硬约束（违反即降档 / 取消资格）

> ⚠️ 下列数值以 **2027 届官方页面核验结果**为准。开赛前必须让用户提供当届官方规则（或核对 <https://www.contest.comap.org/undergraduate/contests/mcm/instructions.html>），以当届为准；本技能不替代官方规则。

| 约束项 | 要求 |
|---|---|
| **总页数** | 整个提交 **≤ 25 页**（含 Summary Sheet、正文、目录、参考文献、注释、附录、代码、题目特殊要求） |
| **语言与字号** | 全文**英文**，可读字体 **≥ 12 pt** |
| **页眉** | 每页顶部必须有 `Team # <控制号>` + 页码，如 `Team # 0000000, Page 6 of 25` |
| **身份信息** | 学生/指导教师/学校名称**不得出现在任何页面**，除控制号外不得有任何身份识别信息 |
| **文件** | 单个 Adobe PDF，文件名即控制号（如 `0000000.pdf`），**< 20 MB**（官方页面写 20 MB，保守执行；以当届说明为准） |
| **第 1 页** | 必须是 Summary Sheet，其后才是 Solution、References、Appendices |
| **附件禁令** | 不得另发数据文件、程序、数据库——评委不接收，也不要放进提交包 |
| **引用** | 所有外部来源（含图片、数据、AI 工具）必须行内引用并在 References 列出 |
| **AI 政策** | 使用 AI 须在正文行内引用 + References 列出工具；并在 25 页**之后**追加 `Report on Use of AI` 章节（**无页数限制、不计入 25 页**） |

### 评审偏好（决定奖项档位）

- **Summary 权重极高**："judges place considerable weight on the summary"；O 奖论文常凭摘要质量拉开差距。**最后写**，写方法与最重要的结论，**不能重述题目**、不能照抄 Introduction
- **必须有的四件事**：`State and justify reasonable assumptions` / `motivating or justifying the model` / `error analysis, sensitivity and/or stability` / `strengths or weaknesses`
- **评委主要看**："the team's thought processes, analysis of the problem, modeling approaches, and mathematical methods"
- **模型选择**：成熟可解释的经典模型优先；复杂模型必须有"为什么这里非它不可"的论证，**拒绝为复杂而复杂**
- **结果必须定量**：写具体数字与单位，不写"效果良好"
- **数据可追溯**：每个数值来自题目数据、代码输出或已引用文献，严禁编造
- **奖项档位**（由高到低）：Outstanding Winner → Finalist → Meritorious Winner → Honorable Mention → Successful Participant

### 题型速查

| 题号 | 类型 | 常见套路 |
|---|---|---|
| **MCM A** | 连续型 | 微分方程 / 动力系统 / 最优控制，机理建模后离散化求解 |
| **MCM B** | 离散型 | 规划、图论、组合优化、启发式 |
| **MCM C** | 数据洞察 | 数据清洗 → 特征/指标构造 → 统计与机器学习 → 预测与决策 |
| **ICM D** | 运筹 / 网络科学 | 图模型、网络指标、多层网络、优先级排序 |
| **ICM E** | 可持续性 | 多指标评价体系 + 情景模拟 + 政策干预优化 |
| **ICM F** | 政策 / 策略 | 指标体系 + 博弈/政策情景 + 影响评估与建议 |

## 产物位置约定

- `PROJECT_ROOT` = 解题工作目录（`题目分析报告.md`、`术语表格.md`、`优秀论文调研笔记.md`、`数据来源台账.md`、`figure_plan.md`、`project_state.md`、`qN_solve.py`、`results/`、`figures/`、`README.md`、`paper.md`、`ai_usage_log.md`、`AI_Use_Report.md`）；`data/` 只读。门禁命令里的 `<项目目录>` 即 `PROJECT_ROOT`。
- `SKILL_ROOT` = 本文件所在目录（含 `playbooks/`、`references/`、`assets/`、`scripts/`、`tools/`）。
  1. 文中 `playbooks/…`、`references/…`、`assets/…`、`scripts/…`、`tools/…` 一律以 `SKILL_ROOT` 为基准；
  2. 脚本命令写成 `python <SKILL_ROOT>/tools/review/scripts/check_review.py …`（不要在 `PROJECT_ROOT` 裸跑相对路径）；
  3. `tools/<名>` 是附带的子 skill（各含 `SKILL.md` 与脚本）；环境未注册同名 skill 时按其 `SKILL.md` 用 Bash 调脚本即可。

## 流水线（简版）

### 第零步：赛前准备

- 读 `playbooks/gates.md` 的"时间档位"，确认当届官方规则（页数 / 截止时区 / AI 政策 / 特殊交付物）。
- 读 `references/交付与截止时间协议.md`，算出内容冻结与最迟安全导出锚点；尽早走通一次"代码 → PDF"链路（Checkpoint V1）。
- O 奖调研：按 `playbooks/modeling.md` §1 找 1–2 篇同题型 O 奖论文，记 `优秀论文调研笔记.md`（只学结构/写法，不照抄）。
- 复制 `SKILL_ROOT/project_state.template.md` → `PROJECT_ROOT/project_state.md` 并填写。

### 第一步：建模分析（建模手）

- **默认读** `playbooks/modeling.md`；按需读 `references/roles/建模手说明.md`、`tools/paper_search/SKILL.md`、`references/建模常见模式.md`（可选）、`references/Outstanding Thesis/MCM/标签索引.md`。
- **三档方案**：先搜集文献（`tools/paper_search` 三源 + 阅读卡；算法/模型来自模型自身能力 + 文献，`建模常见模式.md` 可作可选参考），再产出 **保守 / 中庸（默认推荐）/ 创新** 三档方案（`题目分析报告.md §2.5`），**交用户选一档**并记录 Selected；未回复默认中庸；未选两档作为 Model Justification 的候选对比。
- 产出：`题目分析报告.md`（含 §2.5 三档方案 + 用户选择、§8 Narrative Spine）+ `术语表格.md` + `数据来源台账.md`（外部数据时）+ `figure_plan.md`；更新 `project_state.md §3.5`。
- 门禁：`python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage modeling --project <项目目录>` → 按档位决定是否启动独立审查 agent。

### 第二步：代码实现（编程手）

- **默认读** `playbooks/coding.md`；按需读 `references/roles/编程手说明.md`、`tools/figure/SKILL.md`、`scripts/plot_style.py`。
- 产出：`qN_solve.py` + `results/` + `figures/` + `README.md`；每张图对应一条 claim（`figure_plan.md`）。
- 门禁：`python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage programming --project <项目目录> [--rerun]`。

### 第三步：论文撰写（论文手）

- **默认读** `playbooks/writing.md` + `references/美赛论文模板.md`；按需读 `references/论文叙事/`、`references/摘要写作/摘要写作方法论.md`、`references/英文化工作流.md`、`references/roles/论文手说明.md`。
- 写作顺序：一句话论证 + claim 表 → Results / Validation → Introduction / Conclusion → Model / Assumptions / Notation → **Summary 最后写**。
- 产出：`paper.md`（正文英文；Summary Sheet 单页；必写四件事齐全）。
- 定稿前按 `playbooks/writing.md` 的 **Audit mode** 打开 4 个清单（论文叙事自查清单 / 摘要 checklist / 论文手说明去 AI 味清单 / 常见错误）。
- 门禁：`python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage paper --project <项目目录>` → 按档位启动独立审查 agent。

### 第四步：Report on Use of AI（条件触发）

- 使用了 AI 工具时，按 `references/AI使用报告/README.md` 执行：`ai_usage_log.md` 留痕 + 正文行内引用 + References 工具条目 + `AI_Use_Report.md`（25 页之后，不计页数）；用 `ai_report_audit.py` 做一致性核验。

### 第五步：终稿导出（终审通过 + AI 报告就绪 + 用户明确要求）

- **A 线 LaTeX → PDF**：`tools/latex/scripts/md_to_latex.py convert ... --template mcmthesis` → `latex_paper.py build` → `validate --max-pages 25` → `merge` → `<控制号>.pdf`
- **B 线 Word**：`tools/docx/scripts/md_to_docx.py convert ...` → `paper_format.py validate --contest mcm-icm` → 用户在 Word 中另存 PDF
- 命令序列、校验口径、冻结语义见 `playbooks/gates.md` 与 `references/终稿导出与交付冻结.md`。

## 资源路由（按主题找唯一入口）

| 主题 | 唯一入口（canonical） | 深入参考 |
|---|---|---|
| 阶段执行 | `playbooks/modeling.md` / `coding.md` / `writing.md` | `references/roles/*.md` |
| 门禁 / 时间 / 导出 | `playbooks/gates.md` | `references/roles/指导教师说明.md`、`references/交付与截止时间协议.md`、`references/终稿导出与交付冻结.md`、`tools/review/SKILL.md` |
| 写作方法（反防御 / 去报告化） | `references/论文叙事/论文叙事方法论.md` | `反防御写作.md`、`去报告化.md`、`自查清单.md` |
| 反 AI 味 / 语言风格 | `playbooks/writing.md`（反 AI 味核心） | `references/roles/论文手说明.md`（去 AI 味写作指南 + 八、自查清单）、`references/英文化工作流.md` |
| Summary | `references/摘要写作/摘要写作方法论.md` | `templates.md` / `mistakes.md` / `checklist.md` / `example.md` / `Summary语料.md` |
| 论文模板 / 排版 | `references/美赛论文模板.md` | `references/美赛论文排版规范.md` |
| 常见错误 | `references/常见错误与避坑指南.md` | — |
| 英文化 | `references/英文化工作流.md` | — |
| 模型 / 算法 | 模型自身能力 + `tools/paper_search`（文献） | `references/建模常见模式.md`（可选）；`文献阅读卡.md`；本 skill 不内置算法库 / 代码示例 |
| O 奖论文 | `references/Outstanding Thesis/MCM/标签索引.md` | `README.md`、`_summary_raw.txt` |
| 数据源 / 台账 | `tools/data_sources/SKILL.md` | `catalog.json`、`check_ledger.py`、台账模板 |
| 图表 / 示意图 | `tools/figure/SKILL.md` | `scripts/plot_style.py`、`scripts/figure_audit.py` |
| LaTeX 导出（A 线） | `tools/latex/SKILL.md` | `references/LaTeX模板-mcmthesis-2026.md` |
| Word 导出（B 线） | `tools/docx/SKILL.md` | `references/美赛论文排版规范.md` |
| AI 报告 | `references/AI使用报告/README.md` | `规范与红线.md`、`报告结构模板.md`、`一致性自检清单.md` |
| 论文搜索 | `tools/paper_search/SKILL.md` | OpenAlex / arXiv / CrossRef（免费；年份 / 排序 / DOI 核验；含读文献（三遍法 / 阅读卡 / 对比矩阵）；`tools/paper_search/references/search_strategy.md`） |
| PDF / Excel | `tools/pdf/SKILL.md`、`tools/xlsx/SKILL.md` | — |

## 关键原则

1. **官方规则优先**：本技能提供的年份数值（25 页、截止时间等）只是核验参考；与当届官方冲突时以官方为准并记录依据。
2. **阶段有门禁，角色可重叠**：三阶段各有产出与门禁；允许并行/提前起草，但不能跳过门禁。
3. **术语统一**：建模阶段的英文术语表是唯一依据，后续阶段必须沿用。
4. **必写核心不可省**：Assumptions（每条带 justification）、Model justification、Error / Sensitivity / Stability、Strengths & Weaknesses。
5. **摘要决定生死**：正文完成后最后写 Summary；一页内、含具体数值、突出最重要结论。
6. **论文是学术发布会，不是实验报告**：先找唯一卖点（headline strength），用一句话论证串起全文；Results 按 claim 组织、段落 claim-first、Introduction 漏斗；不写过程流水账（`references/论文叙事/`）。
7. **反防御写作（不等于夸大）**：不写 `unfortunately / merely / fails to / we could not / due to time constraints` 等自弱词；Weaknesses 写"适用边界"（条件 + 量化后果 + 缓解），不写自我否定；Conclusion 不临门自我否定；只改措辞与组织，**不改事实、不删影响结论的证据**。
8. **AI 合规披露**：使用 AI 时，门禁冻结即向 `ai_usage_log.md` 留痕；提交前落定正文引用与 `AI_Use_Report.md`，不得隐瞒或虚假声明。
9. **图表统一出版风且全英文**：`scripts/plot_style.py` 统一风格 + `scripts/figure_audit.py` 自检；默认单面板；多面板先分配证据角色（hero + 从属，不等分 2×2）；图内文字全英文、坐标轴带单位。
10. **语义角色固定、配色组可选、项目锁定**：语义不变，颜色由 `Palette` 决定；一篇论文只用一个配色组（写在 `figure_plan.md`）。
11. **Our Work 总体框架图是推荐约定，不是 COMAP 官方要求**：C–F / 多子问题 / 数据政策题强烈建议；A/B 纯机理题可用算法流程图替代；节点/连线可追溯到模型或代码。
12. **数据可追溯且来源可核验**：外部数据登记 `数据来源台账.md`；题目附件也要引用；拿不到数据就用假设 + 敏感性分析，禁止编造。
13. **证据是论证工具，不是结果仓库**：每张图/表承担一项论证职责；做了 ≠ 要写；正文只放支撑主线的证据。
14. **交接即冻结**：终审通过且用户要求后才导出终稿（LaTeX 或 Word 二选一）；转换完成即冻结 `paper.md`，此后只改所选线路的源文件。
16. **多 agent 是可选加速**：文献扇出 / 独立验证 / 多视角审查可用子代理；主线写作与最终选择留在一个主 agent；不投票、不并行写正文；契约见 `references/多agent协作指南.md`。
15. **建模先给三档方案**：搜集文献 / 算法 / 模型后，产出 **保守 / 中庸（默认推荐）/ 创新** 三档方案（每档含可核验文献 DOI、可行性、验证与风险；创新档给回退），**交用户选择**并记录 Selected；未回复默认中庸；未选两档作为 Model Justification 的候选对比（见 `playbooks/modeling.md` §3.5）。

## 典型使用场景

- "帮我做这道美赛题"
- "分析这道 MCM 题目用什么模型"
- "帮我写美赛论文 / 英文建模论文"
- "这道 MCM C 题怎么用Python求解"
- "帮我完善美赛论文、打磨 Summary Sheet"
- "帮我写 Report on Use of AI"
