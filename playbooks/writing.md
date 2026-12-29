# 论文撰写阶段（论文手）· 默认执行手册

> **入口规则**：本文件是写作阶段的默认阅读。按需打开：
> `references/美赛论文模板.md`（章节骨架）、`references/论文叙事/`（反防御 + 去报告化）、
> `references/摘要写作/摘要写作方法论.md`（Summary）、`references/英文化工作流.md`（中文素材兜底）、
> `references/roles/论文手说明.md`（完整角色说明：写作技巧、反 AI 味、格式细节）。
> **冲突时**：官方当届规则 > 事实/诚信 > COMAP 必写内容 > 反防御/叙事 > 风格偏好 > 本文件 > 角色说明。

## 目标

> **每完成一步，在 `project_state.md` 的 `阶段记录` 追加一行**；Hard steps（H0–H10）见 `SKILL.md`。

产出 `PROJECT_ROOT/paper.md`（正文英文，Markdown；含 Summary Sheet、正文、References、Appendix），
并更新 `project_state.md`。

## 一、写作前（必做，约 15 分钟）

1. 读 `project_state.md` 的 Narrative Spine 与 claim 表；核对 `results/` 与 `figures/`：
   - 每个 claim 是否有证据？没有证据的 claim 删掉或降级。
   - 每张图是否对应一条 claim？没有用途的图不进正文。
2. 写出 **一句话论证**（整篇 + 每问各一句）与 **headline strength**（只选一个）。
3. 定 **写作顺序**（不是阅读顺序）：
   1. 一句话论证 + Claim–Evidence–Boundary 表
   2. Results / Validation（先把证据摆齐）
   3. Introduction 与 Conclusion（围绕同一句话）
   4. Model Development / Assumptions / Notation（理由先行，公式在后）
   5. Summary Sheet 最后写
   > 允许先写 Introduction / Assumptions 占位，但 Results 出来后必须按上面的顺序回填与重写。

## 二、章节职责（每章回答一个读者问题）

| 章节 | 读者问题 | 本章要做的 |
|---|---|---|
| Summary | 这篇值不值得读？ | 问题界定 + 每问方法/数值 + 验证 + takeaway；**最后写、≤1 页** |
| Introduction | 为什么值得做、补了什么缺口？ | 漏斗：重要问题 → 具体困难 → 已有工作 → 明确缺口 → 我们的路线；前五句出现 problem + contribution |
| Assumptions | 这些简化会不会把题做没？ | 每条 = assumption + justification + 影响上界（scope decision，不是道歉） |
| Model Development | 为什么非这个模型不可？ | 候选对比 + 本题约束 → 数学形式 → 求解方法（理由先行，配方在后） |
| Results | 你看到了什么、凭什么信？ | **按 claim 组织**（不是实验时间顺序）；每小节一个 claim；段首句就是 claim |
| Validation | 结果经不经得起扰动？ | 误差 / 灵敏度 / 稳定性 = 置信度建设：先给通过项，再给边界 |
| Strengths & Weaknesses | 什么时候该用、什么时候不该用？ | 优势附依据；Weaknesses 写**适用边界**（条件 + 量化后果 + 缓解 + 适用范围） |
| Conclusion | 所以呢？ | 三问答案 + 最重要含义；**不引入新的自我否定** |

## 三、三条写作硬规则（微观）

1. **Claim-first**：段首句 = 本段 claim；图号放句中或句末。
   - ❌ `As shown in Figure 3, the convergence curves are plotted.`
   - ✅ `PSO reaches a usable solution in about 30 generations, 1.7% better than GA (Figure 3).`
2. **反防御**：不写 `unfortunately / merely / only achieves / fails to / we could not / due to time constraints / admittedly / we acknowledge`。
   - Weaknesses 用边界写法，不写"我们不行"；Conclusion 不临门自我否定。
   - **红线**：反防御只改措辞与组织，不改事实、不删影响结论的证据；claim 范围 ≤ 证据范围。
3. **去报告化**：不写 `we first ... then ... finally ...` 过程流水账；一段一个职能；方法段理由先行；
   动词按证据强度（show / suggest / may），无证据不写 prove / best / superior / first。

> 完整规则与示例见 `references/论文叙事/去报告化.md` 与 `反防御写作.md`；
> 逐项自检见 `references/论文叙事/自查清单.md`（N/D/M/P/F）。

### 反 AI 味核心（速查，默认读这一份就够）

**高频词 / 句式黑名单**（能换就换，全文尽量少）：

- `delve / underscore / pivotal / crucial / vital role / testament / ever-evolving / landscape of / realm of / seamless / cutting-edge / state-of-the-art / comprehensively / of great significance / broad application prospects`
- `leverage / utilize / synergy / holistic / closed-loop / paradigm shift / empower / unlock / actionable insights / transformative / game-changer`
- `Firstly / Secondly / Thirdly / Finally` 连用；`not only ... but also ...`；凑三点排比
- `it is worth noting that / it should be noted that / in conclusion`
- 模糊归因：`experts believe / studies suggest`（无出处）

**结构与节奏**：

