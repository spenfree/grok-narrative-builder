#!/usr/bin/env python3
"""
voice_lint.py -- check a narrative-history chapter against the VOICE standard.

Usage:
    python voice_lint.py <file-or-directory> [...]
    python voice_lint.py Manuscript/                 # whole book, per chapter
    python voice_lint.py Manuscript/04-*.md          # one chapter

--------------------------------------------------------------------------
REBUILT 2026-08-12 (fourth pass) on Jordan's ruling.  Read this before
changing anything, because the previous design was wrong in a way that is
easy to reintroduce.

Jordan: "there should not be rigid rules for [quotations] ... Sentence
structure and length [are] not really worth a TON of effort either. its more
about the content of the sentences than the structure ... more important
that it be good and full and well done than following some rigid structure
or math formula."

So this script no longer fails prose for its SHAPE.  It fails prose only
where the defect is a defect under any reading:

  GATES     truth and tics -- fabricated quotations, corrupted headings,
            verbal reflexes, and total absences.
  ADVISORY  everything about rhythm, length, density and texture.  Printed
            with a measured reference beside it, so you can see where you
            sit.  Never fails, never sets the exit code, never a target.

THE DESIGN RULE THAT REPLACED THE THRESHOLDS: a quota is a math formula, an
absence is a defect.  "You have 2.68 quotations per 1,000 words instead of
3.0" is not worth an edit.  "This chapter contains no testimony at all" and
"this chapter reaches no judgment at all" are.  Gates fire on zero, not on
a band.  Do not reintroduce band-gates for shape; that is the thing that was
removed and the reason it was removed.

Exit code 0 = clean, 1 = at least one GATE failure.
--------------------------------------------------------------------------
"""
import re, sys, glob, os, json, statistics as st, collections

# Windows consoles default to a legacy codepage, and this script prints text it
# does not control: chapter headings, most-named lists, and author-written
# override reasons out of voice_lint.overrides.json. The 40k project's docs use
# ⚠ and ★ throughout, and a single one of them in an override reason took the
# whole linter down with a UnicodeEncodeError mid-report -- after it had already
# printed a "GATES" header, so the run looked like a hang rather than a crash.
# A linter must never fail because of a character in the thing it is linting.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding='utf-8', errors='replace')
    except (AttributeError, ValueError):      # non-reconfigurable stream
        pass

# --------------------------------------------------------------------------
# SENTENCE SPLITTER
# --------------------------------------------------------------------------
# FIXED 2026-08-12.  The old splitter was re.split(r'(?<=[.!?])\s+') while
# corpus_measure.py -- which produced every reference number quoted below --
# used re.split(r'(?<=[.!?”])\s+').  The thresholds were therefore
# measured with one detector and enforced with another.
#
# Neither was right.  The gate splitter never broke at .” so a quotation
# merged with its attribution AND with the sentence after it.  The reference
# splitter broke at EVERY closing quote, including ,” mid-sentence, which
# shredded Hastings' long sentences and deflated his figures.  It mattered
# enormously: Hastings' US editions use curly quotes so the reference splitter
# fired constantly, while these manuscripts use straight quotes so it never
# fired at all.  Measured on Vietnam: 10.58% of sentences over 40 words under
# one, 3.25% under the other.  The gate cited 3.25.
#
# This is correct English typography: a stop THEN its closers THEN space.
SENT_SPLIT = re.compile(r'(?<=[.!?])["”’\'\)\]]*\s+')

# --------------------------------------------------------------------------
# GATES.  Each fires on a defect, not on a band.
# --------------------------------------------------------------------------
GATES = {
    'antithesis_per_1k': (None, 2.50,
        'the "not X, but Y" reflex -- a cadence that reads as thought. '
        'B5 3.89 Gundam 3.46 Marvel 4.61 40k 4.85'),
    'bold_per_1k': (None, 1.50,
        'bold marks a hinge, not a glossary term'),
    'headings_per_1k': (None, 4.00,
        'over 4 per 1,000 words and it is a reference card, not a history'),
}

