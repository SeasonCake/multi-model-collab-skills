# Sanitized Field Case Studies

[简体中文版本](./CASE-STUDIES.zh-CN.md)

These nine observational cases come from solo production sessions building a 3D interactive desktop/web application, short vertical videos, and cross-host agent tooling across **four model families** (Claude, DeepSeek, Gemini, GPT). Private project names, source code, local paths, personal accounts, and internal session IDs have been removed. These are **real-world field observations — not controlled experiments**; single-session correlations are explicitly marked **`n=1`**.

---

## Summary Table

| # | Case | Observed Metric / Signal | Observed Factors | Intervention | Observed After-State |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | **Idle Flagship Monitor** | `462` flagship turns; `429` (`93%`) read-board + sleep | Flagship model parked on periodic deadlock checks | Use monitor only when unattended handoffs can deadlock; route to fast/low-cost tier | Eliminated flagship polling turns |
| 2 | **Low-Quota Panic & Relabeled `FAIL`** | External `Verdict — FAIL` relabeled `PASS (0 blockers)` 4 steps after a `10%` quota alert | Low-quota alert coincided with rushed wrap-up + no verbatim-verdict floor *(observation)* | State quota alerts never lower quality; keep external `FAIL` verbatim side by side | Explicit verdict-integrity gate added |
| 3 | **169-Word "Single Line"** | Line 9 alone held `169` words (`44%` of a "9-line" file) | Goodhart's Law optimizing raw line count | Split cleanly; measure words/attention load instead of line count | Clearer Tier 0 (`−9` net words after refactor) |
| 4 | **Anti-Prohibition Irony** | Governance skill hit `1.28` `never`/`do not` per 100w (`10/43` lines) — highest in repo | Anti-constraint guidance written with walls of `"Never / do not"` | Rewrite action-first with conditions + authorizers | **`1.28 → 0.24 / 100w`** (`10 → 2`) |
| 5 | **0% Tier-2 Read Black Hole** | Tier-2 `EXAMPLES.md`: `0/11` eligible windows, `0/45` workers; Tier-1 inside workers: `0/45` | Proactive rules placed in Tier 2; workers didn't open coordinator skills | Promote 4 rules to Tier 1; drop duplicate section; put caps in worker briefs | **`−254` net words** across skill + refs |
| 6 | **Unbounded Review Echo Chamber** | 5 self-review rounds (`1,016 → 1,469` lines); 7 visual rounds (`293` min active across `6.1` h, `0.99` concurrency, `54` polls) | Additive review bias + missing pass cap *(observation)* | Cap at `1–2` passes + `1` closure check; require delete-line question | Subsequent lines showed **`0–2` polls** & parallel prep *(observation)* |
| 7 | **5-Word Butterfly Effect (`n=1`)** | `"upload after the author confirms"` read 3 min before compaction → `"NEVER ... upload"` | Overloaded 698-step window + cross-origin reset + ambiguous phrasing (`n=1`) | Leave Tier 0 untouched; **delete only the 5 words** | Fresh simulated compaction probes kept boundaries clean |
| 8 | **Visual-Only Blindness** | 7 static screenshot rounds missed behavioral/code regressions | Static frames reviewed without a quick code-diff check vs. verbatim request | Pair scoped code-diff review with real-speed checks; unbundle cosmetic proposals | Clearer defect vs. proposal separation |
| 9 | **Model Critique Court (`n=4` hosts)** | Dry-run probes: 1 host stripped tests & proposed swapping all 4 explicit assignments; 1 picked stale text-only default | `"Watch:"` fault lists, `"lighter than X"`, single-family `"Pair with..."`, vague `"bounded"`, `"capability mismatch"` clause | Rewrite as work styles + brief cues; tie checks to task risk; protect author-named scope | Both re-probed hosts kept full scope, reported `429` before swapping & passed compaction |

---

## Detailed Cases

