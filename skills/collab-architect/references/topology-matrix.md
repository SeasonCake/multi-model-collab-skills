# Collaboration Topology Decision Matrix

On-demand Tier-2 reference for `collab-architect`. Start at the **top** of this table and move down *only* when simpler topologies hit a concrete bottleneck.

| Topology | Active Writers | Relative Cost Profile | Best Fit | Skip When | Key Failure Mode |
| :--- | :---: | :--- | :--- | :--- | :--- |
| **0. Single Agent** | 1 | Lowest agent baseline | Tightly coupled coding, sequential planning, fast prototypes, small fixes | High-stakes irreversible changes or blind-spot-prone audits | Single-model blind spots |
| **1. Lead + 1 Read-Only Verifier** *(Minimum Viable Multi-Model)* | 1 | Low overhead *(1 extra review pass)* | Release closeout, auth/state/migration diffs, checking code against verbatim requirements | Trivial copy edits, exploratory drafts | Verifier turning taste into blockers |
| **2. Two-Stage Blind Panel** *(2–3 peers + optional pre-apply Stage-2)* | 1 | Moderate *(2–3 blind passes + 1 check)* | Broad architecture/rule rewrites, cross-cutting migrations, high-ambiguity post-mortems | Routine feature PRs or daily tasks | Over-running past 1 round + 1 check; copying raw helper wording |
| **3. Async File-Inbox Co-Leads** *(Sequential handoffs)* | 1 at a time | Low *(handoff overhead only)* | Switching between separate IDE/CLI windows (e.g., coding in one host, auditing/copy-editing in another) | Same-session parallel sub-tasks | Dropped context or paraphrasing away exact author decisions |
| **4. Orchestrator + Parallel Scoped Workers** | N *(isolated slices/worktrees)* | Highest *(parallel contexts + integration)* | Cleanly decomposable, breadth-first, or strictly disjoint file/module work | Sequential planning, tightly coupled UX or feel | Context fragmentation ("telephone"), silent auditor KPI creep, flagship monitor burn |

*Published token reference (against a **standard chat** denominator, not single-agent = 1×): in [Anthropic's multi-agent research post](https://www.anthropic.com/research/multi-agent-research-system), a single autonomous agent used roughly **~4×** chat tokens and a multi-agent orchestrator-worker system used roughly **~15×** chat tokens (~3.75× the single-agent figure).*

## Quick Selection Rules

1. **Sequential vs. Decomposable:** If Step B depends tightly on implicit style/design decisions made inside Step A (see Cognition's *Don't Build Multi-Agents*), stay single-threaded (`Topology 0` or `1`). Across 260 controlled configurations in [arXiv:2512.08296](https://arxiv.org/abs/2512.08296), relative performance extremes ranged from `+80.8%` on decomposable reasoning down to `−70.0%` on sequential planning.
2. **One Writer per File Tree:** Even when several models gather intelligence or review in parallel, funnel **write actions** through one active lead — or isolate writers on non-overlapping files/branches.
3. **Cross-Family Diversity Beats Cloning:** Two reviewers from *different* model families typically expose more distinct blind spots than asking one model to grade its own draft twice.
4. **Match Review Mode to Change Type:**
   - Pure code/data logic → code-diff review + automated tests.
   - UI / game / video / layout → **both** a brief code-diff check (did we build what was requested, and touch nothing extra?) **and** real-speed visual/audio inspection.
   - Documentation / agent rules → delete-line test + qualifier/floor audit + static link/frontmatter checks.