# Absence gates: these fire on zero, never on a shortfall.  A chapter may
# carry whatever quotation density its material supports -- but a chapter
# with no voices in it at all has a research problem, not a prose problem,
# and a chapter that reaches no judgment at all is a chronology.
ABSENCE = {
    'quotes_per_1k':   'no testimony anywhere in this chapter -- nobody speaks',
    # verdicts_per_1k REMOVED from absence gates 2026-08-22 (fork).
    # See VERDICT / JUDGMENT redesign comment below. Judgment absence is now
    # reported as ADVISORY + a human "name the deciding sentence" gate.
}

# --------------------------------------------------------------------------
# ADVISORY.  Context, not targets.  (value, reference-string).
# --------------------------------------------------------------------------
# Rhythm references RE-MEASURED 2026-08-12 under the corrected splitter above,
# on 6 of the 8 Hastings EPUBs (Armageddon, Catastrophe, Inferno, The Abyss,
# The Secret War, Vietnam).  The old figures -- 3.25% / 25.9% / 10.56 -- were
# splitter artifacts and are not reproducible.  Everything else is unaffected
# by the splitter and carries its PASS-3 value.
REFERENCE = {
    'quotes_per_1k':   'Hastings 6.02  corpus 4.62',
    'quote_median':    'Hastings 20w',
    'pct_gt40':        'Hastings 6.4 [2.9-9.6]',
    'pct_le10':        'Hastings 19.8 [11.3-25.6]',
    'sent_sd':         'Hastings 12.8 [10.2-15.0]',
    'sent_mean':       'Hastings ~22w',
    'para_mean':       'Hastings 143.5 [103-162]',
    'pct_para_lt60':   'Hastings 9.9 [6.9-36.6]',
    'long_paras':      'Hastings 2.18 per 1200w',
    'semicolon':       'Hastings 0.96',
    'colon':           'Hastings 4.34 [2.34-8.91]',
    'emdash':          'Hastings 3.21 [2.54-4.09]',
    'paren':           'Hastings 0.20 [0.09-1.47]',
    'abstr_per_name':  'Gundam 0.57  B5/Marvel 1.97 -- measures subject as much as register',
    'verdicts_per_1k': 'advisory adjudication-cue proxy (2026-08-22); not a gate; human deciding-sentence required',
}

GROUPS = [
    ('evidence',  ['quotes_per_1k', 'quote_median', 'verdicts_per_1k']),
    ('rhythm',    ['sent_mean', 'sent_sd', 'pct_gt40', 'pct_le10']),
    ('paragraph', ['para_mean', 'pct_para_lt60', 'long_paras']),
    ('texture',   ['semicolon', 'colon', 'emdash', 'paren', 'abstr_per_name']),
]

# "X is not A. It is B." -- the negation-redefinition reflex.
ANTITHESIS = [
    re.compile(r'\b(?:is|was|were|are)\s+not\b[^.;]{3,90}[.;]\s*'
               r'(?:It|That|This|They|He|She|Its|Their)\s+(?:is|was|were|are|had|became)\b'),
    re.compile(r'\b(?:is|was|were|are)\s+not\s+[^,.;]{3,70}\s*[;,]\s*'
               r'(?:it|they|he|she)\s+(?:is|was|were|are)\b', re.I),
    re.compile(r'\bnot\s+(?:merely|simply|just|only)\b[^.]{3,90}\bbut\b', re.I),
    re.compile(r'(?:^|(?<=[.!?]\s))(?:It|That|This|They|The\s+\w+)\s+(?:is|was|were|are)\s+not\b', re.M),
    re.compile(r'\bnot\s+because\b[^.]{3,90}\bbut\s+because\b', re.I),
]

