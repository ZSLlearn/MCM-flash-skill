---
name: project_state
description: 每次解题一份的运行时状态文件（跨阶段、抗上下文压缩）。复制到 PROJECT_ROOT/project_state.md 后填写。
---

# Project State — MCM/ICM 2027 Problem [X] (Team #______)

> 用法：把本模板复制到 `PROJECT_ROOT/project_state.md`。
> **每个阶段开始先读它，阶段结束更新它**；上下文被压缩/换阶段后，以本文件为准。
> 更新时保留历史（追加 `## 阶段记录` 行），不要覆盖关键决策。

## 1. 基本信息

- Problem: MCM/ICM 20XX Problem [A–F]
- Team #: ______
- Deadline (with timezone): ______
- Remaining time: ______ h（每次更新）
- Current stage: modeling / coding / writing / export
- Gate level: Full / Sprint / Emergency（规则见 `playbooks/gates.md`）

## 2. 官方规则核验

| 项 | 值 | 来源 / 核验日期 |
|---|---|---|
| 页数上限 | ≤ 25 页（以当届为准） | |
| 截止时间与时区 | | |
| AI 政策 | | |
| 特殊交付物（memo / letter / policy brief） | | |

## 3. Narrative Spine（叙事主线）

**One-sentence argument:**
We show that [claim] by [model / approach], supported by [main result + figure], valid under [scope].

**Headline strength:**
[如果评委只记一句，应该是哪句]

**Per-question claims:**
- Q1: ...
- Q2: ...
- Q3: ...

**Claim–Evidence–Boundary 表**

| # | Claim（一句话） | Evidence（图/表/结果文件/数值） | Boundary（在哪成立 / 在哪失效） |
|---|---|---|---|
| C1 | | | |
| C2 | | | |
| C3 | | | |

> 修订记录：`revised by [role] on [date]: ...`

## 3.5 方案选择（创新 / 中庸 / 保守）

| 档位 | 方案名 | 模型 / 算法 | 文献（DOI） | 主要风险 | 预算页数 |
|---|---|---|---|---|---|
| 保守 | | | | | |
| 中庸（默认推荐） | | | | | |
| 创新 | | | | | |

- **Selected:** [保守 / 中庸 / 创新]
- **By / Date:** [用户 / YYYY-MM-DD]
- **理由:** [...]
- **回退（若创新）:** [什么条件下回退到哪档]

## 4. 页数预算（25 页）

| 部分 | 预算页数 | 实际页数 |
|---|---|---|
| Summary Sheet | 1 | |
| Introduction / Assumptions / Notation | 2–3 | |
| Model Development | 10–14 | |
| Results | 4–8 | |
| Validation | 2–3 | |
| Strengths & Weaknesses + Conclusion | 1–2 | |
| References | 0.5–1 | |
| Appendix | 1–3 | |

## 5. 关键决策（scope decisions / 取舍）

- [ ] ...
- [ ] ...

## 6. 门禁状态

| 阶段 | 自动检查 | 独立审查 | 结论 | 留痕 |
|---|---|---|---|---|
| modeling | | | | |
| programming | | | | |
| paper | | | | |

## 7. 产物索引

| 文件 | 状态 | 备注 |
|---|---|---|
| 题目分析报告.md | | |
| 术语表格.md | | |
| 数据来源台账.md | | |
| figure_plan.md | | |
| qN_solve.py | | |
| results/ | | |
| figures/ | | |
| README.md | | |
| paper.md | | |
| ai_usage_log.md | | |
| AI_Use_Report.md | | |

## 8. 阶段记录（追加）

- [YYYY-MM-DD HH:MM] [stage] ...