- 能整段说清就不列点；连续 3 条以上无解释列表 → 合并成段落
- 每段开头句式不要雷同；短句长句交替
- 破折号每段 ≤ 1；正文少用粗体；无 emoji；引号不给普通词强调
- 一句一个信息；删填充（`in order to → to`、`due to the fact that → because`）
- 不要空洞万能结论（`broad application prospects` / `of great significance`）→ 换具体数字或具体场景

**新版 AI 味（NOAI 英文适配，详见 `references/roles/论文手说明.md` §九）**：

- 伪概念分层：`Approach A / Method B` 占位、`Let me say one thing first`、`There are two points`、`at its core`、`what really matters is` → 换成真实对象 + 证据
- 翻案句：`not X but Y` 全文 ≤1–2 次，Y 后面必须跟证据
- 自证句：`not to pad the paper / for completeness / we deliberately / shows that we understand` → 删
- 口号式升华：`paves the way / bridges the gap / from slogan to deployment / marks a new stage` → 换具体结果
- 格言体：连续 3 句 ≤10 词、段落以金句结尾 → 写成"判断 + 证据 + 条件"
- 试错编年史：`first tried A ... then B ... finally C` → 只写"为什么最终选它"
- 空转黑话：`leverage / synergy / closed-loop / paradigm shift / empower / unlock` → 换成可观察描述

**示范**：

```
❌ This paper delves into ... fully demonstrating ... and laying a solid foundation for future research.
✅ We solve the 50-city TSP with a GA; it converges in 100 generations to 1,234.5 km,
   15.3% shorter than the nearest-neighbour tour.
```

> 完整清单（英文写作版 + 终审自查）：`references/roles/论文手说明.md` 的「去 AI 味写作指南」（§一–§九）与「八、自查清单」。
> 机器检查：`check_review.py --stage paper` 的 `AI_TELLS` / `SEQ_TELLS` / `REVERSAL_TELLS`（WARN，线索不是判决）。

## 四、图表与公式

- 每张图 / 表必须在正文引用并解释（**claim + 关键数值 + 含义/边界**；通常 2–5 句，不为凑句数注水）。
- 图题在图下方 `Figure N: ...`，表题在表上方 `Table N: ...`；面板图在图题里用 (a)/(b) 指认角色。
- 公式后说明符号含义（或指向 Notation 表）；不连续堆公式；公式编号 `(1)(2)...`。
- 交叉引用：正文用 `Figure N` / `Table N` / `Section N` 的编号写法（导出 LaTeX 时自动变成可点击引用）；目录由模板自动生成、References 进目录；终稿合并后抽检目录项与图表/章节引用能跳转。
- 图内不写标题 / Figure 号（由你写图题）。
- 配色语义全文一致；图题写明颜色映射。

## 五、Summary Sheet（最后写）

- 先读 `references/摘要写作/摘要写作方法论.md`，按"起草 → 二次验证 → 定稿"执行；
- 篇幅目标 350–600 词（以排版后 **≤ 1 页**为准，按子问题数浮动）；3–6 个 Keywords，与正文术语一致；
- 公式清零、不重述题目、不放整表；
- 前两句同时出现 problem 与 contribution；收束句是 takeaway 或"适用边界 + 缓解"。

## 六、Drafting 与 Audit 分离（重要）

- **Drafting mode**：只读本手册 + 模板 + 1–2 个正面示例（如 `references/摘要写作/example.md`），
  **不要在起草时逐条对照清单**——清单用于审查，不用于生成。
- **Audit mode**：初稿完成后，**必须打开以下 4 个文件**（不要只凭记忆）逐项过：
  1. `references/论文叙事/自查清单.md`（N/D/M/P/F）
  2. `references/摘要写作/checklist.md`（Summary 专项）
  3. `references/roles/论文手说明.md` →「去 AI 味写作指南」+「八、自查清单」
  4. `references/常见错误与避坑指南.md` 的论文撰写阶段
- 然后跑：
  - `python <SKILL_ROOT>/tools/review/scripts/check_review.py --stage paper --project <项目目录>`
- 最后修：只改被点名的段落，不要整篇重写。

## 七、门禁与交接

- **Full**：自动检查 + 独立审查 agent（`math-reviewer`，提示词见 `tools/review/审查agent提示词模板.md`）。
- **Sprint**：自动检查 + 自查清单（无 subagent）。
- 终审通过 + AI 报告就绪 + 用户要求导出 → 按 `playbooks/gates.md` 走终稿导出；
  **交接即冻结** `paper.md`，之后只改所选线路的源文件。

## 常用参考

- 模板：`references/美赛论文模板.md`
- 叙事：`references/论文叙事/论文叙事方法论.md` → `反防御写作.md` / `去报告化.md` / `自查清单.md`
- Summary：`references/摘要写作/摘要写作方法论.md` + `templates.md` / `mistakes.md` / `checklist.md` / `example.md` / `Summary语料.md`
- 英文化：`references/英文化工作流.md`
- 排版：`references/美赛论文排版规范.md`
- 完整细节：`references/roles/论文手说明.md`