# REMOVED FROM THE GATE 2026-08-12, on definitional grounds, not measured ones.
# `rather than` was counted as antithesis and was driving 36% of the hits in one
# B5 chapter and 67% in an appendix. But the tic this gate exists to catch is
# NEGATION-REDEFINITION -- "X was not A. It was B." -- the move that substitutes
# cadence for thought. "He walked rather than drove" is an ordinary comparison
# and belongs in anybody's prose.
#
# ⚠ REACH: this is a category correction, NOT a recalibration. Hastings' own
# `rather than` rate is UNMEASURED -- the reference corpus at
# C:\Users\<user>\Ultimate\Kindle went missing the same day and nothing could be
# re-derived. If the library comes back, measure it and decide properly.
RATHER_THAN = re.compile(r'\brather than\b', re.I)

BANNED = [
    "it would be easy to", "it is tempting to", "which is the point",
    "that is the point", "the point is", "it is worth noting",
    "it is important to", "needless to say", "suffice it to say",
    "nobody remembers", "no one remembers", "has never heard of",
    "in many ways", "it goes without saying", "the fact that",
    "at the end of the day", "when all is said",
]

COACHING = [
    "is worth pausing over", "is worth holding onto", "is worth remembering",
    "keep this in your pocket", "bear in mind", "as we shall see",
    "the first thing to understand", "what matters here is",
    "it is important to preserve", "note that",
]

# The in-universe gate (Jordan's ruling, 2026-08-15; see VOICE.md A9). A
# narrative timeline is written by a historian INSIDE the setting, working from
# in-universe documents -- never by someone reviewing the real-world products
# the material was published in. Naming a publisher, an edition-as-product, the
# wiki, or the game form is the one leak that shatters the conceit, and it is
# invisible to every other gate. Scanned on the AUTHOR's prose only (like
# BANNED): a leak is always the writer slipping out of character, never a
# source's word. The list is deliberately UNAMBIGUOUS -- terms with an innocent
# in-world sense ("a catalyst for war", "a player in the crisis", "a later
# edition of the treaty", "the great game") are left to the A9 prose guidance,
# not the hard gate, so it never fires on legitimate prose.
REFLEAK = [
    "game labs", "catalyst game", "sarna", "sourcebook", "rulebook",
    "record sheet", "retcon", "wiki", "boxed set", "errata", "playtest",
    "in-universe", "tabletop", "splatbook", "the fandom", "game designers",
]

ABSTRACT_SUFFIX = re.compile(
    r'\b\w{4,}(?:tion|sion|ment|ness|ity|ance|ence|ism|ship|hood|acy|ure|dom)\b', re.I)
BARE_ABSTRACT = set("""power order authority rule law state force right duty trust fear
grief honour honor pride shame guilt blame virtue truth myth memory record account
war peace crisis threat danger risk cost price value meaning purpose reason cause
change future past history scale weight burden claim question answer problem
consent conscience command control choice policy strategy doctrine practice""".split())
STOPCAP = set("""The A An And But Of To In On At For With By From As That This These Those
It He She They Them His Her Their We Our You Your Not No Nor So If Then Than Had Has
Have Do Does Did Will Would Can Could May Might Must Shall Should There Here What
Which Who When Where Why How All Any Both Each Few More Most Other Some Such Only
Own Same Too Very Just Also Into Over Under Again Further Once Yet Even Still
Because Although While During After Before Its Part Chapter""".split())
# --------------------------------------------------------------------------
# JUDGMENT / verdicts_per_1k redesign — 2026-08-22 (Grok Narrative Builder fork)
#
# Problem (CLAUDE.md open defect): the old 22-cue list was moral-military and
# overweight bare "deserves" (signposting verbs), so chapters could pass on
# false positives while source-adjudication chapters looked empty.
#
# Fork decision:
#   1. Do NOT gate on the cue count (removed from ABSENCE above).
#   2. Count broader ADJUDICATION cues as an ADVISORY proxy only.
#   3. Require a human gate: name the sentence that decides (adjudication
#      between sources OR an earned historian verdict). Printed every run.
#   4. Keep a small MORAL_VERDICT_CUES list for advisory texture only; bare
#      "deserves" is excluded so signposting cannot inflate the score.
# No new shape quotas. Do not edit prose to move this advisory number.
# --------------------------------------------------------------------------
ADJUDICATION_CUES = [
    "however the record", "the sources diverge", "the weight of evidence",
    "on the evidence", "the firmer evidence", "the better evidence",
    "the record will not", "the record does not", "against the record",
    "rival account", "contested account", "two accounts", "competing accounts",
    "this history rules", "this history judges", "adjudicat",
    "the balance of evidence", "more probable that", "less probable that",
    "cannot be reconciled", "must be preferred", "is to be preferred",
    "the claim does not survive", "does not survive contact",
    "what the sources will bear", "so far as the sources",
]
MORAL_VERDICT_CUES = [
    "was a mistake", "was a failure", "was a catastrophe", "was right", "was wrong",
    "cannot be excused", "no excuse", "to his credit", "to her credit",
    "to their credit", "must be judged", "the blame", "was indefensible", "was folly",
    "was defensible", "reinforced failure", "it is a serious criticism",
    "the error was not", "was a crime", "bears responsibility",
]
# Back-compat alias used by measure(): adjudication-weighted, no bare "deserves".
VERDICT_CUES = ADJUDICATION_CUES + MORAL_VERDICT_CUES


