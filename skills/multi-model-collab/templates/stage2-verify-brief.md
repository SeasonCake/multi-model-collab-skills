# Stage 2 Pre-Apply Merged-Draft Verification Brief

*Run this **once, before applying edits** to live files, when merging inputs from multiple reviewers or touching sensitive rules/state. Resume a persistent Stage-1 session only while its provider cache is warm; if Stage 1 ran ephemerally or sat idle past the cache TTL, start a fresh session.*

- **Topic:** `<short-topic>`
- **Scope / Access:** Strictly read-only on all live files (or an isolated copy if the host lacks read-only enforcement). Write output ONLY to `<output-path>`.
- **Inputs:**
  - Original neutral Stage-1 brief: `<path-to-blind-brief.md>`
  - Baseline commit / tag / snapshot: `<tag-or-sha>`
  - All Stage-1 blind reviews: `<paths>`
  - Exact consolidated candidate diff below

## 1. Convergence & Divergences
- **Where reviewers converged:** `<1–3 bullets>`
- **Open divergences & lead's resolution:**
  - `<Divergence A>`: adopted `<Reviewer X>` because `<reason>`

## 2. Specific Cross-Checks to Verify
1. `<Check citation / step number / line anchor>`
2. `<Check authorization scope, causal claim, or scope qualifier>`

## 3. Exact Consolidated Candidate Diff
```diff
<Paste the exact unified diff to be applied — verify word counts and target lines.>
```

## 4. Required Output (Concise)
1. **Verdict:** `APPROVE`, `APPROVE WITH TWEAKS`, or `HOLD`.
2. **Cross-Check Results:** Explicit `CONFIRMED` or `CORRECTED` for each item in §2.
3. **Synthesis Defects Only:** Flag any defect **introduced while merging** — dropped scope qualifiers (`can`, `when asked`, `for X only`), weakened permission/safety floors, wrong execution order, duplicated lines, inaccurate word-count/metric labels, or over-claims. *(Do not restart open-ended brainstorming.)*
4. **Verification Needed:** Smallest static + behavioral checks (if any) required after applying.
