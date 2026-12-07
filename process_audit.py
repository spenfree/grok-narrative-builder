#!/usr/bin/env python
"""
process_audit.py — THE INHERITANCE AUDIT
=========================================
A red-team pass that hunts PROCESS errors, not content errors.

Content critics ask "is this fact right?". This asks a different question:
    "What is this conclusion standing on, and was that thing ever tested?"

Every serious failure in the narrative-history projects has been an INHERITED CLAIM
that was never re-verified:

  * "what's on disk" answered instead of "what does the story need"  -> wrong QUESTION
  * a stale line obeyed 15 lines after its own reversal              -> unstruck SUPERSESSION
  * "corpus complete; no source gaps remain"                         -> untested COMPLETION CLAIM
  * four "covered" sourcebooks that extracted to ~500 words          -> label != ARTIFACT
  * "The Star League ($7.50 -> Era Report 2750)"                     -> false SUBSTITUTION
  * MEMORY.md saying a shipped volume is unwritten                   -> stale STATE

Checks implemented here (the scriptable ones):
    C2  COMPLETION CLAIMS      - assertions of doneness with no test and no date
    C3  LABEL vs ARTIFACT      - declared sources that are missing or effectively empty
    C5  SUBSTITUTIONS          - "X is covered by Y" claims that were never content-compared
    C4* DECISION INVENTORY     - dated rulings listed for a human/agent supersession sweep
    C6  STALE STATE            - state files older than the artefacts they describe

C1 (the Question Audit) and the judgment half of C4 are agent work -- see the
`process-red-team` agent definition. This script is the cheap half, and it is the half
that runs on every build.

USAGE
    python process_audit.py <project_dir> [--corpus SUBDIR] [--min-words N] [--quiet]

EXIT CODES
    0  no findings above WARN
    1  at least one CRITICAL finding
"""

import argparse
import os
import re
import sys
from datetime import datetime, timezone

sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # never crash on a star or an arrow

# ----------------------------------------------------------------------------- config

TEXT_EXT = {".md", ".txt", ".json", ".csv", ".py"}

# ★ THE LAYER RULE, PART TWO (tuning pass, 2026-08-18). The LANGUAGE checks (C2/C4/C5) read
# only OUR OWN prose claims, which live in markdown. Scanning .py fired on a code comment
# ("placeholder, replaced by alpha compositing"); scanning .json fired on agent payloads
# quoting a plan's reasoning. Both are real text and neither is a claim anyone inherited.
LANG_EXT = {".md"}
SKIP_DIRS = {".git", "__pycache__", "node_modules", "build", "Output", "_SUPERSEDED",
             ".venv", "venv", "dist", ".claude"}

CRITICAL, WARN, INFO = "CRITICAL", "WARN", "INFO"

# --- C2: language that asserts doneness -------------------------------------------
COMPLETION_PATTERNS = [
    r"corpus (?:is )?(?:now )?complete",
    r"no (?:source )?gaps?(?: remain| left)?\b",
    r"\bfully sourced\b",
    # TUNED 2026-08-18: the bare form fired on narrative prose — "nothing left to fight" (the
    # Star League's quoted motive) and "nothing left to invent" (the Clans' stagnation). A
    # completion claim is about WORK, so require the work context.
    r"\bnothing (?:further )?(?:remains|left|to do)\b[^.\n]{0,40}\b(?:to (?:do|research|source|find|cover|write|verify|extract)|outstanding|unresolved|in the (?:corpus|inventory|programme))\b",
    r"\bnothing (?:remains|is left) (?:to be|un)(?:done|sourced|researched|covered)\b",
    r"\bcomplete across\b",
    r"\ball (?:volumes|sources|files|chapters|books|eras) (?:are|have been|were)\b",
    r"\bcomprehensively (?:covered|sourced)\b",
    r"\bno (?:further|additional) (?:research|sources?|work) (?:is )?(?:needed|required)\b",
    r"\bdefinition of done\b.*\bmet\b",
    r"\b(?:everything|all of it) (?:is )?(?:covered|accounted for|done)\b",
]
# Evidence that a completion claim was actually TESTED
VERIFICATION_MARKERS = [
    r"\b20\d\d-\d\d-\d\d\b", r"\bverified\b", r"\bchecked\b", r"\bcounted\b",
    r"\bmeasured\b", r"\btested\b", r"\bconfirmed\b", r"\baudited\b",
    r"\b\d{1,3}(?:,\d{3})+\s*(?:words|w\b)", r"\bword count\b", r"\bSHA-?256\b",
]

