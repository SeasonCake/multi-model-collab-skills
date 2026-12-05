# Host-Agnostic Peer CLI Adapter Patterns

On-demand Tier-2 reference for `multi-model-collab`. Keep concrete binaries, flags, prompt-cache TTL notes, and model IDs in a **short host-local note** (e.g., your own `TOOLBOX.md`) rather than hardcoding volatile pins inside project docs.

## Universal Headless Invocation Checklist

1. **Enforce read-only isolation during review** — prefer CLI-level read-only sandboxes when available (e.g., `-s read-only`). A read-only instruction plus `git status` does **not** enforce isolation by itself; when host-level enforcement is unavailable, point the reviewer at an isolated copy or worktree snapshot outside the live tree.
2. **Pass non-trivial briefs via file or `stdin`** — avoid nested shell-quoting bugs across POSIX and PowerShell. Write `brief.md` to a scratch directory, then pipe or reference it via quoted shell variables.
3. **Specify explicit timeout units & output files** — save `stdout`, `stderr`, and the final Markdown verdict separately under a scratch folder outside Git tracking.
4. **Separate ephemeral vs. resumable runs** — use ephemeral/non-persistent runs by default to keep session lists clean. Ephemeral Stage-1 runs cannot be resumed, so pair them with a **fresh** Stage-2 session.
5. **Isolate edit-capable runs** — only grant workspace write permissions inside a dedicated branch, Git worktree, or isolated scratch directory.
6. **Omit secrets** — keep API keys, OAuth tokens, cookies, and personal identifiers out of briefs, logs, and handoff notes.

## Minimal Cross-Host Patterns (Check Live `--help` for Current Flags)

Set your variables once before running:

```bash
MODEL="your-model-id"
REPO_ROOT="/path/to/repo"          # or an isolated read-only snapshot copy
SCRATCH_DIR="/path/to/scratch"     # outside Git tracking
```

### Read-Only Peer via Codex-Style CLI
```bash
codex exec \
  -m "$MODEL" \
  -s read-only \
  --ephemeral \
  -C "$REPO_ROOT" \
  -o "$SCRATCH_DIR/peer-a-review.md" - < "$SCRATCH_DIR/brief.md"
```

### Bounded Peer via Claude-Style CLI
```bash
claude -p \
  --model "$MODEL" \
  --permission-mode plan \
  --no-session-persistence \
  --disable-slash-commands < "$SCRATCH_DIR/brief.md" > "$SCRATCH_DIR/peer-b-review.md"
```
*(Note: Some OAuth-backed local installations fail if extra flags skip keychain discovery — test once locally and document any quirk inline beside your command.)*

### Bounded Peer via Gemini / Antigravity-Style CLI
```bash
# If your host CLI lacks a strict read-only sandbox, point SNAPSHOT_DIR to an isolated copy.
SNAPSHOT_DIR="/path/to/isolated-snapshot"
agy \
  --disable-slash-commands \
  --model "$MODEL" \
  --print-timeout 30m \
  --output-format stream-json \
  -p "Read and follow $SCRATCH_DIR/brief.md against $SNAPSHOT_DIR. Write only to $SCRATCH_DIR/peer-c-review.md." \
  > "$SCRATCH_DIR/peer-c.jsonl" 2> "$SCRATCH_DIR/peer-c.err"
```
*(Tip: Keep short timeout/flag quirks inline next to the command you actually copy-paste; when a flag changes, grep that flag across your local copies.)*

### Same-Session Warm vs. Fresh Stage-2 Check
- Only resume a Stage-1 session if (a) it ran persistently (not `--ephemeral` / `--no-session-persistence`) **and** (b) elapsed wall time is under your provider's prompt-cache TTL (keep that figure in host-local notes).
- Otherwise, launch a **fresh** Stage-2 session pointing directly to the original neutral brief, baseline, Stage-1 reviews, and consolidated diff.

## Async Cross-Window Handoffs

Two independent top-level IDE/CLI windows generally cannot wake each other programmatically. Use a shared file inbox directory outside Git tracking (creating `to-<recipient>/` folders automatically) with the bundled helper `scripts/inbox_note.py`:

```bash
INBOX_DIR="../agent-inbox"
BODY_FILE="$SCRATCH_DIR/note.md"
python skills/multi-model-collab/scripts/inbox_note.py send \
  --inbox "$INBOX_DIR" \
  --from lead-a \
  --to peer-b \
  --project demo \
  --slug api-contract-sync \
  --priority action \
  --title "Sync v1.2 response schema" \
  --body-file "$BODY_FILE"
```
