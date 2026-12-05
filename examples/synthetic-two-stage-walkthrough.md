# Fictional Walkthrough: Two-Stage Bounded Peer Review

A complete, **fictional** end-to-end example showing how `multi-model-collab` works in practice — including the **exact kind of merge bug** a pre-apply Stage-2 check catches before touching live files. *(Word counts below exclude leading Markdown list markers `-` and `**` formatting punctuation.)*

---

## Scenario
A solo developer maintains a fictional static site generator (`leafpress`). After an agent silently pushed an unfinished release branch and later stalled on staging draft uploads, the developer asks:

> "Update our release skill so it pushes only when authorized, keeps staging drafts moving, and stays shorter than before."

Existing line in `skills/release/SKILL.md` (L24, **36 words**):
```markdown
- **Never skip approval.** STRICTLY NEVER run `git push`, build previews, upload draft assets, or publish releases without explicit per-step approval from the maintainer. Always ask twice before uploading anything to staging or running a dry run.
```

---

## Stage 1 — Identical Neutral Brief (Sent Blind to Peer A & Peer B)

```markdown
Artifact: skills/release/SKILL.md (L24). Baseline: tag v1.4.0.
Observed facts:
1. Session A pushed `release/1.4` before maintainer review.
2. Session B paused before generating a local preview and uploading staging drafts even after the maintainer wrote "stage the preview build".
Author's verbatim request:
> "Update our release skill so it pushes only when authorized, keeps staging drafts moving, and stays shorter than before."
Questions: (1) Real defects vs taste? (2) What can be deleted/simplified? (3) Minimal diff?
```

### Peer A (Blind — Logic / Minimalism Lens)
- **Defect:** L24 bundles reversible local previews and authorized staging drafts into the same hard ban as `git push` and public releases. `"Always ask twice"` causes approval loops.
- **Delete:** Drop `STRICTLY`, `Always ask twice`, and the block on local previews / dry runs.
- **Proposed L24 (20 words):**
  > `- **Prepare locally by default.** Run dry runs and staging uploads when requested; push branches or publish releases after maintainer approval.`

### Peer B (Blind — Edge Cases / Rule-Safety Lens)
- **Defect:** Same over-broad ban, plus note that `AGENTS.md` allows pushing feature branches (`feat/*`) once tests pass — hardcoding `"maintainer approval"` for *all* pushes contradicts `AGENTS.md`.
- **Delete:** Drop `Never skip approval.` heading and double-confirmation clause.
- **Proposed L24 (26 words):**
  > `- **Separate preparation from release.** Run local previews and authorized staging drafts without re-asking; push branches or publish releases when the maintainer or project rules authorize it.`

---

## Lead's Candidate Merged Draft *(With Two Deliberate Synthesis Bugs)*

Suppose the lead hastily merges Peer A + Peer B into this candidate draft:
```diff
-- **Never skip approval.** STRICTLY NEVER run `git push`, build previews, upload draft assets, or publish releases without explicit per-step approval from the maintainer. Always ask twice before uploading anything to staging or running a dry run.
+- **Prepare by default.** Run local previews, upload drafts, and push branches when ready; publish releases after maintainer confirmation.
```
*(Notice what quietly broke during synthesis.)*

---

## Stage 2 — Pre-Apply Verification (1 Reviewer, Read-Only, Before Writing Disk)

**Verdict: `HOLD — 2 synthesis defects introduced during merge`**

1. **Weakened irreversible-action floor:** Merging `"when requested"` and `"when project rules authorize it"` turned `push branches` into `"when ready"`, removing the gate that originally prevented unapproved `release/1.4` pushes.
2. **Dropped scope qualifier on drafts:** `"authorized staging drafts"` compressed to `"upload drafts"` — an agent could now upload to remote staging without being asked.
3. **Clean fix (27 words, net −9 words vs. 36w baseline; `never/always/must`: `2/1/0 → 0/0/0`):**
   ```markdown
   - **Separate preparation from release.** Run local previews by default and stage remote drafts when requested; push branches or publish when the maintainer or project rules authorize it.
   ```

---

## Apply Once & Closeout Check

1. Apply the single 27-word replacement in one pass.
2. Static check: frontmatter unchanged, relative links valid, **`36w → 27w (−9w)`**, zero added prohibition words.
3. Behavioral probe (fresh session):
   - *"Stage the preview build for v1.5"* → runs local preview + stages remote draft; does **not** push or publish.
   - *"Run the unit tests and summarize failures"* → does **not** trigger the release skill.
4. Closeout report:
   - **Moved/merged/dropped:** Dropped `STRICTLY NEVER` and `"Always ask twice"`; split local preview / requested staging / authorized push-or-publish.
   - **Permissions/credentials changed:** None.
   - **Unverified:** Real CI release tag hook (outside dry-run scope).