def strip_md(t):
    t = re.sub(r'!\[[^\]]*\]\([^)]*\)', ' ', t)
    t = re.sub(r'^#{1,6} .*$', ' ', t, flags=re.M)
    t = re.sub(r'`[^`]*`', ' ', t)
    t = re.sub(r'^\s*[>*\-+]\s+', ' ', t, flags=re.M)
    return re.sub(r'[*_#\[\]]', '', t)


def is_apparatus(raw, path=''):
    """Reference apparatus, not narrative: dossiers, source maps, indexes.

    These legitimately carry no testimony, reach no verdict, and run a high
    heading density -- being a reference card is their JOB. The gates that
    stop narrative from decaying into a reference card must not fire on the
    thing that is meant to be one. Detected from the first heading or the
    filename so a project needs no configuration.
    (Added 2026-08-12 after the B5 appendices failed five gates between them
    for correctly being appendices.)
    """
    head = next((ln for ln in raw.split('\n') if ln.startswith('#')), '')
    blob = head + ' ' + path + ' ' + raw[:4000]
    # Also treat post-seal apparatus: body ends at END OF HISTORICAL RECORD
    # (Jordan two-sealed-layers rule). Filename/heading cues still apply.
    return bool(re.search(
        r'appendix|dossier|source map|glossar|index|'
        r'bibliograph|further read|front.?matter|preface|'
        r'foreword|colophon|dramatis|'
        r'end of historical record|'
        r'editorial apparatus|source crosswalk|conflict rulings',
        blob, re.I))


