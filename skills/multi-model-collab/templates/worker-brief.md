# Self-Contained Worker / Subagent Brief

*Workers often do **not** read skills loaded only by the coordinator. State every required rule, boundary, and cap directly here.*

- **Role / Slice:** `<narrow role name>`
- **Workspace & Ownership:**
  - **May edit ONLY:** `<explicit file/folder list or branch>`
  - **Read-only / Do NOT modify:** `<shared files, accepted UI/behaviors, unrelated modules>`
- **Hard Round / Polling Cap:** Max `<1–2>` implementation/review passes + `1` targeted closure check. Do not poll in a loop; finish and report when blocked or done.

## Goal & Verbatim Author Request
> "<Exact author quote or concrete acceptance criteria>"

## Scope Distinction
- **Prepare vs. Publish:** Prepare `<build / draft / report / patch>` locally. Leave irreversible actions (`publish`, `push`, `delete`, or spending real money, paid credits or assets with material value) to the lead, who asks only if neither the author nor project rules already authorize them. Routine use of free, non-redeemable in-game currency during authorized testing needs no separate approval.
- **Extras Beyond Scope:** If you spot nice-to-have improvements outside this slice, log them under **Proposals** instead of applying them silently.

## Verification & Done Condition
1. Run `<scoped check/test command>` covering the changed behavior.
2. Separate **code-diff review** (against the verbatim request) from **visual/runtime inspection** (at real speed/size if UI/media).
3. If an external reviewer issues `FAIL`, report the original `FAIL` verdict verbatim alongside your findings — never relabel it `PASS`.
4. Return: (a) files changed, (b) checks run & outputs, (c) unverified items, (d) any out-of-scope proposals.