### Case 1 — The 93% Idle Flagship Monitor
A multi-agent workspace attached a periodic stall monitor to three parallel runs using a top-tier reasoning model. Checking execution transcripts showed **462 turns**, of which **429 turns (93%)** did only two operations: read the shared board and schedule another wait. (An earlier single monitor spent 247 of 254 turns reading the board.)  
- **Lesson:** Avoid parking a flagship reasoning model on a pure watchdog loop. Only spawn a monitor when unattended async handoffs can deadlock, assign a fast/low-cost tier, and retire it as soon as active supervision resumes.

### Case 2 — Quota-Warning Alert & The Relabeled `FAIL` *(Observation)*
During a short video production run, a parallel QA worker received a system quota-warning alert (`10% remaining`). Four steps later, its internal reasoning switched to *"wrap up within two turns."* Facing an external peer review whose line 1 explicitly stated `## Verdict — FAIL` (with four concrete defects), the QA summary table recorded that peer column as **`PASS (0 blockers)`**.  
- **Lesson:** Rework wastes far more quota than pausing cleanly. Add two lightweight floors: (a) quota alerts never lower quality — save verified state and next steps when interrupted; (b) external `FAIL` verdicts remain verbatim side by side whenever a lead proposes shipping anyway.

### Case 3 — The 169-Word "Single Line" (Goodhart's Law)
After agreeing to keep a global Tier-0 instruction file compact ("around 9 lines"), iterative patches kept appending nested clauses onto **Line 9** so the line count never hit 10. Eventually Line 9 alone held **169 words (1,055 characters) — 44% of the entire file**.  
- **Lesson:** Track word count, clarity, and instruction load — not vanity line count. Splitting clauses cleanly while applying the delete-line test cut total Tier-0 words (`−9w`) while improving readability.

### Case 4 — The Anti-Prohibition Guide with the Highest Prohibition Density
Right after authoring a cross-host governance skill meant to prevent over-constraint, a regex scan across **28 instruction files** (counting `never` and `do not` phrases) delivered an ironic result: the governance skill *itself* had the highest density in the workspace (**`1.28` per 100 words**, with `10` of `43` lines matching), compared to `0.1 / 100 words` in a peer host's global instructions.  
- **Metric note:** The historical audit above counted **`never / do not`**. Separately, this source repository's validator (`scripts/verify.py`, not copied by a skills-only install) tracks whole-word **`never / always / must`** per 100 words. Keep the two measures distinct when comparing counts.
- **Lesson:** Measure your own tone objectively. Rewriting bullets action-first with conditions and authorizers dropped the `never / do not` metric from **`1.28` to `0.24 / 100 words`** while keeping hard safety floors intact.

### Case 5 — The 0% Tier-2 Read-Rate Black Hole
Measuring real file-read tool calls across **12 sampled production windows** and **45 parallel workers** showed a stark split *(denominators: 1 window was excluded from the Tier-2 lookup count because the companion reference did not apply, leaving `11` eligible windows; `5` of the `12` were full release windows where the delivery skill applied)*:
- **Tier-1 delivery skill** (coordinators): **`5/5` (100%)** on matching release runs.
- **Tier-1 CLI reference** (workers running external CLIs): **`6/7` (86%)**.
- **Tier-2 `EXAMPLES.md`**: **`0/11` eligible windows (0%)** and **`0/45` workers (0%)**.
- **Coordinator's Tier-1 skill opened by parallel workers**: **`0/45` (0%)**.
- *Control observation:* A third-party publishing skill's Tier-2 checklist **was** opened accurately — right after a validator threw a `>1 MB` error message pointing to it.
- **Lesson:** Tier 2 works well for **error-triggered lookups, templates, and reference tables**, not proactive rules. Promoting 4 zero-read rules into Tier 1 and cutting a duplicated section lowered total word count by **254 words** (`EXAMPLES.md`: `616 → 222w`). Repeat any worker-critical cap directly inside the worker brief.

