# multi-model-collab-skills

[简体中文](./README.zh-CN.md) · [Install Guide](./INSTALL.md) · [Case Studies](./docs/CASE-STUDIES.md) · [Empirical Basis](./docs/EMPIRICAL-BASIS.md) · [Fictional Walkthrough](./examples/synthetic-two-stage-walkthrough.md)

![multi-model-collab-skills banner — Bounded Review, Lean Rules, Portable Skills](docs/images/hero-banner.jpg)

Portable, model-agnostic [Agent Skills](https://agentskills.io/specification) for **multi-model collaboration and lean rule governance** — informed by public multi-agent research and grounded in sanitized cross-host field observations across Claude, GPT, Gemini, and DeepSeek workflows.

Many multi-agent setups break down for structural reasons: uncapped review loops, conflicting parallel edits, bloated context files, or proactive rules tucked into reference folders nobody opens. This kit addresses both needs: **drop-in skills you can install in a minute** (*give a fish*) and an **interactive workshop skill for designing your own workflow from first principles** (*teach to fish*).

---

## Give a Fish vs. Teach to Fish

![Two ways to use this kit: Give a Fish drop-in skills vs Teach to Fish design workshop, atop 3-tier progressive disclosure](docs/images/fish-vs-fishing-tiers.jpg)

| Mode | Skill | Purpose | When to Use |
| :--- | :--- | :--- | :--- |
| **Give a Fish** *(drop-in)* | [`multi-model-collab`](skills/multi-model-collab/SKILL.md) | Single active lead, two-stage blind peer review, self-contained worker briefs, and bundled async file-inbox script | Delegating read-only reviews, running a blind panel, handing off across IDE/CLI windows, or scoping parallel workers |
| **Give a Fish** *(drop-in)* | [`rule-governance`](skills/rule-governance/SKILL.md) | Delete-line test, 3-tier progressive disclosure, action-first positive framing, scope-qualifier preservation, and verification probes | Auditing or slimming `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, skill triggers, tool indexes, or project memory |
| **Teach to Fish** *(workshop)* | [`collab-architect`](skills/collab-architect/SKILL.md) | Phase-by-phase diagnosis, minimum viable topology selection, minimal contract co-drafting, and ablation/exercise calibration | Starting a multi-model workflow, redesigning roles/handoffs, or learning *why* lean rules beat ban walls |

As a portability convention, every `SKILL.md` uses **only `name` and `description`** in YAML frontmatter (the Agent Skills spec also allows optional fields), stays concise (~780–950 words), and keeps `never / always / must` density near zero outside hard safety floors.

---

## Core Pattern: Two-Stage Bounded Peer Review

![Two-stage bounded review diagram: Neutral Brief to blind Model A/B/C booths, merged draft with scissors trim, single 1x pre-apply check, Apply Once](docs/images/two-stage-review.jpg)

```mermaid
flowchart LR
    A["Neutral Brief<br/>(verbatim request + facts)"] --> B1["Peer A (Blind)<br/>read-only"]
    A --> B2["Peer B (Blind)<br/>read-only"]
    A --> B3["Peer C (Blind)<br/>read-only"]
    B1 --> C["Active Lead<br/>1 minimal candidate diff<br/>+ delete-line trims"]
    B2 --> C
    B3 --> C
    C --> D{"Optional Stage 2<br/>1 reviewer checks<br/>merged draft BEFORE apply"}
    D -->|"APPROVE / tweaks"| E["Apply Once<br/>+ static & behavioral checks"]
```

- **Independent Stage 1:** Reviewers inspect the same neutral facts in isolation, reducing exposure to other reviewers' conclusions.
- **Built-in subtraction:** Every brief asks *"What can be deleted, merged, or simplified without losing required behavior?"*
- **Pre-apply Stage 2:** One reviewer checks the consolidated diff **before editing live files** (5 governance rounds + 1 separate skill self-audit = 6/6 surfaced real merge defects). Walk through a **fictional** example in [synthetic-two-stage-walkthrough.md](./examples/synthetic-two-stage-walkthrough.md).

---

## Research & Field Context

Public research informs these patterns; review pass caps and handoff protocols are practices drawn from field cases.

- **Public research ([summary & caveats](docs/EMPIRICAL-BASIS.md)):** Relative extremes of `+80.8%` to `−70.0%` vs. single-agent baselines across 260 controlled configurations ([arXiv:2512.08296](https://arxiv.org/abs/2512.08296)); `14` failure modes across `1,600+` traces ([MAST, arXiv:2503.13657](https://arxiv.org/abs/2503.13657)); `>20%` average inference-cost increase with no general success-rate gain from repository context files ([arXiv:2602.11988](https://arxiv.org/abs/2602.11988)); `~15×` orchestrator-worker vs. `~4×` single-agent tokens using **standard chat** as the denominator ([Anthropic](https://www.anthropic.com/research/multi-agent-research-system)).
- **Sanitized field cases ([canonical metrics & caveats in CASE-STUDIES.md](docs/CASE-STUDIES.md)):** Nine observational write-ups covering idle flagship monitors (`93%`), a relabeled `FAIL` after a `10%` quota alert, a 169-word "single line," prohibition-density irony (`never`/`do not`), `0%` Tier-2 & worker skill reads, uncapped review loops, a caveated `n=1` compaction phrase, static-only visual blindness, and critique-sheet model profiles overriding explicit assignments.

---

## Quick Start

Install paths are **host-dependent** (`.agents/skills/` for Codex CLI and compatible hosts; `.claude/skills/` for Claude Code — see [INSTALL.md](./INSTALL.md) for all hosts):

```bash
# POSIX (example for hosts reading .agents/skills/)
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

Example prompts:

```text
# Give a Fish — run a bounded cross-model review
Use multi-model-collab to run a Stage-1 blind review on our auth token refresh diff
before merging. Keep reviewers read-only and include the delete-line question.

# Give a Fish — slim existing agent rules
Use rule-governance to audit our AGENTS.md and skills/ for bloat, duplicated roles,
and negation-heavy phrasing. Keep all safety floors intact.

# Teach to Fish — design your own collaboration workflow
Use collab-architect to design a minimal multi-model setup for my solo repo.
I have two model CLIs; my main pain point is unrequested refactors.
```

---

## Repository Layout & Verification

```text
skills/
├── multi-model-collab/
│   ├── SKILL.md
│   ├── scripts/inbox_note.py          # Bundled async file-inbox CLI (send / list / read / archive)
│   ├── references/{failure-modes,host-adapters}.md
│   └── templates/{blind-review-brief,stage2-verify-brief,handoff-note,worker-brief}.md
├── rule-governance/
│   ├── SKILL.md
│   └── references/principles-and-cases.md
└── collab-architect/
    ├── SKILL.md
    ├── references/{topology-matrix,ablation-guide,case-workshop}.md
    └── templates/{AGENTS.starter,role-matrix.template}.md
scripts/                               # Source-repo validators (not part of skills-only copy)
├── verify.py                          # Frontmatter subset, word & never/always/must density, links, LF/BOM
└── privacy_check.py                   # Redacted regex sanitization scanner (--extra-terms-file supported)
```

Verify the source clone with standard-library Python 3.10+:

```bash
python scripts/verify.py
python scripts/privacy_check.py
```

---

## Companion Repo & License

- Looking for **single-agent verification, browser readback, and CLI contract skills**? See [`SeasonCake/evidence-first-agent-skills`](https://github.com/SeasonCake/evidence-first-agent-skills).
- **Dogfooded process:** Drafted and blind-reviewed across three model families (plus a pre-apply merged-draft check), with editorial diagrams and automated `verify.py` + `privacy_check.py` gates.
- Released under the [MIT License](./LICENSE).