# --- C5: substitution claims -------------------------------------------------------
SUBSTITUTION_PATTERNS = [
    r"covered by",
    r"\bin place of\b",
    r"\breplaced by\b",
    r"\bstands? in for\b",
    r"\bmakes? (?:it|this|that) unnecessary\b",
    r"\bno longer needed\b",
    r"\bnow optional\b",
    r"\bredundant with\b",
]
# ★ TUNED 2026-08-18. The bare patterns fired on ordinary prose — political parties "replaced
# by Thought Groups", a code comment, and (best of all) the standing lesson that FORBIDS
# substitution claims. A substitution defect is one SOURCE being equated to another SOURCE, so
# the line must also look like it is talking about sources. All seven false positives die here;
# the real one ("The Star League ($7.50 -> Era Report 2750)") carries a price AND an arrow.
SOURCE_CONTEXT = [
    r"[$£€]\s?\d", r"→", r"->", r"\.pdf\b", r"\.cbz\b", r"\.txt\b",
    r"\bOCR\b", r"\bscan(?:s|ned)?\b", r"\bsourcebook\b", r"\bbuy[- ]?list\b",
    r"\bsource(?:s)?\b", r"\bdigest\b", r"\bmanual\b", r"\bhandbook\b",
    r"\bera report\b", r"\bfield manual\b", r"\bvolume [IVX]+\b", r"\bcorpus\b",
]

# --- C4: dated decisions, for the supersession sweep -------------------------------
DECISION_PATTERNS = [
    r"(?:RULED|DECIDED|RULING|DECISION)\b[^\n]{0,80}?(20\d\d-\d\d-\d\d)",
    r"(?:Jordan|his)(?:'s)? ruling of (20\d\d-\d\d-\d\d)",
    r"★[^\n]{0,120}?(20\d\d-\d\d-\d\d)",
]
SUPERSESSION_MARKERS = [
    r"\bSUPERSED(?:E|ED|ES|ING)\b", r"\bDEPRECATED\b", r"\bVOID\b", r"\bCANCELLED\b",
    r"\bREVERSED\b", r"\bno longer (?:applies|in force|current)\b", r"\bstruck\b",
    r"⛔", r"\bDEAD\b",
]

# --- C6: state files whose currency matters ---------------------------------------
STATE_FILES = ["MEMORY.md", "STRUCTURE.md", "CLAUDE.md", "STATUS.md"]


# ----------------------------------------------------------------------------- utils

class Finding:
    __slots__ = ("check", "sev", "path", "line", "text", "why")

    def __init__(self, check, sev, path, line, text, why):
        self.check, self.sev, self.path, self.line = check, sev, path, line
        self.text, self.why = text, why


def walk_text_files(root, skip_paths=(), exts=None):
    """Walk OUR OWN apparatus only.

    ★ THE LAYER RULE — learned the hard way on the first trial run. C2/C4/C5 look for claims
    WE made. Extracted source text is somebody else's prose, and scanning it produced 219 false
    criticals on phrases like "in place of pulling a gun" and "nothing left but a charred black
    circle". A red team that cries wolf teaches its reader to ignore it. The corpus is audited by
    C3 (does the artefact have contents), never by the language checks.
    """
    skip_abs = {os.path.abspath(p) for p in skip_paths}
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if d not in SKIP_DIRS and not d.startswith("_SUPERSEDED")
                       and os.path.abspath(os.path.join(dirpath, d)) not in skip_abs]
        if os.path.abspath(dirpath) in skip_abs:
            continue
        allowed = exts if exts is not None else TEXT_EXT
        for fn in filenames:
            if os.path.splitext(fn)[1].lower() in allowed:
                yield os.path.join(dirpath, fn)


