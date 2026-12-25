# 建模分析阶段（建模手）· 默认执行手册

> **入口规则**：本文件是建模阶段的默认阅读。只在需要细节时再打开：
> `references/roles/建模手说明.md`（完整角色说明：工具用法、算法库、模板、常见坑）、
> `assets/README.md`（算法速查）、`references/建模常见模式.md`（模型组合）、
> `references/Outstanding Thesis/MCM/标签索引.md`（O 奖论文）、
> `references/论文叙事/论文叙事方法论.md` §2（Narrative Spine 写法）。
> **冲突时**：官方当届规则 > 本文件 > `references/roles/建模手说明.md`。

## 目标（本阶段只做这些）

> **每完成一步，在 `project_state.md` 的 `阶段记录` 追加一行**（`- [时间] [modeling] 完成 H1 O 奖调研` …）。
> Hard steps（H0–H10）见 `SKILL.md`；本手册覆盖 H0–H6。

产出到 `PROJECT_ROOT`：

1. `题目分析报告.md`（含 `§8 Narrative Spine`）
2. `术语表格.md`（英文术语 + 符号 + 单位）
3. `数据来源台账.md`（使用外部数据时）
4. `figure_plan.md`（含 Figure 1 Our Work 规划、`Palette:`）
5. `project_state.md`（从 `SKILL_ROOT/project_state.template.md` 复制并填写）

**不写求解代码。**

## 步骤

### 0. 规则与时间（先做，2 分钟）

- 确认当届官方规则（页数 / 截止时间与时区 / AI 政策 / 特殊交付物）；未确认项标"待核验"。
- 读 `references/交付与截止时间协议.md` 的锚点；在 `project_state.md` 写剩余时间与档位（Full / Sprint / Emergency，见 `playbooks/gates.md`）。
- 读 `references/roles/指导教师说明.md` 的"时机1"（思路启发 / 避坑），或直接读 `references/常见错误与避坑指南.md` 的建模阶段部分。

### 1. O 奖调研（必做，限时）

- 打开 `references/Outstanding Thesis/MCM/标签索引.md`，按题号找 1–2 篇同题型 O 奖论文。
- 只学：章节骨架、开场方式（problem + contribution）、Results 的 claim 组织、收束方式。**不照抄**。
- 记到 `PROJECT_ROOT/优秀论文调研笔记.md`。

### 2. 读题与界定

- 用自己的话重述题目；列出子问题与交付物。
- 写下 **scope decisions**（时间跨度、空间范围、指标口径）——这就是后续 Assumptions 的来源。

### 3. 模型选择（美赛核心）

- 先搜集：`assets/README.md`、`references/建模常见模式.md` 是**速查起点，不是白名单**；同时用 `tools/paper_search`：OpenAlex（默认 / 广泛；可 `--year-from` + `--sort`）、arXiv（`arxiv_search.py`，近 1–2 年新预印本）、CrossRef（`crossref_search.py`，免费回退 + DOI 复核）；策略见 `tools/paper_search/references/search_strategy.md`。
- 引用前用 `--doi` 复核；每档至少 1 条近 5 年（创新档优先近 3 年）。
- 列候选；写 `2.1 Justification of Model Choice`：
  - 每个候选的适用性 / 代价；
  - 为什么本题的数据规模 / 机理 / 约束选它；
  - **拒绝为复杂而复杂**；经典可解释优先。

### 3.5 三档方案（创新 / 中庸 / 保守）→ 用户选择（必做）

- 产出三档方案卡，写进 `题目分析报告.md §2.5`（同时写 `project_state.md §3.5`）：
  **保守**（成熟经典 / 低风险）/ **中庸（默认推荐）**（经典 + 一处改进）/ **创新**（新机制或新组合，需文献 + 数据 + 回退）。
- 每档必须写全：模型 / 算法（2–4 个）、文献（≥1 篇 APA + DOI，不编造）、数据 / 假设、
  可行性（耗时 / 驾驭）、验证方案（误差 / 灵敏度 / 稳定性）、预期得分点与风险、页数预算；创新档另给回退条件。
- 每档可用库外文献方法；创新档鼓励近 3–5 年文献的新方法 / 新组合（写 DOI + 为什么适合本题）；**不要为命中资源库改模型名**。
- **停下来问用户选一档**（AskUserQuestion 或直接问）；把 Selected / By / Date / 理由写回报告与 project_state。
- 用户未回复或临近截止：**默认中庸**，记录 `default (no user response)`；不得擅自选创新。
- 未选的两档留作论文 Model Justification 的候选对比。

### 3.6 读文献（不只是搜）