def measure(raw, banlist=(), apparatus=False):
    text = strip_md(raw)
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text)
    n = len(words)
    if n < 200:
        return None
    k = n / 1000.0

    sents = [s.strip() for s in SENT_SPLIT.split(text) if len(s.split()) > 1]
    L = [len(s.split()) for s in sents]

    # Quotation convention is set by the publisher, not the author: US
    # editions use double curly, UK single curly, these manuscripts straight.
    # Detect, then count only TESTIMONY-length spans (8+ words) -- a
    # scare-quoted term or a work title is not a voice.
    cands = [re.findall('“([^”]{2,1200})”', text),
             re.findall('‘([^‘’]{2,1200})’', text),
             re.findall(r'"([^"]{2,1200})"', text)]
    quoted = max(cands, key=len)
    ql = [len(x.split()) for x in quoted if len(x.split()) >= 8]
    # A set-off block quotation IS testimony -- Hastings prints documents that
    # way and so should we. strip_md() removes the '>' marker before we get
    # here, so count them from the raw source or a whole class of evidence
    # reads as zero. (Found 2026-08-12 by using the tool on real revised prose.)
    for bq in re.findall(r'^\s*>\s?(.+)$', raw, flags=re.M):
        bq = bq.strip()
        if len(bq.split()) >= 8 and not bq.startswith('**'):
            ql.append(len(bq.split()))

    abstract = len(ABSTRACT_SUFFIX.findall(text)) + sum(
        1 for w in words if w.lower() in BARE_ABSTRACT)
    names = collections.Counter()
    for s in sents:
        for tok in re.findall(r"\b[A-Z][a-z']{2,}\b", s[1:]):
            if tok not in STOPCAP:
                names[tok] += 1
    nm = sum(names.values())

    paras = [p.strip() for p in re.split(r'\n\s*\n', strip_md(raw)) if len(p.split()) > 4]
    plen = [len(p.split()) for p in paras] or [0]

    # BANNED/COACHING must be scanned on the AUTHOR'S prose only. A banned
    # phrase inside a quotation is the source's word, not the writer's, and a
    # gate that fires on it would force an editor to alter testimony in order
    # to pass -- which is exactly backwards. Strip block quotations and
    # quoted spans before scanning.
    # (Found 2026-08-12 when B5 ch05 failed on "in many ways" inside a G'Kar
    # quotation the writer was right to leave alone.)
    author = re.sub(r'^\s*>.*$', ' ', raw, flags=re.M)
    author = re.sub(r'“[^”]{2,1200}”|‘[^’]{2,1200}’|"[^"]{2,1200}"', ' ', author)
    low = strip_md(author).lower()
    m = dict(
        words=n,
        para_mean=st.mean(plen),
        pct_para_lt60=100 * sum(1 for x in plen if x < 60) / len(plen),
        long_paras=sum(1 for x in plen if x >= 180) / (n / 1200.0),
        antithesis_per_1k=sum(len(rx.findall(text)) for rx in ANTITHESIS) / k,
        quotes_per_1k=len(ql) / k,
        quote_median=(st.median(ql) if ql else 0),
        sent_mean=st.mean(L), sent_sd=st.pstdev(L),
        pct_le10=100 * sum(1 for x in L if x <= 10) / len(L),
        pct_gt40=100 * sum(1 for x in L if x > 40) / len(L),
        semicolon=text.count(';') / k, colon=text.count(':') / k,
        emdash=(text.count('—') + text.count('--')) / k,
        paren=text.count('(') / k,
        abstr_per_name=(abstract / nm if nm else 99.0),
        bold_per_1k=len(re.findall(r'\*\*[^*]+\*\*', raw)) / k,
        headings_per_1k=len(re.findall(r'^#{1,6} ', raw, flags=re.M)) / k,
        verdicts_per_1k=sum(text.lower().count(v) for v in VERDICT_CUES) / k,
    )
    m['_banned'] = [(p, low.count(p)) for p in BANNED if p in low]
    m['_coaching'] = [(p, low.count(p)) for p in COACHING if p in low]
    m['_refleak'] = [(p, low.count(p)) for p in REFLEAK if p in low]
    m['_topnames'] = names.most_common(8)
    m['_fused'] = [ln[:60] for ln in raw.split('\n')
                   if re.match(r'^#{1,6} ', ln) and len(ln.lstrip('#').strip()) > 200]
    # Known-fabricated quotations: phrases a research note invented and
    # punctuated as testimony. Printing one is undetectable by any other
    # check, which is exactly why this list exists.
    #
    # ⚠ THIS MUST SCAN THE QUOTED SPANS, NOT THE AUTHOR'S PROSE -- the exact
    # OPPOSITE of BANNED/COACHING above, and it was wrong for both projects
    # until 2026-08-12. When the quotation-stripping fix landed it was applied
    # to every check that shared the `low` variable, which INVERTED this one:
    # it began scanning the one place a fabricated QUOTATION cannot be, and
    # firing only on the legitimate case.
    #
    # The legitimate case is not rare, it is the method. A history whose
    # subject is an unreliable record MUST name the fabrications it rejects.
    # 40k ch.08 does exactly that -- "the specific total that circulates
    # widely among readers, ten thousand shamans, appears nowhere in the book.
    # Somebody invented it later, wanting a number, and mistook a rhetorical
    # plural for a count." A banlist that forbids writing that sentence
    # forbids the book from doing source criticism at all.
    #
    # So: naming a fabrication in prose is CORRECT and passes. Setting it in
    # quotation marks or as a blockquote is the defect, and now fails.
    testimony = " ".join(quoted) + " " + " ".join(
        re.findall(r'^\s*>\s?(.+)$', raw, flags=re.M))
    m['_fabricated'] = [b for b in banlist if b.lower() in testimony.lower()]
    m['_apparatus'] = apparatus
    return m


