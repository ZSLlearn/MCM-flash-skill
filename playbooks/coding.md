# 代码实现阶段（编程手）· 默认执行手册

> **入口规则**：本文件是编程阶段的默认阅读。细节按需打开：
> `references/roles/编程手说明.md`（流程、代码要求、算法正确性自检）、
> `tools/figure/SKILL.md`（选图 / 面板 / 自检 / 导出）、`scripts/plot_style.py`（统一样式）、
> `scripts/figure_audit.py`（图表自检）、`tools/data_sources/SKILL.md`（外部数据）。
> **冲突时**：官方当届规则 > 本文件 > `references/roles/编程手说明.md`。

## 目标（产出到 `PROJECT_ROOT`）

> **每完成一步，在 `project_state.md` 的 `阶段记录` 追加一行**；Hard steps（H0–H10）见 `SKILL.md`。

- `qN_solve.py`（每问一个求解脚本）
- `results/`（CSV 结果）
- `figures/`（PNG + 可编辑源）
- `README.md`（运行方式、依赖、随机种子、结果→claim 对应）
- 更新 `project_state.md`（阶段、剩余时间、门禁状态）

## 步骤

### 0. 先对齐

- 读 `project_state.md` 的 claim 表与 `figure_plan.md`：**每张图对应一条 claim**；没有 claim 的图不画。
- 读 `references/roles/编程手说明.md` 的"数据只读 / 结果输出"约定。

### 1. 写求解代码

- `qN_solve.py` 读 `data/`（**只读**）→ 求解 → 写 `results/qN_*.csv`。
- 固定随机种子；非确定性算法报告多次运行的离散度。
- 结果文件不得含 NaN / Inf；数值可追溯（论文中的每个数都要能在这里找到）。

### 1.5 算法正确性自检（必做）

- **与报告一致**：公式 / 目标 / 约束 / 单位 / 时间粒度与 `题目分析报告.md §2.1/2.5` 一致；有出入回建模手确认。
- **与文献一致**：对照 `文献阅读卡.md` / 原始文献（DOI）确认定义、假设与参数含义。
- **求解器状态**：记录 `optimal / feasible / infeasible / unbounded`；不可行/无界必须报错，不得静默出数；有对偶间隙/残差则记录。
- **量纲/边界**：单位换算、非负/上限、守恒（能量/流量/库存）、总量核对。
- **已知特例/小规模**：与解析解、已知结论、基线或缩小实例对照。
- **测试/断言**：关键不变量写成 assert / 小测试；不把网上或论文示例代码当正确性依据。

### 2. 出图

- 先读 `tools/figure/SKILL.md` 的"面板与拆图原则"；配色 / 语义角色见 `tools/figure/references/design/semantic_colors.md`。
- 用 `scripts/plot_style.py`（`Palette:` 来自 `figure_plan.md`，全文只锁定一组）；默认**单面板**。
- 图内文字**全英文**；坐标轴带单位；图内**不写 Figure 号/标题**（图题由论文手在图下方写）。
- 多面板：先分配证据角色（setup / 主证据 / 对照 / 消融 / 分层 / 正交验证 / 扰动 / 边界 / 机理），hero + 从属的不等分布局；禁止等分 2×2。
- **Our Work 总体框架图**（本 skill 推荐约定，非 COMAP 官方要求）：C–F / 多子问题 / 数据政策题强烈建议；A/B 纯机理题可用算法流程图替代。覆盖"输入 → 数据/假设 → 各子问题模型 → 结果 → 验证 → 结论/建议"。
  - 低–中密度：`render_mermaid.py --template our_work` → `.mmd` + `.svg` + `.png`
  - 高密度：`render_html.py --template architecture` → `.html` + `.pdf` + `.png`

### 3. 写 README.md

- 运行方式 / 环境 / 随机种子 / 输出文件。
- **结果 → claim 对应表**：每个结果文件与图标注支撑哪条 claim（与 `figure_plan.md` 一致）。

**可选独立验证（多 agent）**：结果验证 / 复现适合按 `references/多agent协作指南.md` B 模式做盲复算——子 agent 只拿 `results/` 与代码（不给论文结论），独立重算关键数字；无子代理时用独立验证脚本 + `check_review.py`。

### 4. 自检

```bash
python <SKILL_ROOT>/scripts/figure_audit.py <项目目录> \
  --plan <项目目录>/figure_plan.md [--require-our-work --require-plan]
```

（或按 `tools/figure/SKILL.md` 使用 `check_figure.py` / `validate_figure.py`。）

### 5. 门禁

```bash
python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage programming --project <项目目录> [--rerun]
```

- **Full**：再启动独立审查 agent（`math-reviewer`，提示词见 `tools/review/审查agent提示词模板.md`）。
- **Sprint**：自查本手册 + `references/论文叙事/自查清单.md` 的 N 组（claim 与证据对齐）。
- FAIL 必须修；WARN 由审查 agent / 人工确认。通过后向 `ai_usage_log.md` 留痕。

## 必须遵守

- 题目附件只读，绝不修改原数据。
- 误差 / 灵敏度 / 稳定性三类图都要有（对应 Validation 三件套）。
- 结果文件可解析、非空、数值有限。
- 图内不得出现中文；文件名用英文；坐标轴带单位。
- 证据是论证工具，不是结果仓库：不承担论证职责的图不画。

## 交接给论文手

- `results/`（数值来源）
- `figures/`（图 + 图题所需信息）
- `README.md`（结果→claim 对应）
- `figure_plan.md`
- `project_state.md`（更新 claim 表）

## 常见坑

- 代码不运行就交结果 → 先跑通再写论文。
- 求解失败（infeasible/unbounded/未收敛）却继续用旧结果 → 必须报错 / 修模型。
- 图表中文 / 无单位 / 标题写在图内 → 重出图。
- 一次贴全部源码进正文 → 附录只放核心片段/伪代码（也占 25 页）。
- 详见 `references/常见错误与避坑指南.md` 代码实现阶段。
