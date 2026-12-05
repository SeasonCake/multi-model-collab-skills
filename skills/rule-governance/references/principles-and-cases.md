# Governance Principles, Empirical Research & Sanitized Case Lessons

On-demand Tier-2 reference for `rule-governance`. Read when justifying major deletions, designing a workspace/skill hierarchy, or briefing a peer reviewer.

## 1. Empirical Industry Evidence

- **ETH Zurich (`Evaluating AGENTS.md`, [arXiv:2602.11988](https://arxiv.org/abs/2602.11988), Feb 2026):** Across SWE-bench tasks (LLM-generated context files) and repositories with developer-committed context files, providing repository-level context files did not generally improve task success rates while increasing average inference cost by **over 20%**. Agents followed instructions closely, yet broad repository overviews were not helpful — keep context files minimal and focused on non-standard practices, and evaluate changes before deployment.
- **Google Research, DeepMind & MIT (`Towards a Science of Scaling Agent Systems`, [arXiv:2512.08296](https://arxiv.org/abs/2512.08296), Dec 2025):** Across 260 controlled configurations (6 benchmarks, 5 canonical architectures, 3 LLM families), relative performance change vs. a single-agent baseline spanned extremes from `+80.8%` on decomposable financial reasoning to `−70.0%` on sequential planning; architectures without centralized verification propagated errors more readily.
- **Anthropic Claude Code Best Practices ([Keep CLAUDE.md short](https://code.claude.com/docs/en/best-practices)):** Trim root instructions using the delete-line test; move specialized procedures into on-demand skills and references.
- **Agent Skills Open Standard ([specification](https://agentskills.io/specification)):** Uses three-stage progressive disclosure (`name` + `description` at startup → full `SKILL.md` on match → `references/`, `templates/`, `scripts/` on demand). The spec requires `name` (matching the directory) and `description` (≤ 1,024 chars) and permits optional fields (`license`, `compatibility`, `metadata`, `allowed-tools`); as a portability convention, this repository uses only `name` and `description`.
- **Periodic Ablation Practice:** Temporarily remove a rule, skill, or hook, observe real task behavior, and restore only rules justified by concrete observed failures (or restore immediately if a serious regression occurs).

## 2. Sanitized Field Lessons

### Failures Linked to Bloat, Drift, or Over-Constraint
1. **Goodhart's Law on Vanity Line Counts:** Trying to keep a global Tier-0 rule file at "only 9 lines" pushed 6 stacked clauses into Line 9 alone — **169 words (44% of the entire file)**. Measure word/attention weight and clarity, not raw line count.
2. **Prohibition Density Irony:** An audit of 28 instruction files counting `never` / `do not` phrases found that the anti-over-constraint guide *itself* had the highest density (`1.28 / 100 words`, 10 of 43 lines). Rewriting rules action-first while preserving hard safety floors cut that measure to `0.24 / 100 words` (`10 → 2`). *(Separate metric from `scripts/verify.py`, which tracks `never` / `always` / `must`.)*
3. **Duplicated Project Roles Drifting Across Files:** After shifting from a single-owner repo workflow to co-leads editing one main tree, copied role prose went stale across workspace guides, global notes, and memory files. **Fix:** Link to one canonical project entry (`AGENTS.md`, `CURRENT.md`) instead of copying roles.
4. **Volatile Pins & Stale Tool Claims:** Hardcoded CLI/SDK versions, transient quota states, and superseded limits repeatedly drifted inside tool indexes. **Fix:** Check live tool output when needed, or separate dated assignments from durable roles.
5. **Silent Qualifier Loss During Tidying:** Compressing prose without checking scope qualifiers turned `"can teach"` into `"teaches"`, dropped an anti-over-testing caution, and inflated a one-time `"play, not only script"` remark into an expensive ritual on every release.
6. **Unchecked Deletions & Naive Link Rewrites:** Blind recursive deletion on a merged clone destroyed verification screenshots cited by release notes; a naive link rewriter modified files inside `node_modules`.
7. **Negation-Heavy Helper Copy Bleed:** Pasting raw review critique directly into project rules created walls of `"don't"` statements. Rewrite adopted peer guidance in plain, positive project voice and keep helper input attributed.

### Patterns That Consistently Pass the Delete-Line Test
- **Short host-local launch recipes kept inline:** avoids an unfollowed link hop right where timeout/mode pitfalls bite; when a flag changes, grep that flag across local copies.
- **Pre-apply merged-draft check (4 governance rounds + 1 separate skill self-audit = 5/5):** one targeted check on the consolidated draft before landing caught miscited steps, weakened floors, a lost qualifier, a missing disclosure, a misplaced section, inaccurate word-count labels, and over-claims — without starting a multi-round loop.
- **Measured Tier-2 & worker reach:** in 12 sampled production windows (`11` eligible for the Tier-2 lookup check, `5` matching full release runs) and 45 parallel workers, a Tier-2 `EXAMPLES.md` had **0/11** and **0/45** opens; **0/45** workers opened the Tier-1 delivery skill loaded by their coordinator (`5/5` coordinators opened it). Moving 4 proactive rules to Tier 1 and dropping a duplicated section cut total size by **254 words**. Put proactive worker rules in Tier 0 or the brief; keep Tier 2 for error-triggered lookups and templates.
- **Environment-specific traps:** OS sandbox/integrity quirks, headless GPU flags, or non-standard binary paths an agent cannot infer from code.
- **Operational & verdict safety floors:** Explicit resource ownership/cleanup tags, preserving external `FAIL` verdicts intact per build, checking reparse points/symlinks before deletion.
- **Product quality floors:** Judging deliverables at real speed/size with sound; side-by-side comparison before altering author-accepted looks or feel.
