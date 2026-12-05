#!/usr/bin/env python3
"""Portable zero-dependency file-based async handoff inbox CLI.

Store your inbox folder OUTSIDE Git tracking (e.g. ../agent-inbox).
Each recipient gets a flat subdirectory (<inbox>/to-<recipient>/); handled
notes archive per recipient under <inbox>/archive/to-<recipient>/ using
no-clobber semantics so notes across recipients never collide or overwrite.
"""

from __future__ import annotations

import argparse
import errno
import os
import re
import stat
import sys
from datetime import datetime, timezone
from pathlib import Path

SLUG_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,60}")
SAFE_FILE_RE = re.compile(r"[A-Za-z0-9._-]+\.md")
WINDOWS_RESERVED_STEMS = frozenset({
    "con", "prn", "aux", "nul",
    *(f"com{i}" for i in range(1, 10)),
    *(f"lpt{i}" for i in range(1, 10)),
})
CTRL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")


def configure_stdio() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")


def is_link_or_reparse(path: Path) -> bool:
    if not path.exists() and not path.is_symlink():
        return False
    if path.is_symlink():
        return True
    if hasattr(path, "is_junction") and path.is_junction():
        return True
    try:
        st = os.lstat(path)
    except OSError:
        return True
    if stat.S_ISLNK(st.st_mode):
        return True
    reparse_attr = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
    file_attrs = getattr(st, "st_file_attributes", 0)
    return bool(reparse_attr and (file_attrs & reparse_attr))


def sanitize_display(value: str) -> str:
    return CTRL_RE.sub(" ", value).strip()


def validate_token(val: str, field: str) -> str:
    if not SLUG_RE.fullmatch(val):
        raise SystemExit(f"Invalid {field} {val!r}: use lowercase ASCII letters, digits, and hyphens only.")
    if val in WINDOWS_RESERVED_STEMS:
        raise SystemExit(f"Invalid {field} {val!r}: reserved OS device name.")
    return val


def validate_filename(name: str) -> str:
    if not SAFE_FILE_RE.fullmatch(name) or ".." in name:
        raise SystemExit(f"Unsafe filename {name!r}: must be a single .md filename with no path separators.")
    stem = name.split(".", 1)[0].lower()
    if stem in WINDOWS_RESERVED_STEMS:
        raise SystemExit(f"Unsafe filename {name!r}: reserved OS device basename.")
    return name


def resolve_recipient_dir(inbox: Path, recipient: str, *, create: bool = False) -> tuple[Path, Path]:
    if is_link_or_reparse(inbox):
        raise SystemExit("Refusing to traverse symlink/reparse-point inbox root.")
    if create:
        inbox.mkdir(parents=True, exist_ok=True)
    inbox_root = inbox.resolve()
    raw_box = inbox_root / f"to-{recipient}"
    if is_link_or_reparse(raw_box):
        raise SystemExit(f"Refusing to traverse symlink/reparse-point directory: to-{recipient}")
    if create:
        raw_box.mkdir(exist_ok=True)
    box = raw_box.resolve()
    if box.parent != inbox_root:
        raise SystemExit("Recipient directory escaped inbox root.")
    return inbox_root, box


def resolve_note(box: Path, filename: str) -> Path:
    raw = box / filename
    if is_link_or_reparse(raw):
        raise SystemExit(f"Refusing to follow symlink/reparse-point note: {filename}")
    path = raw.resolve()
    if path.parent != box or not path.is_file():
        raise SystemExit(f"Note not found: {filename}")
    return path


def parse_header(path: Path) -> dict[str, str]:
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    if len(lines) < 3 or lines[0] != "---":
        return {}
    out: dict[str, str] = {}
    closed = False
    for ln in lines[1:]:
        if ln == "---":
            closed = True
            break
        if ":" in ln:
            k, v = ln.split(":", 1)
            out[k.strip()] = v.strip().strip('"')
    return out if closed else {}


def move_no_clobber(src: Path, dst: Path) -> None:
    """Move src -> dst without overwriting an existing dst (atomic hard-link first)."""
    try:
        os.link(src, dst)
    except FileExistsError:
        raise SystemExit(f"Refusing to overwrite existing archived note: {dst}")
    except OSError as exc:
        if exc.errno not in {errno.EXDEV, errno.EPERM, errno.EOPNOTSUPP, errno.EINVAL}:
            raise
        data = src.read_bytes()
        try:
            with dst.open("xb") as fh:
                fh.write(data)
        except FileExistsError:
            raise SystemExit(f"Refusing to overwrite existing archived note: {dst}")
    src.unlink()


