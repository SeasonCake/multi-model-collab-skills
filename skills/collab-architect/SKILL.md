---
name: collab-architect
description: Runs an interactive workshop to design a minimal multi-model setup (topology, role matrix, starter AGENTS.md) from the author's real tools and pain points. Use when starting a multi-agent workflow, choosing or redesigning roles, handoffs, or review topology, or learning why lean rules work. Skip when running a review now (use multi-model-collab), auditing or slimming existing rule files (use rule-governance), or doing routine coding.
---

# Collaboration Architect (Teach-to-Fish Workshop)

Help the author build the **simplest collaboration system that actually solves their concrete bottleneck** — rather than copying a heavy multi-agent setup by default. Multi-agent overhead can raise token usage substantially and degrade tightly coupled sequential tasks, so every added role, file, or rule earns its place with evidence.

**Work one phase at a time:** end each phase with a short summary and a ranked recommendation, and wait for the author's choice before generating files.

Consult these on-demand Tier-2 guides as each phase needs them:
- Topology trade-offs: [references/topology-matrix.md](./references/topology-matrix.md)
- Ablation & verification probes: [references/ablation-guide.md](./references/ablation-guide.md)
- Diagnostic practice exercises: [references/case-workshop.md](./references/case-workshop.md)

## Phase 1 — Diagnose Before Designing (Ask Only What Changes the Architecture)

Gather the smallest set of real constraints (in one short batch of questions, or directly from the repo if already visible):

1. **Available tools & budgets:** Which model families, IDE hosts, or headless CLIs does the author actually have (plus any quota limits or short prompt-cache TTLs)?
2. **Task shape:** Tightly coupled sequential work (stateful feel, single-module refactors), breadth-first research/verification, or cleanly split parallel modules?
3. **Observed pain points:** What broke in real recent sessions — missed bugs, unrequested rewrites, endless review loops, contradictory instructions, or over-cautious stalls? *(If nothing broke yet, start with a single agent plus one minimal starter file.)*
4. **Host layout:** Single repo or multi-repo workspace? One IDE window or separate cross-host windows?

## Phase 2 — Pick the Minimum Viable Topology

Recommend a topology from [references/topology-matrix.md](./references/topology-matrix.md), presenting the **simplest viable option first** and explaining why heavier ones wait:

- **Default baseline (`Topology 0`):** One strong agent with a concise Tier-0 file (roughly ≤ 300 words; measure words, not raw lines) and real runtime verification.
- **First upgrade (`Topology 1` — 1 Lead + 1 Read-Only Verifier):** Add one cross-family peer to inspect risky diffs against the author's verbatim request. A practical low-overhead upgrade for solo builders and small teams.
- **High-stakes rewrite (`Topology 2` — Two-Stage Blind Panel):** Only for broad architecture, rule, or post-mortem work where anchoring bias hurts. Two or three blind reviewers + optional pre-apply Stage-2 check.
- **Cross-window work (`Topology 3` — Async File Inbox):** Sequential handoffs using timestamped Markdown notes with verbatim author quotes.
- **Parallel slicing (`Topology 4` — Orchestrator + Scoped Workers):** Only when sub-tasks are genuinely decomposable with disjoint file ownership. Keep writes isolated and worker briefs self-contained.

## Phase 3 — Co-Draft Minimal Contracts (Show the Why)

Generate **only** the artifacts matching the chosen topology — avoid dumping unused templates into the repo:

1. **Tier-0 entry (`AGENTS.md` / `CLAUDE.md` / `GEMINI.md`):** Start from [templates/AGENTS.starter.md](./templates/AGENTS.starter.md). Apply the delete-line test to every line together with the author; strip discoverable repo overviews (they add inference cost without generally improving task completion, arXiv:2602.11988) and generic coding advice.
2. **Role vs. model split:** Start from [templates/role-matrix.template.md](./templates/role-matrix.template.md). Separate **durable roles** (top table) from **volatile dated model assignments** (bottom table) so model upgrades rewrite one table instead of every prompt.
3. **Domain skills (Tier 1) & deep references (Tier 2):** Place proactive workflows in narrow on-demand `SKILL.md` files (`Use when... Skip for...`). Leave lookup tables, examples, and templates in `references/`. Keep host-specific CLI flags inline where they are run so agents do not skip a link hop.
4. **Handoff / review contract:** Specify (a) neutral fact framing, (b) round cap (`1` round or `1–2` worker passes + `1` closure check), (c) mandatory delete-line question, and (d) verbatim preservation of external `FAIL` verdicts.

## Phase 4 — Calibrate with Cases, Ablation & Probes

Before treating the new workflow as complete, help the author keep it lean over time:

- **Run 1–2 diagnostic exercises** from [references/case-workshop.md](./references/case-workshop.md) — ask the author to propose an intervention **before** revealing the diagnosis and fix.
- **Design a two-prompt trigger probe** (`should-fire` + `should-not-fire`, plus a simulated compaction-summary probe for sensitive gates) using [references/ablation-guide.md](./references/ablation-guide.md).
- **Hand over a dated 1–2-week ablation checklist:** track which files are actually opened, promote or delete zero-read proactive rules, check prohibition density, and retire temporary model workarounds once their cause is gone.
- **Explain trade-offs transparently:** Label every generated rule with the **concrete failure it prevents** and the **condition that retires it** — leaving the author able to evolve the setup independently without keeping this workshop skill open.