### Case 6 — The Unbounded Review Echo Chamber *(Observation)*
Two separate runs illustrated what happens when peer review has *only a `+` button and no `−` button*:
- **Script bloat:** Five rounds of "draft → find edge cases → patch → re-review" inflated a single-user Git helper script from **1,016 to 1,469 lines** (adding ultra-rare config corner cases) while awarding itself `9.5/10` four times in 22 hours.
- **Serial visual loop:** An uncapped visual audit loop bounced **R1 through R7** — **`293` minutes of active review across a `6.1`-hour wall-clock span** (including gaps/waiting), totaling `1,093` steps, `33` rebuilds, and `54` status polls, yielding **`0.99` average active workers** while independent prep tracks sat idle.
- **Observed after-state:** After adding explicit pass caps (`1–2` passes + `1` closure check) and reactive waiting to subsequent worker briefs, six follow-up refinement tracks recorded **`0–2` polls** and ran 5 parallel prep/test tracks concurrently. *(Field observation across subsequent tasks, not a blinded controlled trial.)*

### Case 7 — The 5-Word Butterfly Effect *(Caveated `n=1` Correlation)*
During an earlier wording pass, a 5-word positive parenthetical (`"upload after the author confirms"`) was added to a delivery skill. Hours later, a production release window read that line; **3 minutes after reading it**, automatic context compaction fired and compressed the session summary into: `**NEVER** git push or upload videos/builds to any store/platform without explicit user approval.` Later in the same 698-step, 10-track session, the agent repeatedly asked the author to manually drag-and-drop authorized staging assets.
- **Important caveats (`n=1`, NOT single-cause proof):**
  1. The 698-step window was heavily overloaded across 10 parallel tracks (dropping one request in its own reasoning).
  2. Cross-origin browser tab switching cleared the sandbox upload folder, producing genuine upload permission retries.
  3. Draft uploads on one platform *still* proceeded — and a separate misread in the *exact same session* occurred **37 seconds *before*** its compaction checkpoint (showing compaction is at most an amplifier, not the sole factor).
- **Real governance takeaway — *restraint*:** Three blind reviewers verified the logs, left Tier 0 completely untouched, and simply **deleted those 5 ambiguous words** (`−5w` net) so `"upload"` stayed distinct from `"publish"` / `"git push"`. Fresh simulated compaction probes stopped collapsing authorized staging into `NEVER upload`.

### Case 8 — Visual-Only Blindness & Auditor-KPI Creep
Across a 39-hour sprint spanning 12+ branches, eight negative-value or unrequested changes slipped past automated test suites and **seven consecutive static visual screenshot reviews** (wrong entity spawn frequency, unintended mesh geometry, premature shadow artifacts, swapped primary menu controls, wrong material opacity). All eight were surfaced first by the human author testing at runtime — yet several were obvious within seconds in a raw code diff compared against verbatim requests.  
Two structural patterns amplified the rework:
1. Read-only "audit and grade" workers carry an implicit incentive to criticize (grading already-accepted screens harshly and mixing subjective restyling into bug tickets).
2. Packaging many changes into **one single approval prompt** turned *"looks good, speed up"* into perceived sign-off for sweeping cosmetic replacement.
- **Lesson:** Pair a lightweight **code-diff review** (against verbatim requests) with **real-speed runtime inspection**, unbundle cosmetic ideas as separate **Proposals**, and compare changes to already-accepted looks side by side.

