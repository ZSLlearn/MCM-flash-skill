# 门禁与交付协议（gates）· 默认执行手册

> **入口规则**：本文件是门禁 / 时间管理 / 终稿导出的默认阅读。
> 细节见 `references/roles/指导教师说明.md`（时机1–6）、`references/交付与截止时间协议.md`、
> `references/终稿导出与交付冻结.md`、`tools/review/SKILL.md`。
> **冲突时**：官方当届规则 > 本文件 > `references/roles/指导教师说明.md`。

## 一、门禁三步（缺一不可）

> **Full 档可选多视角审查**：2–3 个独立 agent 各审一个 lens（证据/数值一致性、文献/引用可核验性、COMAP 合规 + 叙事/反 AI 味），主 agent 按证据合并、**不投票**；Sprint / Emergency 保持单审查或自查。契约见 `references/多agent协作指南.md` C 模式。

> **先过 Hard steps**：`SKILL.md` 的 H0–H10 每一步都要做（完成即在 `project_state.md` 的 `阶段记录` 追加一行）。
> 跳过步骤 = 门禁不通过；`check_review.py` 能查到的步骤（H1/H2/H3/H4/H5/H9）会在报告里出现 WARN/FAIL。

1. **自动检查**（可验证项）
   ```bash
   python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage <modeling|programming|paper> --project <项目目录> [--json]
   ```
2. **独立审查**（证据化判断）
   - Full 档：用 Agent 工具启动 `subagent_type: math-reviewer`，prompt 用 `tools/review/审查agent提示词模板.md`（填 `<STAGE>` / `<PROJECT_ROOT>` / `<SKILL_ROOT>` / `<AUTO_REPORT>` / `<PROBLEM_LETTER>` / `<OFFICIAL_RULES>`）。
   - 审查 agent **只读**被审产物 + 自动检查报告；不读角色文档 / 过程记录 / 团队解释。
3. **汇总结论**
   - FAIL 必须修；WARN 由审查 agent / 人工确认；
   - 通过即向 `PROJECT_ROOT/ai_usage_log.md` 追加留痕（字段见 `references/AI使用报告/报告结构模板.md`）。

## 二、时间档位（先看剩余时间，再决定怎么跑）

| 档位 | 何时 | 门禁怎么跑 |
|---|---|---|
| **Full** | 距截止 > 36 h | 三个门禁都跑：自动检查 + 独立审查 agent；建模 / 编程 / 论文都做 |
| **Sprint** | 距截止 6–36 h | 自动检查 + 论文手/建模手自查清单；**独立审查只保留论文阶段**（时间允许再加编程阶段） |
| **Emergency** | 距截止 < 6 h | 只跑自动检查修 FAIL + 人工核对官方硬约束；不再跑 subagent；保一个可提交版本 |

> 档位写进 `project_state.md`；每次更新剩余时间时重选档位。
> 时间锚点（内容冻结 / 最迟安全导出）见 `references/交付与截止时间协议.md`。

## 三、FAIL / WARN 的口径（避免"为过检查而注水"）

- **FAIL = 官方硬约束 + 诚信 + 阶段产物缺失**
  - 官方：英文（无中文残留）、页数上限（估算 >30 页）、必写内容缺失、AI 披露不一致；
  - 诚信：引用的图片不存在、数值不可追溯、结果含 NaN/Inf、参考文献疑似编造；
  - 过程：本阶段必产出物缺失。
- **WARN = 质量判断**
  - Summary 数值数量、References 条数（≥5 是 skill 质量门槛，不是 COMAP 硬规则）、
    防御词 / 过程流水账 / 图先行段落、反 AI 味词频、页数估算 25–30 等。
  - WARN 不是判决：由审查 agent / 人工判断，不要为了消 WARN 编数字或凑文献。

> 自动检查是**线索**，不是判决；语义问题（结果是否自洽、claim 是否与证据对齐、Weaknesses 是否写成适用边界）由审查 agent 取证判断。

## 四、各阶段门禁要点

| 阶段 | 自动检查看什么 | 审查 agent 看什么（证据化） |
|---|---|---|
| modeling | 题目分析报告 / 术语表格 / 数据 / 数据来源 / Figure Plan / Narrative Spine | 模型 justification 是否真、假设是否每条有理由、数据来源是否权威、claim 是否有证据 |
| programming | results / figures / 脚本 / README / figure_audit | 数值量级是否合理、结果解读是否自洽、误差/灵敏度/稳定性是否有量化结论、图是否支撑结论 |
| paper | Summary / 必写章节 / 参考文献 / 英文合规 / 页数估算 / 图表引用 / 数值可追溯 / 反防御与去报告化启发式 | Summary 一页是否讲清；Weaknesses 是否真缺点且是边界写法；Results 是否按 claim 组织；反防御 / 报告腔；原创性 |

## 五、终稿导出（终审通过 + AI 报告就绪 + 用户明确要求）

两条线二选一（**不要在未要求时提前转换**）：

- **A 线 LaTeX → PDF**：`tools/latex/scripts/md_to_latex.py convert ... --template mcmthesis --ai-report AI_Use_Report.md`
  → `latex_paper.py build` → `validate --max-pages 25` → `merge` → `<控制号>.pdf`
- **B 线 Word**：`tools/docx/scripts/md_to_docx.py convert ... --ai-report AI_Use_Report.md`
  → `paper_format.py validate --contest mcm-icm` → 用户在 Word 中确认并另存 PDF

> **交接即冻结**：转换完成即冻结 `paper.md`；之后改动只进所选线路的源文件并重新校验。
> 确实要回改 Markdown：显式声明"解冻" → 重跑论文门禁 → 重新导出。
> 完整命令序列与常见阻塞见 `references/终稿导出与交付冻结.md`。

## 六、最低可提交路径（任何时候都要有一个）

- [ ] `paper.md` 有 Summary Sheet（≤1 页）+ 每问数值结论 + 必写四件事
- [ ] 全文英文、无身份信息、页眉 `Team # <控制号>`（导出时自动加）
- [ ] ≤25 页（导出后核对）
- [ ] References 有引用来源 + 若使用 AI：行内引用 + 工具条目 + `AI_Use_Report.md`
- [ ] 一个已经跑通的导出产物（Checkpoint V1）

## 七、时间锚点（内部，不是官方）

- 内容冻结：截止前约 12 h（之后只做合规 / 排版 / 导出）
- 最迟安全导出：截止前约 4 h（留出 Word / LaTeX / PDF 校验时间）
- 详见 `references/交付与截止时间协议.md`。
