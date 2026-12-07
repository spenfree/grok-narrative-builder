#!/usr/bin/env python3
"""pointer_audit.py — stub smoke check for wiki-as-[E] paperwork theater.

Fork rule 2026-08-22 (see POINTER-RESOLUTION.md):
  [E] requires a primary/edition/owned-file locator.
  Wiki/fandom URLs are navigation leads only and must not be tagged [E].

Usage:
  python pointer_audit.py [path-to-SOURCE-REGISTER.csv-or-evidence-dir]

Scans CSV and Markdown under the given path (default: current directory) for
lines that both (a) mention [E] / Evidence-established tagging and
(b) contain a known wiki/fandom domain. Exits 1 if any hit is found.

This is deliberately simple. It does not prove locators are good; it only
fails the obvious failure mode. Human C6 / HANDOFF GATE still required.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

WIKI_DOMAINS = (
    "wikipedia.org",
    "fandom.com",
    "wikia.com",
    "sarna.net",
    "halopedia.org",
    "lexicanum.com",
    "wh40k.lexicanum.com",
    "marvel.fandom.com",
    "babylon5.fandom.com",
    "gundam.fandom.com",
)

# Tag patterns that claim established evidence
E_TAG = re.compile(r"\[E(?:-note)?\]|\bEvidence\b.*\bestablished\b|,\s*E\s*,", re.I)
DOMAIN_RE = re.compile(
    r"(?:https?://)?(?:www\.)?("
    + "|".join(re.escape(d) for d in WIKI_DOMAINS)
    + r")\b",
    re.I,
)


def scan_text(path: Path, text: str) -> list[str]:
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        if not E_TAG.search(line):
            continue
        m = DOMAIN_RE.search(line)
        if m:
            hits.append(f"{path}:{i}: wiki/fandom domain {m.group(1)!r} co-occurs with [E]-like tag")
    return hits


def iter_files(root: Path):
    if root.is_file():
        yield root
        return
    for p in root.rglob("*"):
        if p.suffix.lower() in {".csv", ".md", ".txt", ".markdown"} and p.is_file():
            yield p


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else ".").resolve()
    if not root.exists():
        print(f"path not found: {root}", file=sys.stderr)
        return 2
    all_hits: list[str] = []
    for path in iter_files(root):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            print(f"[warn] unreadable {path}: {e}", file=sys.stderr)
            continue
        all_hits.extend(scan_text(path, text))
    if all_hits:
        print("POINTER AUDIT FAIL — wiki/fandom tagged as [E]:")
        for h in all_hits:
            print(f"  {h}")
        print("Resolve to primary/edition/owned-file locator or downgrade the tag.")
        return 1
    print("POINTER AUDIT OK — no wiki/fandom+[E] co-occurrence found in scanned files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))