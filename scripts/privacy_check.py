#!/usr/bin/env python3
"""Strict regex privacy & sanitization gate before publishing or committing.

Scans repository text files matching the allowlist (.md, .py, .yml, .yaml, .txt,
.json, .toml, .sh, .ps1, plus LICENSE, .gitignore, .gitattributes) for local
home paths, personal emails, common API key/token patterns, and UUID literals.
Binary files (such as JPEG images) and other extensions are skipped.

Output intentionally reports ONLY `file:line [rule-id]` — never printing raw
extra regex terms or matched secret values (safe for CI logs).

Pass --extra-terms-file (stored OUTSIDE the repository) to check private project
or account terms without committing those strings.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IGNORE_DIRS = {".git", "__pycache__", "node_modules"}
TEXT_EXTS = {".md", ".py", ".yml", ".yaml", ".txt", ".json", ".toml", ".sh", ".ps1"}
SPECIAL_NAMES = {"LICENSE", ".gitignore", ".gitattributes"}

BUILTIN_RULES: list[tuple[str, re.Pattern[str]]] = [
    ("win-user-path", re.compile(r"[A-Za-z]:\\Users\\[^\\/\s]+", re.I)),
    ("win-user-fwd-path", re.compile(r"[A-Za-z]:/Users/[^/\s]+", re.I)),
    ("posix-home-path", re.compile(r"(?:/Users/|/home/)[A-Za-z0-9._-]+")),
    ("win-drive-path", re.compile(r"\b[C-Z]:[\\/][A-Za-z0-9_.-]+", re.I)),
    (
        "provider-token",
        re.compile(
            r"\b(?:"
            r"gh[pousr]_[A-Za-z0-9]{20,}|"
            r"github_pat_[A-Za-z0-9_]{20,}|"
            r"sk-[A-Za-z0-9-]{20,}|"
            r"AIza[0-9A-Za-z_-]{30,}|"
            r"AKIA[0-9A-Z]{16}|"
            r"hf_[A-Za-z0-9]{20,}|"
            r"xox[baprs]-[A-Za-z0-9-]{10,}"
            r")\b"
        ),
    ),
    ("private-key-pem", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("email-address", re.compile(r"\b[A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b")),
    ("uuid-v4", re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}\b", re.I)),
]

ALLOWED_EMAIL_DOMAINS = frozenset({
    "users.noreply.github.com",
    "example.com",
    "example.org",
})


def main() -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Scan allowlisted repository text files (.md, .py, .yml, .yaml, .txt, .json, "
            ".toml, .sh, .ps1, LICENSE, .gitignore, .gitattributes) for private data leaks. "
            "Prints only file:line and rule ID (never matched values or extra patterns)."
        )
    )
    parser.add_argument(
        "--extra-terms-file",
        type=Path,
        default=None,
        help="Optional local-only file outside the repo (one case-insensitive regex per line; # comments allowed).",
    )
    args = parser.parse_args()

    rules = list(BUILTIN_RULES)
    if args.extra_terms_file is not None:
        if not args.extra_terms_file.is_file():
            print("ERROR: extra terms file not found.", file=sys.stderr)
            return 2
        try:
            extra_text = args.extra_terms_file.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            print("ERROR: extra terms file must be valid UTF-8.", file=sys.stderr)
            return 2
        for idx, line in enumerate(extra_text.splitlines(), 1):
            raw = line.strip()
            if not raw or raw.startswith("#"):
                continue
            try:
                rules.append((f"extra:{idx}", re.compile(raw, re.I)))
            except re.error:
                print(f"ERROR: invalid regex on line {idx} of extra terms file.", file=sys.stderr)
                return 2

    hits: list[str] = []
    skipped_non_utf8: list[str] = []
    scanned = 0
    self_path = Path(__file__).resolve()

    for p in sorted(ROOT.rglob("*")):
        if any(part in IGNORE_DIRS for part in p.parts) or not p.is_file():
            continue
        if p.resolve() == self_path:
            continue
        if p.suffix.lower() not in TEXT_EXTS and p.name not in SPECIAL_NAMES:
            continue
        rel = p.relative_to(ROOT).as_posix()
        try:
            text = p.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            skipped_non_utf8.append(rel)
            continue
        scanned += 1
        for lineno, line in enumerate(text.splitlines(), 1):
            for rule_id, pat in rules:
                for m in pat.finditer(line):
                    if rule_id == "email-address" and m.group(1).lower() in ALLOWED_EMAIL_DOMAINS:
                        continue
                    hits.append(f"{rel}:{lineno} [{rule_id}]")

    print(f"Scanned {scanned} allowlisted UTF-8 text files with {len(rules)} rules.")
    if skipped_non_utf8:
        print(f"WARNING — skipped {len(skipped_non_utf8)} non-UTF-8 file(s): {skipped_non_utf8}", file=sys.stderr)
        return 1
    if hits:
        print(f"FAIL — {len(hits)} privacy/sanitization match(es) (values redacted):", file=sys.stderr)
        for h in hits:
            print(f"  - {h}", file=sys.stderr)
        return 1
    print("PASS — 0 privacy/sanitization hits.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
