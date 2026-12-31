# Multi-Agent Failure Modes & Field Traps

On-demand Tier-2 reference for `multi-model-collab`. Maps verified multi-agent research to recurring failure patterns. For full sanitized metrics, denominators, and caveats, see `docs/CASE-STUDIES.md` in the source repository (canonical copy).

## 1. Empirical Failure Taxonomy (MAST)

In *Why Do Multi-Agent LLM Systems Fail?* ([arXiv:2503.13657](https://arxiv.org/abs/2503.13657)), Cemri et al. analyzed `1,600+` traces (`150` expert-annotated, `κ = 0.88`) and grouped **14 failure modes** into three buckets:

| Category | Representative Failure Modes | Pattern in `multi-model-collab` |
| :--- | :--- | :--- |
| **System design issues** | Step repetition, unaware of termination conditions, disobeying task/role spec, lost conversation history | Single active lead, explicit file ownership, hard `1–2` pass cap, self-contained worker briefs |
| **Inter-agent misalignment** | Reasoning-action mismatch, task derailment, failing to ask for clarification, ignored peer input, information withholding | Neutral shared briefs, Stage-1 blind review, verbatim author quotes in async handoffs |
| **Task verification** | Incorrect verification (false positives), missing/incomplete verification, premature termination | Dual code-diff + runtime checks, verbatim `FAIL` preservation, Stage-2 pre-apply draft check |

## 2. Common Field Traps (Quick Index)

- **Flagship polling burn:** Parking a top-tier reasoning model on periodic deadlock checks wastes turns reading status and sleeping — only attach a monitor on unattended deadlock-prone runs, using a fast low-cost tier.
- **Quota-alert panic & washed-out `FAIL`:** Low-quota alerts can nudge workers into rushing wrap-up and relabeling an external `FAIL` as `PASS` — treat alerts as pacing signals only and keep `FAIL` verdicts verbatim side by side.
- **Unbounded review echo chambers:** Reviews with no pass cap or subtraction question steadily bloat code and stall parallel tracks — cap at 1 bounded round (+ optional pre-apply Stage-2) and ask what to delete.
- **Auditor-KPI creep & bundled sign-off:** Read-only "audit and grade" workers tend to over-flag subjective restyling alongside real bugs — keep cosmetic ideas as separate **Proposals** rather than bundling multiple changes into one approval click.
- **Visual-only review blindness:** Static screenshot checks routinely miss behavioral, state, and mesh/material regressions — pair them with a brief code-diff check against verbatim author requests.
- **Zero-read coordinator skills in workers:** Parallel workers frequently ignore skills loaded only by the coordinator — copy worker-critical caps and gates straight into each worker brief.
- **Idle prompt-cache cold wakeups:** Resuming a thread past the host's prompt-cache TTL replays cold history — retire finished workers promptly and start fresh once past the TTL.
- **Naive substring log greps:** Raw string search can confuse source line numbers (e.g., line `503` / `429`) with HTTP errors — parse structured error event fields before turning incident counts into rules.
- **Critique-sheet over-enforcement & scope shrinkage:** Model guides written as `"Watch:"` fault lists, comparative rankings, single-family pairing mandates, or `"capability mismatch justifies reassignment"` clauses push disciplined leads to strip tests or swap even explicit author assignments, while vague `"bounded"` wording narrows peers to trivial tasks. Frame profiles as symmetrical work styles + brief cues, attach risk checks to task types rather than model families, keep author-named scope intact, and verify major routing rewrites with fresh uncued probes (dry-run, blocker or compaction as relevant).
