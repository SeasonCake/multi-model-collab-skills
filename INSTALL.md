# Installation Guide

Every skill under `skills/` follows the open [Agent Skills specification](https://agentskills.io/specification). The specification requires `name` and `description` and allows optional fields (`license`, `compatibility`, `metadata`, `allowed-tools`); as a portability convention, this repository uses **only `name` and `description`**, with zero runtime dependencies and plain Markdown references/templates.

Install **all three skills**, or copy only the folder(s) you need:
- `skills/multi-model-collab` — ready-to-use cross-model review, briefs, and bundled `scripts/inbox_note.py` (**Give a Fish**)
- `skills/rule-governance` — ready-to-use rule & skill audit / slimming (**Give a Fish**)
- `skills/collab-architect` — interactive workflow design workshop (**Teach to Fish**)

---

## Option A — Project-Local Install (Host-Dependent Path)

Skill discovery roots depend on the host you run. Check your host's current docs if unsure:

```bash
# POSIX — Codex CLI and hosts scanning .agents/skills/
TARGET_REPO="/path/to/your-repo"
mkdir -p "$TARGET_REPO/.agents/skills"
cp -R skills/* "$TARGET_REPO/.agents/skills/"

# POSIX — Claude Code project-local skills
mkdir -p "$TARGET_REPO/.claude/skills"
cp -R skills/* "$TARGET_REPO/.claude/skills/"
```

```powershell
# PowerShell (Windows) — Codex CLI and hosts scanning .agents\skills\
$TargetRepo = "path\to\your-repo"
New-Item -ItemType Directory -Force "$TargetRepo\.agents\skills" | Out-Null
Copy-Item -Recurse -Force skills\* "$TargetRepo\.agents\skills\"
```

## Option B — User-Global Install by Host

Copy `skills/<skill-name>` into the global skill directory documented for your host:

| Host | Typical User Skill Root *(verify in your host's docs)* | Reference |
| :--- | :--- | :--- |
| **Codex CLI** | `~/.agents/skills/` (or `<workspace>/.agents/skills/`) | [Codex CLI reference](https://developers.openai.com/codex/cli/reference) |
| **Claude Code** | `~/.claude/skills/` (or `<repo>/.claude/skills/`) | [Claude Code skills docs](https://code.claude.com/docs/en/skills) |
| **Antigravity / Gemini** | Check whether you run the **IDE app** or **CLI** (`~/.gemini/antigravity/skills/` vs. configured `~/.gemini/.../skills/` root; workspace `<repo>/.agents/skills/` where supported) | [Antigravity skills docs](https://antigravity.google/docs/ide/skills) |
| **Cursor** | `~/.cursor/skills/` (or `<repo>/.cursor/skills/`) | Check local Cursor skills configuration |

> **Keeping two copies in sync?** Keep one canonical folder and mirror edits byte-identically (verify with `sha256sum` or `Get-FileHash`), or use a directory symlink/junction if your host resolves reparse points cleanly. **Keep backups outside any skill discovery root** so agents do not load duplicate skills.

## Verify Your Source Clone

*(The two repository validators live under `scripts/` in the source clone; a skills-only copy does not include them.)*

```bash
python scripts/verify.py
python scripts/privacy_check.py
```

Both scripts require only Python 3.10+ from the standard library.

## Optional: Async File-Inbox Helper

`inbox_note.py` is bundled inside `skills/multi-model-collab/scripts/inbox_note.py`, so it is included even in a skills-only install. Keep your inbox directory **outside** Git tracking on a regular local path (for example, `../agent-inbox`; cloud-sync placeholder folders such as OneDrive can expose Windows reparse-point attributes and be refused). Handled notes archive per recipient under `archive/to-<recipient>/` using no-clobber semantics.

```bash
INBOX_DIR="../agent-inbox"
SCRIPT="skills/multi-model-collab/scripts/inbox_note.py"
BODY_FILE="./draft.md"

# Send a note from a UTF-8 file (or pass --body-file - for stdin)
python "$SCRIPT" send \
  --inbox "$INBOX_DIR" \
  --from lead-a --to peer-b \
  --project my-app --slug review-auth \
  --priority action --title "Review auth token refresh diff" \
  --body-file "$BODY_FILE"

# List open notes safely (skips symlinks, strips control characters)
python "$SCRIPT" list --inbox "$INBOX_DIR" --to peer-b

# Read a note safely (single-segment .md filename only)
NOTE_FILE="20261206-000000-lead-a-review-auth.md"
python "$SCRIPT" read --inbox "$INBOX_DIR" --to peer-b "$NOTE_FILE"

# Archive after handling (moves to archive/to-peer-b/, refuses overwrite)
python "$SCRIPT" archive --inbox "$INBOX_DIR" --to peer-b "$NOTE_FILE"
```