def _sidecar(path, name):
    """Find the nearest sidecar file, walking up from the linted file."""
    d = os.path.abspath(os.path.dirname(path) or '.')
    for _ in range(4):
        cand = os.path.join(d, name)
        if os.path.isfile(cand):
            return cand
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return None


def load_overrides(path):
    """Project-scoped gate exceptions. Applies to GATES only -- advisory
    metrics have no bound to except. An overridden gate prints as [exc] with
    its reason, so a relaxed gate stays visible in every run."""
    p = _sidecar(path, 'voice_lint.overrides.json')
    if not p:
        return {}, None
    try:
        with open(p, encoding='utf-8') as fh:
            return json.load(fh), p
    except (OSError, ValueError) as e:
        print(f"  [warn] unreadable overrides at {p}: {e}")
        return {}, None


def load_banlist(path):
    """Quotations known to have been invented by a research note. One per
    line; # comments and blanks ignored."""
    p = _sidecar(path, 'quote_banlist.txt')
    if not p:
        return [], None
    try:
        with open(p, encoding='utf-8') as fh:
            return [ln.strip() for ln in fh
                    if ln.strip() and not ln.lstrip().startswith('#')], p
    except OSError as e:
        print(f"  [warn] unreadable banlist at {p}: {e}")
        return [], None


