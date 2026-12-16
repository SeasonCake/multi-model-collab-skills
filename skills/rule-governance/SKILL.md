---
name: rule-governance
description: Audits and slims agent rule files (AGENTS.md, CLAUDE.md, GEMINI.md), skill triggers, tool indexes, and project memory. Use when scope, precedence, bloat, drift, or over-cautious agent behavior needs attention. Skip for ordinary coding, creative production, writing a new skill from scratch, routine session-end handoffs, or designing a new multi-agent workflow (use collab-architect).
---

# Agent Rule, Document & Skill Governance

Keep agent guidance light, accurate, and pro-initiative. Every permanent line competes for attention; good governance prevents concrete repeat mistakes without smothering judgment or creativity. For empirical studies and sanitized case lessons behind these rules, read [references/principles-and-cases.md](./references/principles-and-cases.md) when needed.

## 1. Anti-Over-Constraint & Initiative

- **State outcomes, boundaries, and rare traps — not scripts.** Give capable models room to choose methods unless deviation breaks correctness, safety, permissions, or a fragile environment quirk.
- **Scope each workaround to its cause** (one incident, a model quirk, taste) and to the condition that retires it, rather than a standing universal rule; write adopted peer guidance in the project's own voice.
- **Apply the two-occurrence rule.** Record a single odd failure in session notes; promote it to a durable rule only after it recurs independently or carries severe irreversible risk.
- **Treat stalled or overly cautious behavior as a rule signal.** When authorized work stalls, hedges, or over-asks, inspect active instructions, permissions, and raw task logs before blaming the model.
- **Preserve existing initiative, quality, and author decision floors** and scope qualifiers (`"can"`, `"when asked"`, `"for X only"`, `"before release"`) when slimming.
- **Prefer positive framing for rules and briefs.** Lead with the action, then its conditions and authorizer (`"push when the author or project rules authorize it"`); reserve hard prohibitions for real safety, privacy, credential, irreversible-action (publish/push/history), or verdict-integrity floors.
- **Frame model profiles as work styles and brief cues, not fault lists.** Attach verification checks to task risks rather than model families, preserve full scope on explicit author assignments (reporting concrete blockers rather than narrowing or swapping), and replace vague `"bounded"` labels with explicit path or worktree ownership.

## 2. Progressive Disclosure & Tiering

Place every fact at the lowest-cost layer that still prevents mistakes:

| Tier | Scope | Rule |
| :--- | :--- | :--- |
| **Tier 0: Auto-loaded in scope** | Host-loaded global & project instructions (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`), memory indexes | Stable requirements and pointers only — as short as the delete-line test allows. Measure word/attention load, not vanity line counts. |
| **Tier 1: On-demand** | `skills/*/SKILL.md`, tool indexes, workspace guides | Narrow, discriminating trigger descriptions (`Use when... Skip for...`) plus **all proactive behavioral rules** for that domain. |
| **Tier 2: Deep reference** | `references/`, `templates/`, archives, verbatim decision logs | Bulky tables, checklists, worked examples, and dated histories. Keep proactive rules in Tier 1 (or the worker brief), since Tier 2 is opened mainly on error or explicit lookup. |

- **One home per fact (SSOT).** Project roles, active leads, versions, and schedules live in one canonical project entry (`AGENTS.md`, `DECISIONS.md`, `CURRENT.md`). Upper layers link to that entry instead of duplicating prose.

## 3. Delete-Line Test, Drift Resistance & Portability

- **Delete-line test:** For each existing or proposed line, ask *"Would removing this hide a useful route, weaken a safeguard, or make a concrete mistake more likely in this repo or environment?"* Cut generic engineering textbooks, discoverable repo maps, and workarounds for retired models.
- **Avoid volatile pins:** Check CLI/SDK versions, transient quota states, and model lineups live, or isolate dated assignments separately from durable roles.
- **Check structure when moving paths:** Inspect inbound links, imports, heading anchors, and symlinks/junctions whenever changing paths, anchors, or discovery scope (ordinary wording edits stay local). Before bulk rewrites or cleanup, check Git tracking and exclude dependency trees (`node_modules`, build output) from traversal.
- **Respect host precedence & portability:** Apply the active host's instruction precedence and memory-write authorization. Let project-specific conventions override generic global skills — **including this skill**, which is itself subject to the delete-line test. As a portability convention for shared skills, keep YAML frontmatter to `name` (matching parent folder) and `description` only, keep host-specific options local, and verify the resolved skill path in each host.

## 4. Audit, Bounded Peer Review & Verification

1. **Ground in real evidence first.** Inspect structured logs, diffs, or deliverables against known-good baselines — avoid raw substring greps that confuse line numbers with error codes. For broad behavior or routing changes, pick representative uncued prompts (e.g., dry-run dispatch probes) and record expected actions before editing.
2. **Ensure exact recoverability.** Use Git where it captures prior state; for non-Git, untracked, or uncommitted config trees, save a private scoped backup **outside** any skill or rule discovery root (so backups are never loaded as duplicate skills).
3. **For broad or risky rewrites,** run one bounded, read-only peer round (plus an optional pre-apply merged-draft check — see `multi-model-collab` if installed), asking: *"What can be deleted, merged, or simplified without losing behavior?"* For self-referential edits (model profiles or routing rules), favor an uninvolved model as editor and have a different family audit the applied diff for bias. Apply consolidated edits in one pass, and reopen only for concrete unresolved risk or author request.
4. **Verify statically & behaviorally, then close cleanly.** Check affected links, anchors, frontmatter, mirror byte-parity (if synced across hosts), and live commands. After major behavior or trigger edits, rerun 1–2 representative prompts (including should-fire and should-not-fire prompts for trigger edits) in fresh sessions under comparable settings. End with a short list of **moved / merged / dropped**, note any permission, security, or credential changes for the author to apply, and report anything left unverified.
