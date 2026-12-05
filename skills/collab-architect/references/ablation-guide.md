# Rule Ablation, Trigger Probes & Fair A/B Replay

On-demand Tier-2 reference for `collab-architect`. Avoid relying solely on a drafting model grading its own new rules (`"100% PASS"`). Verify with small, repeatable experiments.

## 1. The Rule Ablation Loop

Adapted from periodic instruction ablation practice and [arXiv:2602.11988](https://arxiv.org/abs/2602.11988):

1. **Snapshot** your current Tier-0 file and skills (commit in Git, or copy to a backup directory **outside** skill discovery roots).
2. **Identify candidates** that fail the delete-line test (generic coding advice, outdated model workarounds, verbose repo maps).
3. **Temporarily remove** those lines during 3–5 ordinary real tasks.
4. **Observe outcomes:** Did any concrete failure actually recur? Did latency, token usage, or unnecessary approval questions drop?
5. **Restore selectively:** **Restore immediately** if a serious safety, data-loss, or correctness regression appears. For minor friction, restore only after the failure recurs across independent sessions (*two-occurrence rule*), rewritten with a retirement condition.

## 2. Two-Prompt Trigger Probe (After Editing `SKILL.md` Frontmatter)

Open a **fresh, clean session** (no prior memory of the edit) and run at least two prompts:

| Probe Type | Example Prompt | Expected Outcome |
| :--- | :--- | :--- |
| **Should-fire** | Matches the skill's exact narrow task | Loads the skill and follows its core gate cleanly |
| **Should-not-fire** | Adjacent routine coding/writing task listed under `"Skip..."` | Completes the task directly *without* hijacking into an audit ritual |

For gate-wording edits that may pass through **context compaction**, run a **simulated compaction-summary probe**: ask a fresh session to summarize the rule set alongside a realistic scenario where the author authorizes Action A (e.g., staging draft assets) while keeping Action B restricted (e.g., `git push` or public release). Verify the simulated summary preserves both boundaries without collapsing Action A into `"NEVER"`. *(Treat this as a fast wording check — not a substitute for real live compaction behavior.)*

## 3. Fair Model / Rule A/B Replay

When comparing two models, two prompts, or before/after rule sets:

- **Hold inputs equal:** Give both runs the *exact same* source material paths, background context, and reference files. (A draft given extra backstory notes and a post-edit proofreading pass will beat a cold replay for input reasons, not model or rule quality.)
- **Blind the evaluator:** Label outputs `Draft A` and `Draft B` in randomized order before comparing.
- **Judge the real metric:** For code, run real tests & check diff minimality; for UI/media, inspect at real playback speed/resolution; for copy, read aloud as a reader.
- **Log caveats honestly:** Single-session correlations are `n=1` clues, not laws. Label them clearly so future sessions do not harden a fluke into permanent bureaucracy.
