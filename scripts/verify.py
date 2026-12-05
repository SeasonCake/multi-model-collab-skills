#!/usr/bin/env python3
"""Zero-dependency repository validator for multi-model-collab-skills.

Checks:
- Supported single-line YAML frontmatter subset (requires strictly `name` and
  `description` keys as a portability convention; agentskills.io also permits
  optional keys). Rejects multiline/indented scalars, YAML null/bool/collection
  literals, consecutive hyphens (`--`), and names not matching their directory.
- Word count and `never / always / must` count + density per 100 words for each
  SKILL.md (distinct from `do not` audits noted separately in case studies).
- Relative Markdown links (including angle-bracket paths with spaces, containment
  inside the repository root, local image files, and GitHub-style heading slugs).
- UTF-8 encoding without BOM, LF line endings (no CRLF) on text files.
- Absence of stray .bak files inside skills/.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
# agentskills.io: lowercase ASCII alphanumeric + single hyphens, <= 64 chars
NAME_RE = re.compile(r"^(?!.*--)[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\r\n]+)\)")
TEXT_EXTS = {".md", ".py", ".yml", ".yaml", ".txt", ".json"}
IGNORE_DIRS = {".git", "__pycache__", "node_modules"}
DISALLOWED_YAML_LITERALS = {"null", "~", "true", "false", "yes", "no", "[]", "{}"}

INLINE_CODE_RE = re.compile(r"`[^`]*`")
FENCE_RE = re.compile(r"```[\s\S]*?```")


def slugify_github(heading: str) -> str:
    """Approximate GitHub Markdown heading anchor slug (preserving double hyphens)."""
    s = heading.strip().lower()
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"[^\w\s\-\u4e00-\u9fff]", "", s)
    s = re.sub(r"\s", "-", s)
    return s


def extract_headings(text: str) -> set[str]:
    clean = FENCE_RE.sub("", text)
    counts: dict[str, int] = {}
    anchors: set[str] = set()
    for line in clean.splitlines():
        m = re.match(r"^#{1,6}\s+(.+?)\s*#*$", line)
        if not m:
            continue
        base = slugify_github(m.group(1))
        n = counts.get(base, 0)
        anchors.add(base if n == 0 else f"{base}-{n}")
        counts[base] = n + 1
    return anchors


def unquote_scalar(raw: str, rel: str, key: str, errors: list[str]) -> str:
    s = raw.strip()
    if not s:
        return ""
    if s in {"|", ">", "|-", ">-", "|+", ">+"}:
        errors.append(f"{rel}: frontmatter key {key!r} uses block scalar (use single-line scalar)")
        return ""
    if (s.startswith('"') and s.endswith('"') and len(s) >= 2) or (
        s.startswith("'") and s.endswith("'") and len(s) >= 2
    ):
        return s[1:-1].strip()
    if s.lower() in DISALLOWED_YAML_LITERALS or s.startswith(("[", "{")):
        errors.append(f"{rel}: frontmatter key {key!r} has non-string YAML literal {s!r}")
        return ""
    if ": " in s or " #" in s:
        errors.append(f"{rel}: frontmatter key {key!r} contains unquoted ': ' or ' #' (quote the string)")
        return ""
    return s


def parse_frontmatter(text: str, rel: str, errors: list[str]) -> dict[str, str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0] != "---":
        errors.append(f"{rel}: missing opening '---' YAML frontmatter")
        return {}
    try:
        end = lines.index("---", 1)
    except ValueError:
        errors.append(f"{rel}: missing closing '---' YAML frontmatter")
        return {}
    data: dict[str, str] = {}
    for ln in lines[1:end]:
        if not ln.strip() or ln.lstrip().startswith("#"):
            continue
        if ":" not in ln or ln[0].isspace():
            errors.append(f"{rel}: unsupported multiline/indented frontmatter line (single-line subset only): {ln!r}")
            continue
        k, v = ln.split(":", 1)
        key = k.strip()
        if key in data:
            errors.append(f"{rel}: duplicate frontmatter key {key!r}")
            continue
        data[key] = unquote_scalar(v, rel, key, errors)
    return data


def prohibition_stats(text: str) -> tuple[int, dict[str, int], float]:
    words = len(text.split())
    stripped = INLINE_CODE_RE.sub("", FENCE_RE.sub("", text)).lower()
    counts = {k: len(re.findall(rf"\b{k}\b", stripped)) for k in ("never", "always", "must")}
    total = sum(counts.values())
    density = (total / words * 100.0) if words else 0.0
    return words, counts, density


def parse_link_target(raw: str) -> str:
    s = raw.strip()
    if s.startswith("<"):
        close = s.find(">")
        if close != -1:
            return s[1:close].strip()
    # Strip optional title (`path "title"` or `path 'title'`)
    m = re.match(r'^(\S+)(?:\s+["\'].*["\'])?$', s)
    return m.group(1) if m else s


def check_skills(errors: list[str]) -> None:
    if not SKILLS_DIR.is_dir():
        errors.append("skills/ directory missing")
        return
    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        errors.append("No skill directories found under skills/")
        return

    print("=== Skill Frontmatter, Size & Tone Metrics ===")
    for sdir in skill_dirs:
        sfile = sdir / "SKILL.md"
        rel = sfile.relative_to(ROOT).as_posix()
        if not sfile.is_file():
            errors.append(f"{sdir.relative_to(ROOT).as_posix()}: missing SKILL.md")
            continue
        raw = sfile.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{rel}: invalid UTF-8 ({exc})")
            continue
        fm = parse_frontmatter(text, rel, errors)
        keys = set(fm.keys())
        if keys != {"name", "description"}:
            errors.append(
                f"{rel}: repo convention requires strictly ['name', 'description'], got {sorted(keys)}"
            )
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if name != sdir.name:
            errors.append(f"{rel}: frontmatter name {name!r} != directory {sdir.name!r}")
        if not NAME_RE.fullmatch(name):
            errors.append(
                f"{rel}: invalid skill name {name!r} (lowercase a-z/0-9, single hyphens, <=64 chars)"
            )
        if not desc or len(desc) > 1024:
            errors.append(f"{rel}: description length {len(desc)} must be 1..1024")
        words, counts, density = prohibition_stats(text)
        lines = len(text.splitlines())
        print(
            f"  {name:20s}  {lines:2d}L  {words:4d}w  desc={len(desc):3d}c  "
            f"never/always/must={counts['never']}/{counts['always']}/{counts['must']}  "
            f"density={density:.2f}/100w"
        )
        if words > 1200:
            errors.append(f"{rel}: SKILL.md exceeds 1200w sanity threshold ({words}w)")

    baks = list(SKILLS_DIR.rglob("*.bak*"))
    if baks:
        errors.append(f"Stray backup files inside skills/: {[b.as_posix() for b in baks]}")


def iter_repo_files() -> list[Path]:
    out: list[Path] = []
    for p in ROOT.rglob("*"):
        if any(part in IGNORE_DIRS for part in p.parts):
            continue
        if p.is_file():
            out.append(p)
    return sorted(out)


def check_encoding_and_links(errors: list[str]) -> None:
    files = iter_repo_files()
    md_files = [p for p in files if p.suffix.lower() == ".md"]
    decoded_md: dict[Path, str] = {}
    heading_cache: dict[Path, set[str]] = {}
    root_resolved = ROOT.resolve()

    for p in files:
        if p.suffix.lower() in TEXT_EXTS or p.name in {"LICENSE", ".gitignore", ".gitattributes"}:
            raw = p.read_bytes()
            rel = p.relative_to(ROOT).as_posix()
            if raw.startswith(b"\xef\xbb\xbf"):
                errors.append(f"{rel}: contains UTF-8 BOM")
            if b"\r\n" in raw:
                errors.append(f"{rel}: contains CRLF line endings (expected LF)")
            try:
                text = raw.decode("utf-8")
                if p.suffix.lower() == ".md":
                    decoded_md[p.resolve()] = text
            except UnicodeDecodeError as exc:
                errors.append(f"{rel}: invalid UTF-8 ({exc})")

    link_count = 0
    for md in md_files:
        text = decoded_md.get(md.resolve())
        if text is None:
            continue
        no_code = INLINE_CODE_RE.sub("", FENCE_RE.sub("", text))
        rel_md = md.relative_to(ROOT).as_posix()
        for m in LINK_RE.finditer(no_code):
            target = parse_link_target(m.group(1))
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            link_count += 1
            path_part, _, frag = target.partition("#")
            dest = (md.parent / path_part).resolve() if path_part else md.resolve()
            if not dest.is_relative_to(root_resolved):
                errors.append(f"{rel_md}: relative link escapes repository root -> {target}")
                continue
            if not dest.exists():
                errors.append(f"{rel_md}: broken relative link -> {target}")
                continue
            if frag and dest.is_file() and dest.suffix.lower() == ".md":
                if dest not in decoded_md:
                    errors.append(f"{rel_md}: cannot verify anchor #{frag} in unreadable file -> {target}")
                    continue
                if dest not in heading_cache:
                    heading_cache[dest] = extract_headings(decoded_md[dest])
                if frag.lower() not in heading_cache[dest]:
                    errors.append(
                        f"{rel_md}: missing heading anchor #{frag} in {dest.relative_to(root_resolved).as_posix()}"
                    )

    print(
        f"\n=== Encoding & Links ===\n"
        f"  Checked {len(files)} files ({len(md_files)} Markdown), {link_count} relative links."
    )


def main() -> int:
    errors: list[str] = []
    check_skills(errors)
    check_encoding_and_links(errors)

    if errors:
        print("\nFAIL — issues found:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print("\nPASS — all repository checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