def cmd_send(args: argparse.Namespace) -> int:
    sender = validate_token(args.sender, "--from")
    recipient = validate_token(args.to, "--to")
    project = validate_token(args.project, "--project")
    slug = validate_token(args.slug, "--slug")

    if args.body_file == "-":
        body = sys.stdin.buffer.read().decode("utf-8")
    else:
        body = Path(args.body_file).read_bytes().decode("utf-8")

    clean_title = sanitize_display(args.title)
    if not clean_title:
        raise SystemExit("Title must contain visible characters.")
    yaml_title = clean_title.replace("\\", "\\\\").replace('"', '\\"')

    now = datetime.now(timezone.utc)
    stamp = now.strftime("%Y%m%d-%H%M%S")
    iso = now.strftime("%Y-%m-%dT%H:%M:%SZ")

    _, dest_dir = resolve_recipient_dir(args.inbox, recipient, create=True)
    content = (
        "---\n"
        f"from: {sender}\n"
        f"to: {recipient}\n"
        f"project: {project}\n"
        f"created: {iso}\n"
        f"priority: {args.priority}\n"
        "status: open\n"
        f'title: "{yaml_title}"\n'
        "---\n\n"
        f"# {clean_title}\n\n"
        f"{body.rstrip()}\n"
    )

    dest = dest_dir / f"{stamp}-{sender}-{slug}.md"
    suffix = 1
    while True:
        try:
            with dest.open("x", encoding="utf-8", newline="\n") as fh:
                fh.write(content)
            break
        except FileExistsError:
            suffix += 1
            dest = dest_dir / f"{stamp}-{sender}-{slug}-{suffix}.md"

    print(f"CREATED: {dest}")
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    recipient = validate_token(args.to, "--to")
    if not args.inbox.exists():
        print("(empty — inbox directory does not exist yet)")
        return 0
    _, box = resolve_recipient_dir(args.inbox, recipient)
    if not box.is_dir():
        print("(empty — recipient directory does not exist yet)")
        return 0
    notes = sorted(
        p for p in box.iterdir()
        if p.suffix == ".md" and not is_link_or_reparse(p) and p.is_file()
    )
    if not notes:
        print("(empty — 0 open notes)")
        return 0
    for p in notes:
        meta = parse_header(p)
        prio = sanitize_display(meta.get("priority", "?"))
        proj = sanitize_display(meta.get("project", "?"))
        title = sanitize_display(meta.get("title", p.name))
        print(f"[{prio:6s}] [{proj}] {sanitize_display(p.name)} — {title}")
    return 0


def cmd_read(args: argparse.Namespace) -> int:
    recipient = validate_token(args.to, "--to")
    fname = validate_filename(args.filename)
    _, box = resolve_recipient_dir(args.inbox, recipient)
    path = resolve_note(box, fname)
    print(path.read_text(encoding="utf-8", errors="replace"), end="")
    return 0


def cmd_archive(args: argparse.Namespace) -> int:
    recipient = validate_token(args.to, "--to")
    fname = validate_filename(args.filename)
    inbox_root, box = resolve_recipient_dir(args.inbox, recipient)
    src = resolve_note(box, fname)

    arch_root = inbox_root / "archive"
    if is_link_or_reparse(arch_root):
        raise SystemExit("Refusing to traverse symlink/reparse-point archive directory.")
    arch_root.mkdir(exist_ok=True)
    arch_dir = arch_root / f"to-{recipient}"
    if is_link_or_reparse(arch_dir):
        raise SystemExit(f"Refusing to traverse symlink/reparse-point archive subdir: to-{recipient}")
    arch_dir.mkdir(exist_ok=True)
    dst_dir = arch_dir.resolve()
    if dst_dir.parent != arch_root.resolve():
        raise SystemExit("Archive directory escaped inbox root.")

    dst = dst_dir / fname
    move_no_clobber(src, dst)
    print(f"ARCHIVED: {dst}")
    return 0


def main() -> int:
    configure_stdio()
    parser = argparse.ArgumentParser(description="Portable async file-inbox CLI for multi-agent handoffs.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_send = sub.add_parser("send", help="Create a new timestamped handoff note (exclusive create).")
    p_send.add_argument("--inbox", type=Path, required=True, help="Root inbox directory (keep outside Git).")
    p_send.add_argument("--from", dest="sender", required=True, help="Sender slug (e.g. lead-a).")
    p_send.add_argument("--to", required=True, help="Recipient slug (e.g. peer-b).")
    p_send.add_argument("--project", required=True, help="Project slug.")
    p_send.add_argument("--slug", required=True, help="Short kebab-case topic slug.")
    p_send.add_argument("--priority", choices=("info", "action"), default="info")
    p_send.add_argument("--title", required=True, help="Short single-line note title.")
    p_send.add_argument("--body-file", required=True, help="UTF-8 Markdown body file path, or '-' for stdin.")
    p_send.set_defaults(func=cmd_send)

    p_list = sub.add_parser("list", help="List open notes safely without following symlinks.")
    p_list.add_argument("--inbox", type=Path, required=True)
    p_list.add_argument("--to", required=True)
    p_list.set_defaults(func=cmd_list)

    p_read = sub.add_parser("read", help="Read one note safely (single-segment filename only).")
    p_read.add_argument("--inbox", type=Path, required=True)
    p_read.add_argument("--to", required=True)
    p_read.add_argument("filename")
    p_read.set_defaults(func=cmd_read)

    p_arch = sub.add_parser("archive", help="Move a handled note to archive/to-<recipient>/ without overwriting.")
    p_arch.add_argument("--inbox", type=Path, required=True)
    p_arch.add_argument("--to", required=True)
    p_arch.add_argument("filename")
    p_arch.set_defaults(func=cmd_archive)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