def read_lines(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return fh.read().split("\n")
    except OSError:
        return []


def rel(path, root):
    try:
        return os.path.relpath(path, root)
    except ValueError:
        return path


def context_has(lines, idx, patterns, window=2):
    lo, hi = max(0, idx - window), min(len(lines), idx + window + 1)
    blob = " ".join(lines[lo:hi])
    return any(re.search(p, blob, re.I) for p in patterns)


def struck_nearby(lines, idx, window=6):
    """Is this claim visibly marked as superseded AT THE POINT IT LIVES?"""
    lo, hi = max(0, idx - window), min(len(lines), idx + window + 1)
    blob = " ".join(lines[lo:hi])
    if any(re.search(p, blob, re.I) for p in SUPERSESSION_MARKERS):
        return True
    # a struck-through markdown line counts
    return lines[idx].strip().startswith("~~") or "~~" in lines[idx][:8]


# ----------------------------------------------------------------------------- checks

def check_completion_claims(root, skip_paths=()):
    """C2 - an assertion of doneness with no test and no date is a wish, not a finding."""
    out = []
    for path in walk_text_files(root, skip_paths, LANG_EXT):
        if os.path.basename(path) == os.path.basename(__file__):
            continue
        lines = read_lines(path)
        for i, line in enumerate(lines):
            for pat in COMPLETION_PATTERNS:
                if re.search(pat, line, re.I):
                    if struck_nearby(lines, i):
                        break  # already retracted where it lives - correct behaviour
                    tested = context_has(lines, i, VERIFICATION_MARKERS)
                    out.append(Finding(
                        "C2", WARN if tested else CRITICAL, path, i + 1, line.strip()[:200],
                        "completion claim WITH a nearby test/date - verify the test is real"
                        if tested else
                        "completion claim with NO test and NO date - name the test or strike it"))
                    break
    return out


def check_label_vs_artifact(root, corpus_subdir, min_words):
    """C3 - a file existing is not evidence that the file has contents."""
    out = []
    corpus = os.path.join(root, corpus_subdir)
    if not os.path.isdir(corpus):
        return [Finding("C3", INFO, corpus, 0, "(no corpus dir)",
                        f"no '{corpus_subdir}' directory - pass --corpus to point at one")]
    for fn in sorted(os.listdir(corpus)):
        fp = os.path.join(corpus, fn)
        if not os.path.isfile(fp) or os.path.splitext(fn)[1].lower() not in {".txt", ".md"}:
            continue
        try:
            with open(fp, encoding="utf-8", errors="replace") as fh:
                words = len(fh.read().split())
        except OSError:
            continue
        if words < min_words:
            out.append(Finding(
                "C3", CRITICAL, fp, 0, f"{words:,} words",
                f"declared source extracts to {words:,} words (<{min_words:,}) - "
                f"it covers NOTHING; any claim resting on it is unfounded"))
    return out


def check_substitutions(root, skip_paths=()):
    """C5 - 'X is covered by Y' is a content claim and must be content-checked."""
    out = []
    for path in walk_text_files(root, skip_paths, LANG_EXT):
        if os.path.basename(path) == os.path.basename(__file__):
            continue
        lines = read_lines(path)
        for i, line in enumerate(lines):
            for pat in SUBSTITUTION_PATTERNS:
                if re.search(pat, line, re.I):
                    if struck_nearby(lines, i):
                        break
                    if not any(re.search(c, line, re.I) for c in SOURCE_CONTEXT):
                        break  # ordinary prose, not a source-for-source substitution
                    out.append(Finding(
                        "C5", CRITICAL, path, i + 1, line.strip()[:200],
                        "substitution claim - COMPARE CONTENTS before trusting it "
                        "(a snapshot does not cover a chronicle; a scan covers nothing)"))
                    break
    return out


def check_decision_inventory(root, skip_paths=()):
    """C4* - list dated rulings so the supersession sweep has something to work from."""
    out = []
    for path in walk_text_files(root, skip_paths, LANG_EXT):
        lines = read_lines(path)
        for i, line in enumerate(lines):
            for pat in DECISION_PATTERNS:
                m = re.search(pat, line, re.I)
                if m:
                    struck = struck_nearby(lines, i, window=3)
                    out.append(Finding(
                        "C4", INFO if struck else WARN, path, i + 1,
                        line.strip()[:200],
                        "dated ruling (marked superseded)" if struck else
                        "dated ruling STILL LIVE - confirm it has not been reversed elsewhere"))
                    break
    return out


def check_stale_state(root, skip_paths=()):
    """C6 - a state file older than what it describes is lying about the present."""
    out = []
    newest_artifact, newest_path = 0.0, None
    for path in walk_text_files(root, skip_paths):
        base = os.path.basename(path)
        if base in STATE_FILES:
            continue
        try:
            mt = os.path.getmtime(path)
        except OSError:
            continue
        if mt > newest_artifact:
            newest_artifact, newest_path = mt, path
    for base in STATE_FILES:
        fp = os.path.join(root, base)
        if not os.path.isfile(fp):
            continue
        mt = os.path.getmtime(fp)
        if newest_artifact and mt < newest_artifact:
            days = (newest_artifact - mt) / 86400.0
            sev = CRITICAL if days >= 1.0 else WARN
            out.append(Finding(
                "C6", sev, fp, 0,
                f"{base} last modified {datetime.fromtimestamp(mt).strftime('%Y-%m-%d %H:%M')}",
                f"state file is {days:.1f} days older than the newest artefact "
                f"({rel(newest_path, root)}) - it may assert a past that is no longer true"))
    return out


# ----------------------------------------------------------------------------- report

SEV_ORDER = {CRITICAL: 0, WARN: 1, INFO: 2}
CHECK_TITLES = {
    "C2": "COMPLETION CLAIMS   - doneness asserted without a test",
    "C3": "LABEL vs ARTIFACT   - declared sources that are empty",
    "C4": "DECISION INVENTORY  - live rulings, for the supersession sweep",
    "C5": "SUBSTITUTIONS       - 'covered by' claims never content-compared",
    "C6": "STALE STATE         - state files older than their artefacts",
}


def report(findings, root, quiet):
    print("=" * 78)
    print("THE INHERITANCE AUDIT".center(78))
    print(f"{root}".center(78))
    print("=" * 78)
    print("Asks what each conclusion is STANDING ON - not whether a fact is right.\n")

    by_check = {}
    for f in findings:
        by_check.setdefault(f.check, []).append(f)

    n_crit = n_warn = 0
    for check in ("C3", "C5", "C2", "C6", "C4"):
        items = by_check.get(check, [])
        crit = [f for f in items if f.sev == CRITICAL]
        warn = [f for f in items if f.sev == WARN]
        n_crit += len(crit)
        n_warn += len(warn)
        print("-" * 78)
        print(f"{check}  {CHECK_TITLES[check]}")
        print(f"     {len(crit)} critical / {len(warn)} warn / {len(items)} total")
        if not items:
            print("     (clean)")
            continue
        shown = sorted(items, key=lambda f: (SEV_ORDER[f.sev], f.path))
        limit = len(shown) if not quiet else min(len(shown), 8)
        for f in shown[:limit]:
            loc = f"{rel(f.path, root)}" + (f":{f.line}" if f.line else "")
            print(f"  [{f.sev:8}] {loc}")
            print(f"             > {f.text}")
            print(f"             ! {f.why}")
        if limit < len(shown):
            print(f"     ... and {len(shown) - limit} more (run without --quiet)")

    print("=" * 78)
    print(f"TOTAL: {n_crit} CRITICAL, {n_warn} WARN")
    if n_crit:
        print("\nA CRITICAL finding means something is being TRUSTED that was never TESTED.")
        print("Test it or strike it -- do not carry it forward into a decision.")
    print("=" * 78)
    return 1 if n_crit else 0


def main():
    ap = argparse.ArgumentParser(description="The Inheritance Audit - hunt process errors.")
    ap.add_argument("project", help="project directory to audit")
    ap.add_argument("--corpus", default="Corpus/text",
                    help="corpus subdir to reality-check (default: Corpus/text)")
    ap.add_argument("--min-words", type=int, default=3000,
                    help="a source below this is treated as empty (default: 3000)")
    ap.add_argument("--exclude", action="append", default=[],
                    help="additional subdir to exclude from the LANGUAGE checks (repeatable)")
    ap.add_argument("--quiet", action="store_true", help="cap each section at 8 findings")
    args = ap.parse_args()

    root = os.path.abspath(args.project)
    if not os.path.isdir(root):
        print(f"not a directory: {root}")
        return 2

    # THE LAYER RULE: the language checks scan OUR apparatus, never extracted source text.
    skip = [os.path.join(root, args.corpus)]
    for extra in args.exclude:
        skip.append(os.path.join(root, extra))

    findings = []
    findings += check_label_vs_artifact(root, args.corpus, args.min_words)
    findings += check_substitutions(root, skip)
    findings += check_completion_claims(root, skip)
    findings += check_stale_state(root, skip)
    findings += check_decision_inventory(root, skip)
    return report(findings, root, args.quiet)


if __name__ == "__main__":
    sys.exit(main())
