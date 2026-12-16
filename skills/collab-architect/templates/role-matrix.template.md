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

*Frame rows as **work styles and brief cues** (why to pick a family when staffing is open, and what to check on return) — not fault lists, rankings, or permanent task exclusions. Any family can own full or scoped implementation on disjoint paths or its own worktree; explicit author assignments retain their full scope.*

| Role | Assigned Model Family / Tier | Host / CLI | Work Style / Brief Cues |
| :--- | :--- | :--- | :--- |
| **Active Lead** | `<host-native flagship>` | `<IDE / CLI>` | Coordinates plan, briefs, integration, and verification; freely dispatches peers by fit |
| **Implementation / Audit Peer A** | `<e.g., GPT reasoning tier>` | `<headless CLI>` | Edge cases, contracts, deep debugging, cross-file engineering; run read-only for reviews, unboxed + owned paths for builds |
| **Implementation / Review Peer B** | `<e.g., Claude flagship>` | `<headless CLI>` | Architecture, cohesive multi-file work, narrative pacing; track prompt-cache TTL in host-local notes |
| **Implementation / Fast-Turnaround Peer C** | `<e.g., DeepSeek active default>` | `<headless CLI>` | Fast-turnaround coding, cross-file refactors, audits, native-language copy; verify cited paths against source |
| **Implementation / Multimodal Peer D** | `<e.g., Gemini flagship>` | `<IDE / headless CLI>` | Interactive UI/prototyping, parallel tracks, native audio/video/image review; verify counts/text by crop or script |
| **Stall Monitor** *(only if needed)* | `<fast / low-cost tier>` | `<swarm / scheduler>` | Reserve flagship tiers for core engineering & creative work |

*Review this bottom table whenever subscriptions, quotas, or model lineups shift. Leave the top table untouched unless your actual workflow changes.*