- 按 `tools/paper_search/references/reading_and_analysis.md` 的三遍法读候选方法（Pass 1 筛选 → Pass 2 方法理解 → Pass 3 只对选中 / 创新档精读）。
- 产出 `PROJECT_ROOT/文献阅读卡.md`（模板 `tools/paper_search/templates/文献阅读卡.md`）：方法卡 + 方法对比矩阵 + 迁移差异；读到什么程度要标（abstract / method / full）。
- 三档方案的"文献"列写**方法要点 + 适配点**，不只贴 DOI；把迁移差异写进 `题目分析报告.md §2.4`。
- 只引用读过的（abstract-only 要标注）；找不到全文就换一篇，不编造。

### 4. 算法设计

- 求解步骤 / 流程；评价指标（含单位）；关键参数及范围（为敏感性分析留参数表）。

### 5. 术语规范

- `术语表格.md`：英文唯一写法、缩写、符号、单位；有量纲必须写单位。
- 后续阶段（图标签、论文）一律用这里的英文。

### 6. 数据

- 题目附件优先；不足时用 `tools/data_sources/SKILL.md` 检索。
- 外部数据登记 `数据来源台账.md`：Dataset / URL / Access date / Version / License / Citation。
- 拿不到就写假设 + 敏感性分析；**禁止编造**。

### 7. Narrative Spine（叙事主线）

在 `题目分析报告.md §8` 与 `project_state.md` 写：

- **一句话论证**：`We show that [claim] by [model], supported by [main result + figure], valid under [scope].`
- **headline strength**：如果评委只记一句，是哪句（只选一个）。
- **Claim–Evidence–Boundary 表**：claim → 图 / 表 / 结果文件 → 边界（在哪成立 / 在哪失效）。
- 每问各一句 claim。
- 没有证据的 claim 要么在 Figure Plan / Validation Plan 安排证据，要么删。

> 写法见 `references/论文叙事/论文叙事方法论.md` §2；论文手在结果出来后可以修订，并在该节注明 `revised by paper writer: ...`。

## 必产出清单（门禁会查）

| 文件 | 要求 |
|---|---|
| `题目分析报告.md` | 含 1 Problem Analysis / 2 Model Selection（2.1 Justification 有实质内容 + 2.5 三档方案与用户选择 Selected）/ 3 Algorithm Design / 4 Data Requirements / 5 Validation Plan（error + sensitivity + stability）/ 6 Implementation Requirements（含 6.4 Figure Plan）/ 8 Narrative Spine |
| `术语表格.md` | 5 个必需章节；英文术语；符号有 Unit 列 |
| `数据来源台账.md` | 有外部数据时必建；含 Dataset/URL/Access date/License/Citation |
| `figure_plan.md` | 每图：Figure 号、子问题、**要捍卫的 claim**、类型、面板角色、源数据；`Palette:` 锁定一组；规划 Figure 1 Our Work |
| `project_state.md` | 阶段、剩余时间、headline claim、claim 表、页数预算、门禁状态 |

## 门禁

1. 自动检查：`python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage modeling --project <项目目录>`
2. 按 `playbooks/gates.md` 的档位：**Full** → 启动独立审查 agent（`math-reviewer`，提示词见 `tools/review/审查agent提示词模板.md`）；**Sprint** → 自查本手册清单 + `references/论文叙事/自查清单.md` 相关项。
3. 汇总：FAIL 必须修；WARN 由审查 agent / 人工确认。
4. 通过即向 `PROJECT_ROOT/ai_usage_log.md` 留痕（字段见 `references/AI使用报告/报告结构模板.md`）。

## 交接给编程手

- `题目分析报告.md`（模型、算法、指标、参数）
- `术语表格.md`
- `figure_plan.md`（每张图要捍卫的 claim）
- `数据来源台账.md`
- `project_state.md`（claim 表）

## 常见坑

- 模型选择只写"大家都用" → 必须写候选对比 + 本题约束。
- 假设只列不证 → 每条 assumption + justification + 影响上界。
- 数据来源写 "public data" → 点名机构 / 数据集 / 访问日期。
- 为了显得高级堆模型 → 美赛评委更看重 justification 与可解释性。
- 只给一个方案 / 不问用户就选创新 → 三档方案（保守 / 中庸 / 创新）交用户选，未回复默认中庸；创新档必须给回退。
- 方案卡缺文献（无 DOI）或编文献 → 每档至少 1 条可核验来源，查不到写"暂无"。
- 为了命中资源库而只选库内模型 / 改模型名 → 资源库是速查起点不是白名单；文献方法（DOI + 本题 justification）同样可用。
- 详见 `references/常见错误与避坑指南.md` 建模分析阶段。
