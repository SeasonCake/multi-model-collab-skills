# Durable Roles & Volatile Model Assignments

*Separate **durable roles** (which rarely change) from **dated model assignments** (which change every release cycle). Check live model availability before locking a run.*

## 1. Durable Roles (Stable)

| Role | Access | Primary Responsibility | Typical Output |
| :--- | :--- | :--- | :--- |
| **Active Lead** | Read/write (main tree) | Scope work, write briefs, edit or integrate approved changes, maintain project status docs | Working code/docs + concise report |
| **Blind Peer Reviewer** | Read-only | Inspect code diffs, logic, edge cases, rule drift, and delete-line opportunities without seeing sibling reviews | Short structured critique (`defects` vs `taste`) |
| **Stage-2 Verifier** | Read-only | Inspect the **merged draft before edits are applied** to catch synthesis regressions (dropped qualifiers, weakened floors, wrong counts) | `APPROVE` / `APPROVE WITH TWEAKS` / `HOLD` |
| **Scoped Worker** | Read/write (assigned slice or branch) | Execute an independent, decomposable sub-task from a self-contained brief | Patch + scoped check output + proposals |
| **Stall Monitor** *(optional)* | Read-only (lightweight) | Unattended multi-worker deadlock checks **only** when a dropped handoff can deadlock the run; retire immediately after | Wake-up ping (never does the work itself) |

## 2. Current Model Assignments *(Volatile — Updated YYYY-MM-DD)*

| Role | Assigned Model Family / Tier | Host / CLI | Reason / Host-Local Notes |
| :--- | :--- | :--- | :--- |
| **Active Lead** | `<e.g., Gemini flagship>` | `<IDE / CLI>` | Main workhorse pool |
| **Peer Reviewer A (Logic / Diff)** | `<e.g., GPT reasoning tier>` | `<headless read-only CLI>` | Strict read-only sandbox for code/math/diff sweeps |
| **Peer Reviewer B (Semantics / Logs)** | `<e.g., Claude flagship>` | `<headless CLI, bounded>` | Record provider prompt-cache TTL in host-local notes |
| **Copy / Language Polish** | `<e.g., DeepSeek / fast tier>` | `<headless CLI>` | Optional native-language proofreading |
| **Stall Monitor** *(only if needed)* | `<fast / low-cost tier>` | `<swarm / scheduler>` | Reserve flagship tiers for core engineering & creative work |

*Review this bottom table whenever subscriptions, quotas, or model lineups shift. Leave the top table untouched unless your actual workflow changes.*
