# Diagnostic Workshop: 5 Failure-to-Rule Exercises

On-demand Tier-2 reference for `collab-architect`. For each exercise, **choose the smallest intervention first** (leave rules unchanged, delete a line, move a line to another tier, tighten a worker brief, or add a targeted rule) *before* expanding the answer.

---

### Exercise 1 — The Unwanted UI Button
**Symptom:** After a long feature run, you spot an extra main-menu button that crowds the screen. Temptation: add `"NEVER add UI buttons without per-button approval"` to global rules.  
**Evidence check:** Transcript records show the button *was* included inside a multi-item proposal you approved earlier; you simply disliked how it looked once running.  
<details>
<summary>Reveal diagnosis &amp; fix</summary>

- **Diagnosis:** Normal playtest iteration, not rogue scope creep.
- **Best fix:** Remove the button in the next commit. **Add zero global prohibitions** (defensive bans choke initiative on creative work). Keep changes to *already-accepted* UI side-by-side instead of silently bundling many items into one click.
</details>

---

### Exercise 2 — The Ignored Reference Rule
**Symptom:** You added a detailed verification checklist inside `skills/delivery/references/EXAMPLES.md`. Weeks later, 0 of 11 eligible release sessions and 0 of 45 parallel workers followed two rules inside it.  
**Evidence check:** Session tool-call logs show coordinators opened `SKILL.md` (`5/5` release runs), never opened `EXAMPLES.md` (`0/11`), and workers opened neither (`0/45`).  
<details>
<summary>Reveal diagnosis &amp; fix</summary>

- **Diagnosis:** Misplaced tier, not a disobedient model.
- **Best fix:** Move the proactive behavioral rules (1–2 sentences each) up into Tier-1 `SKILL.md` and repeat worker-facing caps directly in the worker brief. Leave templates and error-triggered lookups in Tier 2.
</details>

---

### Exercise 3 — The 7-Round Visual Polish Loop
**Symptom:** A multi-agent run took 293 minutes of active review across a 6.1-hour span with average concurrency `0.99`. An auditor and builder bounced R1 → R7, plus 54 status polls, while independent release prep waited idle.  
**Evidence check:** The worker brief had no pass cap and framed polling as active supervision.  
<details>
<summary>Reveal diagnosis &amp; fix</summary>

- **Diagnosis:** Missing termination condition (MAST *System Design*).
- **Best fix:** Put a hard cap (`max 1–2 passes + 1 closure check`) and reactive completion directly inside the worker brief. Split independent preparation tasks (copy, packaging, preflight checks) onto parallel tracks.
</details>

---

### Exercise 4 — The Suspicious `"503 / 429"` Spike
**Symptom:** A fast grep script reports dozens of `503` and `429` hits during a 5-way parallel run. Temptation: throttle concurrency to 1 in global rules.  
**Evidence check:** Parsing structured error event entries in the JSONL logs returns **0** actual API errors; the raw substring grep matched CSS line `503` and JS line `429`.  
<details>
<summary>Reveal diagnosis &amp; fix</summary>

- **Diagnosis:** Measurement artifact.
- **Best fix:** Fix the log parser. **Change zero rules.**
</details>

---

### Exercise 5 — The Over-Cautious Upload Stall
**Symptom:** During a 698-step multi-platform release session, the agent repeatedly asks the user to drag-and-drop files even after explicit authorization.  
**Evidence check:** Three co-occurring factors: (1) an overloaded 10-track session missed one prompt item; (2) cross-origin tab focus cleared the upload staging folder; (3) a 5-word parenthetical added earlier (`"upload after the author confirms"`) was summarized during context compaction into `"NEVER git push or upload..."`.  
<details>
<summary>Reveal diagnosis &amp; fix</summary>

- **Diagnosis:** Multi-factor incident (`n=1` correlation on the phrase).
- **Best fix:** Keep Tier 0 untouched. **Delete the 5 ambiguous words** (`−5` words net) so `"upload"` stays distinct from `"publish"` / `"git push"`, split heavy release phases into fresh windows, and log the browser quirk without adding a premature global rule until it recurs.
</details>
