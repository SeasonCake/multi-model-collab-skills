# Stage 1 Blind Peer Review Brief

*Send the **exact same neutral brief** to each independent reviewer. Do not share another reviewer's output before Stage 1 finishes.*

- **Review ID / Topic:** `<short-topic>`
- **Date:** `<YYYY-MM-DD>`
- **Scope / Access:** Strictly read-only on live files. Write your review ONLY to `<output-path>`.
- **Word Budget:** Keep response under `<e.g., 800>` words. Focus on concrete defects, missing evidence, and simplifications.

## 1. Author's Goal & Verbatim Words
> "<Paste the author's exact request or decision verbatim, with date/time if relevant.>"

## 2. Neutral Factual Context
- **Artifact(s) to inspect:**
  - `<relative/path/to/file-or-diff>` (baseline commit/tag: `<tag-or-sha>`)
- **What changed or went wrong (observations only — no leading conclusion):**
  - `<Observable fact 1 with file:line or log step>`
  - `<Observable fact 2>`
- **Hard constraints / non-goals (do not propose changing these):**
  - `<Accepted look/feel, API contract, or untouched scope>`

## 3. Questions to Answer
1. **Defects & Risks:** What concrete defects, edge cases, misreads of the author's request, or weakened safeguards do you see? Cite exact lines or steps. Separate **real defects** from **taste/optional polish**.
2. **Delete-Line Test (required):** *What can be deleted, merged, or simplified without losing required behavior?*
3. **Minimal Proposed Change:** Give the smallest exact diff or ranked options (1–3 max) with trade-offs. Name a "do nothing / leave untouched" option if the evidence does not warrant a change.
4. **Unverified:** Explicitly list anything you could not verify directly from the provided files or logs.