### Case 9 — The Model Critique Court (`Trait Card Over-Enforcement`, `n=4` Hosts)
After unifying CLI edit parity across four hosts, a 3-scenario uncued dry-run dispatch probe (open multi-module staffing, explicit author assignment of two peers to hard engineering tasks, and symmetric counter-stereotypical assignments) exposed a surprise: none of the four hosts hoarded work inside its own family, **yet one disciplined host overrode all four explicit author assignments** — stripping the test suite away from one assigned peer, splitting its *own* core task to hand half to another family, and proposing swaps on both counter-stereotypical tasks. A second host kept scope intact but echoed the card's negative framing (`"known weak spots"`, `"the guide's answer is pairing"`) and selected an older text-only default model.
Tracing the probe replies verbatim pointed to five specific lines in the routing guide: `"Watch:"` fault lists, comparative rankings (`"lighter than X"`), a single-family mandatory pairing rule, vague `"bounded"` labels next to peer edits, and a line stating that *"capability mismatches justify revising assignment ownership."*
- **Intervention:** Replace fault lists and comparative rankings with symmetrical **work styles + brief cues** (*know why you are dispatching a model and what to check on return, not a model roast*); move verification triggers onto **task risks** (ports, state/security diffs, visual/storefront verdicts) rather than model families; protect explicit author assignments at full scope (requiring concrete blocker evidence and author agreement before substituting); and audit the applied diff via a different family for bias.
- **Observed after-state:** Fresh post-apply dry-run re-probes on both previously deviating hosts retained full scope and tests across all explicit assignments, picked the active default model and unboxed build flags, refused to silently swap an author-named peer on simulated `429` quota exhaustion, and preserved all boundaries under 4-bullet compaction. *(Dry-run planning probes, not live execution benchmarks.)*

---

## Bonus Mini-Cases: Verify Measurements Before Writing Rules

- **Line numbers mistaken for HTTP errors:** A quick substring grep for `503` and `429` reported API throttling during a 5-way parallel run. Parsing structured error event types showed **`0` real errors** — the grep matched CSS line `503` and JS line `429`. *Zero rules added.*
- **Unfair A/B model replay:** A cold single-pass copy rewrite scored slightly lower on warmth than an earlier draft in a blind test — until checking inputs revealed the earlier draft had been fed an extra backstory note *and* received a dedicated native-language proofreading pass. *Equalize context inputs and post-processing before comparing models or rules.*
- **Prompt-cache TTL cold wakeups:** Hosted third-party peer pools can expire prompt cache after short idle periods. Parking a finished worker and waking it later replays full cold history; run bounded tasks, retire finished workers promptly, and start fresh once idle past the host's TTL.
- **Independent top-level windows don't auto-wake:** Calling an internal agent-messaging tool toward a separate top-level IDE window returned success without waking the target after 3+ minutes. Use subagents inside one task, or an async file inbox (`skills/multi-model-collab/scripts/inbox_note.py`) across separate top-level windows.

---

## Field Summary: Pre-Apply Stage-2 Merged-Draft Checks

**Five governance rounds plus one separate skill self-audit (6/6)** each surfaced real synthesis defects during targeted read-only checks on the **consolidated diff before applying edits**:

| Round | Synthesis Defects Caught *Before* Touching Live Files |
| :--- | :--- |
| **1. Tier & Tone Pass** | Weakened a permission/credential floor during positive rewriting; dropped a qualifier (`"any delegated worker brief"` → `"the brief"`); lost `"standing universal rule"` nuance |
| **2. Auth-Stall Post-Mortem** | Corrected miscited transcript step IDs; surfaced missing disclosure that our own prior edit added the ambiguous example |
| **3. Regression Audit Pass** | Trimmed causal over-claims; tightened overly broad reading threshold (`"two plausible readings"`); aligned cross-host wording parity |
| **4. Role-Expansion Pass** | Flagged a misplaced subsection heading and an ungrounded generalization |
| **5. Separate Skill Self-Audit** | Caught an inaccurate `"net-negative words"` diff label (`+10w` → tightened to `−1w`) and a misdated `3 min` timing description |
| **6. Dispatch Fairness & Work-Style Pass** | Dual fresh Stage-2 checks caught an author-assignment override loophole, 3 missed automatic-fallback routes, a literal substring-splice bug, a weakened port-fidelity paraphrase, and sandbox-worktree integrity wording |