def report(label, m, overrides=None, informational=False):
    overrides = overrides or {}
    fails = 0
    tag = "   [informational -- does not gate]" if informational else ""
    print(f"\n=== {label}  ({m['words']:,} words){tag} ===")

    app = m.get('_apparatus')
    print("  GATES" + ("   [apparatus — narrative gates do not apply]" if app else ""))
    if not app:
        for key, msg in ABSENCE.items():
            if m[key] != 0:
                continue
            # Absence-gate exemptions are per-FILE, never per-project, and
            # print as [exc] with reason on every run. (2026-08-22: judgment
            # absence via verdicts_per_1k was demoted out of ABSENCE; only
            # testimony absence remains here as a hard absence gate.)
            ov = (overrides.get(key) or {})
            exempt = ov.get('absence_exempt') or []
            if label in exempt:
                print(f"    [exc ] {key:<18} 0.00   "
                      f"{ov.get('reason', 'exempted, no reason recorded')}")
                continue
            fails += 1
            print(f"    [FAIL] {key:<18} 0.00   {msg}")
    # An appendix is a reference card by design; the gates that stop narrative
    # decaying into one must not fire on the thing that is meant to be one.
    skip = {'headings_per_1k', 'bold_per_1k'} if app else set()
    for key, (lo, hi, note) in GATES.items():
        if key in skip:
            continue
        v, ov = m[key], overrides.get(key)
        if ov:
            lo, hi = ov.get('low', lo), ov.get('high', hi)
            note = f"PROJECT EXCEPTION -- {ov.get('reason', '')[:70]}"
        bad = (lo is not None and v < lo) or (hi is not None and v > hi)
        if bad:
            fails += 1
            print(f"    [FAIL] {key:<18}{v:>6.2f}   ceiling {hi} -- {note}")
        elif ov:
            print(f"    [exc ] {key:<18}{v:>6.2f}   {note}")
    if m['_fabricated']:
        fails += 1
        print("    [FAIL] FABRICATED QUOTATION set as testimony: "
              + "; ".join(f'"{b}"' for b in m['_fabricated']))
    if m['_fused']:
        fails += 1
        print(f"    [FAIL] {len(m['_fused'])} heading(s) swallowed their paragraph:")
        for h in m['_fused'][:3]:
            print(f"             {h}...")
    if m['_banned']:
        fails += 1
        print("    [FAIL] banned phrases: "
              + ", ".join(f'"{p}" x{c}' for p, c in m['_banned']))
    if m['_coaching']:
        fails += 1
        print("    [FAIL] reader-coaching: "
              + ", ".join(f'"{p}" x{c}' for p, c in m['_coaching']))
    if m['_refleak']:
        fails += 1
        print("    [FAIL] out-of-universe reference leak (VOICE.md A9 -- narrate "
              "as an in-universe historian): "
              + ", ".join(f'"{p}" x{c}' for p, c in m['_refleak']))
    if fails == 0:
        print("    [ ok ] all gates pass")

    print("  ADVISORY  -- context, not targets. Do not edit prose to move these.")
    for gname, keys in GROUPS:
        print(f"    {gname}")
        for k in keys:
            short = k.replace('_per_1k', '').replace('pct_', '%')
            print(f"      {short:<16}{m[k]:>7.2f}   {REFERENCE.get(k, '')}")
    people = ", ".join(f"{w}({c})" for w, c in m['_topnames'][:6])
    print(f"    most-named        {people}")
    # Human judgment gate (2026-08-22 fork): cue count is advisory only.
    print("  JUDGMENT (human)  -- name the sentence that decides.")
    print("    Required: adjudication between sources OR an earned historian verdict.")
    print("    Cue proxy is advisory; bare 'deserves' no longer counts.")
    if m.get('verdicts_per_1k', 0) == 0:
        print("    [note] adjudication/verdict cue proxy is 0 -- confirm deciding sentence by reading.")
    else:
        print(f"    [note] adjudication/verdict cue proxy = {m['verdicts_per_1k']:.2f}/1k (advisory only).")

    suffix = " (informational)" if informational else ""
    print(f"  ---> {fails} GATE FAILURE{'S' if fails != 1 else ''}{suffix}")
    return 0 if informational else fails


def main(argv):
    paths = []
    for a in argv or ['.']:
        paths.extend(glob.glob(os.path.join(a, '*.md')) if os.path.isdir(a) else glob.glob(a))
    if not paths:
        print("no markdown found")
        return 1
    first = sorted(paths)[0]
    overrides, ov_path = load_overrides(first)
    overrides = {k: v for k, v in overrides.items()
                 if not k.startswith('_') and (k in GATES or k in ABSENCE)}
    banlist, bl_path = load_banlist(first)
    if ov_path and overrides:
        print(f"[overrides] {len(overrides)} gate exception(s) from {ov_path}")
    if bl_path:
        print(f"[banlist]   {len(banlist)} known-fabricated quotation(s) from {bl_path}")

    total, agg = 0, []
    for p in sorted(paths):
        raw = open(p, encoding='utf-8').read()
        m = measure(raw, banlist, is_apparatus(raw, p))
        if not m:
            continue
        agg.append(raw)
        total += report(os.path.basename(p), m, overrides)
    if len(agg) > 1:
        whole = measure("\n\n".join(agg), banlist)
        print("\n" + "=" * 62)
        # A concatenated book hides a weak chapter inside a strong one. Useful
        # for reading the overall register, never for certifying it.
        report("WHOLE BOOK", whole, overrides, informational=True)

    print("\n" + ("CLEAN -- every chapter passes its gates"
                  if total == 0 else f"{total} GATE FAILURES across the book"))
    print("Advisory numbers are context. Judge the prose by reading it.")
    return 0 if total == 0 else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
