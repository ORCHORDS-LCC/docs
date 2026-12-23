#!/usr/bin/env python3
"""Standards citation gate for the public knowledge base.

Reads registry/standards_registry.csv (identifier -> status) and checks every
ISO / NIST citation in the scanned Markdown against it.

Exit codes:
  0  no failing citations
  1  at least one citation has an invalid status (or is unknown in --strict mode)
"""
from __future__ import annotations

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "registry" / "standards_registry.csv"
EXEMPTIONS = ROOT / "registry" / "citation_exemptions.txt"
DEFAULT_PATH = "docs"
# Files that deliberately quote invalid designators while recording corrections.
SKIP_NAMES = {"CHANGELOG.md"}

FAIL_STATUSES = {"invalid_designator", "invalid_edition", "not_a_standard"}
# `series_label` (for example "NIST SP 800" or "ISO 14000") names a series or
# family rather than one document; it is accepted without warning.
WARN_STATUSES = {"verify", "draft_not_published"}

_WS = re.compile(r"[\s\u00a0]+")

ISO_RE = re.compile(
    r"ISO(?:/(?:IEC|IEEE|IWA|TS|TR))*(?:\s+(?:TS|TR))?\s+\d{3,5}(?:-\d+)?(?::\d{4})?(?![0-9A-Za-z])"
)
NIST_RE = re.compile(
    r"NIST\s+(?:SP|IR|CSWP|FIPS|AI|TN|TR)\s+\d{3,4}(?:-\d+)?[A-Za-z]?(?:-\d+)?"
    r"(?:[rR]\d+)?(?:\s*Rev\.?\s*\d+)?(?![0-9A-Za-z])"
)
CITE_RE = re.compile(ISO_RE.pattern + "|" + NIST_RE.pattern)


def normalise(text: str) -> str:
    return _WS.sub(" ", text).strip()


def load_registry(path: Path = REGISTRY) -> dict[str, str]:
    with path.open(newline="", encoding="utf-8") as fh:
        return {normalise(row["key"]): row["status"] for row in csv.DictReader(fh)}


def load_exemptions(path: Path = EXEMPTIONS) -> set[tuple[str, str]]:
    """Load allowed (path, identifier) pairs, one per line, tab or pipe separated."""
    if not path.exists():
        return set()
    allowed: set[tuple[str, str]] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in re.split(r"\t|\s\|\s", line)]
        if len(parts) < 2:
            continue
        allowed.add((parts[0], normalise(parts[1])))
    return allowed


def iter_markdown(root: Path):
    for path in sorted(root.rglob("*.md")):
        if path.name in SKIP_NAMES:
            continue
        yield path


def changed_files(base: str) -> list[Path]:
    try:
        out = subprocess.check_output(
            ["git", "diff", "--name-only", "--diff-filter=AM", f"{base}...HEAD"],
            cwd=ROOT, text=True, stderr=subprocess.DEVNULL,
        )
    except Exception:
        return []
    return [ROOT / line for line in out.splitlines()
            if line.endswith(".md") and (ROOT / line).exists() and Path(line).name not in SKIP_NAMES]


def check(paths, registry, strict: bool = False, exemptions: set[tuple[str, str]] | None = None):
    errors, warnings, unknown = [], [], {}
    exemptions = exemptions or set()
    for path in paths:
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        try:
            rel = path.resolve().relative_to(ROOT).as_posix()
        except ValueError:
            rel = path.as_posix()
        for m in CITE_RE.finditer(text):
            key = normalise(m.group(0))
            if (rel, key) in exemptions:
                continue
            status = registry.get(key)
            if status is None:
                unknown[key] = unknown.get(key, 0) + 1
                if strict:
                    errors.append((path, key, "unregistered"))
                continue
            if status in FAIL_STATUSES:
                errors.append((path, key, status))
            elif status in WARN_STATUSES:
                warnings.append((path, key, status))
    return errors, warnings, unknown


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--path", default=DEFAULT_PATH, help="file or directory to scan (default: %(default)s)")
    ap.add_argument("--strict", action="store_true", help="treat identifiers absent from the registry as errors")
    ap.add_argument("--changed-base", help="git ref; scan only Markdown changed since this ref (strict mode implied)")
    args = ap.parse_args(argv)

    registry = load_registry()
    exemptions = load_exemptions()
    if args.changed_base:
        files = changed_files(args.changed_base)
        strict = True
    else:
        target = ROOT / args.path
        files = [target] if target.is_file() else list(iter_markdown(target))
        strict = args.strict

    errors, warnings, unknown = check(files, registry, strict=strict, exemptions=exemptions)

    print(f"scanned {len(files)} file(s); registry entries: {len(registry)}; exemptions: {len(exemptions)}")
    for path, key, status in errors[:50]:
        print(f"ERROR   {path.relative_to(ROOT)}: {key} [{status}]")
    if len(errors) > 50:
        print(f"... {len(errors) - 50} more errors")
    for path, key, status in warnings[:10]:
        print(f"WARNING {path.relative_to(ROOT)}: {key} [{status}]")
    if unknown:
        print(f"{len(unknown)} identifier(s) not in registry (e.g. {sorted(unknown)[:8]})")
    if len(warnings) > 10:
        print(f"... {len(warnings) - 10} more warnings")
    if errors:
        print(f"FAIL: {len(errors)} invalid citation(s)")
        return 1
    print("OK: no invalid standards citations found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
