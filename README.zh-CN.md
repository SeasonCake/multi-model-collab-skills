# multi-model-collab-skills

[English](./README.md) · [安装指南 (EN)](./INSTALL.md) · [脱敏实战案例集](./docs/CASE-STUDIES.zh-CN.md) · [公开研究依据 (EN)](./docs/EMPIRICAL-BASIS.md) · [虚构端到端示例 (EN)](./examples/synthetic-two-stage-walkthrough.md)

![multi-model-collab-skills banner — Bounded Review, Lean Rules, Portable Skills](docs/images/hero-banner.jpg)

一套**跨宿主、去模型绑定的 [Agent Skills](https://agentskills.io/specification) 开源套件**，专注**多模型协作与轻量化规则治理**——受公开多代理研究启发，并沉淀自跨 Claude、GPT、Gemini、DeepSeek 工作流的脱敏实战观察。

许多多 Agent 系统翻车，原因并非模型能力不足，而是结构问题：无上限复审死循环、多模型同时改主树互相踩脚、臃肿的上下文文件，或把主动行为规则塞进了没人点开的二级目录。本仓库同时提供两种用法：**装上就能用的原生 Skill（直接给鱼）**，以及**带你逐阶段设计自己协作体系的互动工作坊 Skill（授人以渔）**。

---

## 直接给鱼 vs. 授人以渔

![Two ways to use this kit: Give a Fish drop-in skills vs Teach to Fish design workshop, atop 3-tier progressive disclosure](docs/images/fish-vs-fishing-tiers.jpg)

| 模式 | Skill | 核心能力 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **直接给鱼** *（开箱即用）* | [`multi-model-collab`](skills/multi-model-collab/SKILL.md) | 主树单主控、两阶段有界盲审、自足 worker brief 与内置异步文件信箱脚本 | 派发只读评审、盲审小组、跨 IDE/CLI 窗口交接、拆分并行子代理 |
| **直接给鱼** *（开箱即用）* | [`rule-governance`](skills/rule-governance/SKILL.md) | 删行测试、三级渐进披露、正向动作优先表述、限定词保护与新窗抽测 | 审计或瘦身 `AGENTS.md` / `CLAUDE.md` / `GEMINI.md`、技能触发词、工具索引与记忆 |
| **授人以渔** *（互动工作坊）* | [`collab-architect`](skills/collab-architect/SKILL.md) | 分阶段诊断瓶颈、选最小可行拓扑、共创极简契约、消融清单与反例练习 | 从零搭建多模型协作流、重设角色/交接、理解*为什么*精简规则优于禁令墙 |

作为跨宿主便携约定，所有 `SKILL.md` 的 YAML frontmatter **仅保留 `name` 与 `description`**（Agent Skills 规范亦允许可选字段），使用英文编写以兼顾跨模型一致性与 token 效率，正文字数控制在 ~780–950 词，除硬安全底线外 `never / always / must` 密度接近零。

---

## 核心方法论：两阶段有界盲审

![Two-stage bounded review diagram: Neutral Brief to blind Model A/B/C booths, merged draft with scissors trim, single 1x pre-apply check, Apply Once](docs/images/two-stage-review.jpg)

```mermaid
flowchart LR
    A["同一份中性简报<br/>（用户原话 + 客观事实）"] --> B1["模型 A（盲审）<br/>只读"]
    A --> B2["模型 B（盲审）<br/>只读"]
    A --> B3["模型 C（盲审）<br/>只读"]
    B1 --> C["当前主控<br/>合并为 1 份最小候选 diff<br/>+ 删行精简"]
    B2 --> C
    B3 --> C
    C --> D{"可选 Stage 2<br/>1 位评审在落盘前<br/>核对合并草案"}
    D -->|"APPROVE / 微调"| E["一次落盘<br/>+ 静态与行为校验"]
```

- **Stage 1 独立盲审**：各评审在隔离环境下查看同一份中性事实，降低受他人结论锚定的风险。
- **内置减法机制**：每份简报必问 *“在不丢失必要行为的前提下，还能删掉、合并或简化什么？”*
- **Stage 2 落盘前复核**：在**修改线上文件之前**核对合并草案（5 轮治理评审 + 1 轮独立技能自审 = 6/6 均拦下真实合成缺陷）。完整**虚构**端到端演练见 [synthetic-two-stage-walkthrough.md](./examples/synthetic-two-stage-walkthrough.md)。

---

## 研究与实战背景

公开研究为设计提供方向启发；轮次上限与信箱交接等具体做法来自一线实战观察。

- **公开研究（[完整摘要与边界](docs/EMPIRICAL-BASIS.md)）**：260 组受控实验中，相对单代理基线的极端变化区间为 `+80.8%` 到 `−70.0%`（[arXiv:2512.08296](https://arxiv.org/abs/2512.08296)）；基于 `1,600+` 条轨迹的 `14` 类失败模式分类法（[MAST, arXiv:2503.13657](https://arxiv.org/abs/2503.13657)）；仓库上下文文件平均推高推理成本 `>20%` 且总体未提升任务成功率（[arXiv:2602.11988](https://arxiv.org/abs/2602.11988)）；以**普通对话**为分母时，orchestrator-worker 约 `~15×` token、单自主代理约 `~4×`（[Anthropic](https://www.anthropic.com/research/multi-agent-research-system)）。
- **脱敏实战案例（[规范指标与边界见 CASE-STUDIES.zh-CN.md](docs/CASE-STUDIES.zh-CN.md)）**：9 组一线观察，覆盖旗舰巡检 `93%` 空转、低配额告警后改标 `FAIL`、169 词“单行怪兽”、反禁令文档禁用词密度反差（`never`/`do not`）、Tier 2 与 worker `0%` 读取率、无上限复审死循环、带边界标注的 `n=1` 压缩词例、纯视觉静态评审盲区，以及“模型批判会”式画像导致擅自缩水/改派作者显式指派。

---

## 快速上手

安装目录**取决于你使用的宿主**（Codex CLI 及兼容宿主常用 `.agents/skills/`，Claude Code 使用 `.claude/skills/`，完整说明见 [INSTALL.md](./INSTALL.md)）：

```bash
# macOS / Linux（以读取 .agents/skills/ 的宿主为例）
TARGET_REPO="/path/to/your-repo"
mkdir -p "$TARGET_REPO/.agents/skills"
cp -R skills/* "$TARGET_REPO/.agents/skills/"
```

```powershell
# Windows PowerShell
$TargetRepo = "path\to\your-repo"
New-Item -ItemType Directory -Force "$TargetRepo\.agents\skills" | Out-Null
Copy-Item -Recurse -Force skills\* "$TargetRepo\.agents\skills\"
```

调用示例：

```text
# 直接给鱼 — 跑一次有界跨模型盲审
用 multi-model-collab 对这次认证 token 刷新的 diff 做一轮只读盲审，
保持评审隔离并附上删行测试问题。

# 直接给鱼 — 给现有 Agent 规范瘦身
用 rule-governance 审计我们的 AGENTS.md 和 skills/，清理冗余、重复角色和过多禁令，
同时保留所有安全底线。

# 授人以渔 — 从零设计自己的协作流
用 collab-architect 帮我为个人项目设计最小可行多模型协作方案。
我手头有两个模型 CLI，主要痛点是模型容易做未请求的重构。
```

---

## 仓库结构与本地校验

```text
skills/
├── multi-model-collab/
│   ├── SKILL.md
│   ├── scripts/inbox_note.py          # 内置异步文件信箱 CLI（send / list / read / archive）
│   ├── references/{failure-modes,host-adapters}.md
│   └── templates/{blind-review-brief,stage2-verify-brief,handoff-note,worker-brief}.md
├── rule-governance/
│   ├── SKILL.md
│   └── references/principles-and-cases.md
└── collab-architect/
    ├── SKILL.md
    ├── references/{topology-matrix,ablation-guide,case-workshop}.md
    └── templates/{AGENTS.starter,role-matrix.template}.md
scripts/                               # 源仓库校验脚本（仅复制 skills/ 时不包含）
├── verify.py                          # 校验 frontmatter 子集、字数与 never/always/must 密度、链接、LF/BOM
└── privacy_check.py                   # 脱敏正则扫描（仅输出路径/行号/规则 ID，支持 --extra-terms-file）
```

在源仓库目录一键校验（仅需 Python 3.10+ 标准库）：

```bash
python scripts/verify.py
python scripts/privacy_check.py
```

---

## 姊妹仓库与协议

- 如果需要**单代理证据核验、浏览器回读、CLI 契约评审类 skill**，欢迎参考 [`SeasonCake/evidence-first-agent-skills`](https://github.com/SeasonCake/evidence-first-agent-skills)。
- **现身说法**：本仓库自身跨越三大模型家族起草并独立盲审（配合落盘前合并草案复核），配套概念配图，并通过 `verify.py` 与 `privacy_check.py` 自动门禁校验。
- 采用 [MIT License](./LICENSE) 开源。
