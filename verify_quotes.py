#!/usr/bin/env python3
"""
verify_quotes.py -- prove every quotation in a manuscript came from the bank.

Usage:
    python verify_quotes.py <manuscript-dir> <quote-bank-dir> [extra-glob ...]

Extra globs admit project-specific PRIMARY-SOURCE TRANSCRIPTION files to the
bank (40k: 'lib-*.md' 'ug-*.md' 'vis-*.md'). Never admit summary research notes.

WHY THIS EXISTS
A quotation is the one thing in a history that no other check can validate. A
fabricated quote passes every rhythm, density and structure test ever written,
and it reads as the most diligent sentence on the page. In August 2026 a
harvest against the Warhammer 40k corpus found five compressions that earlier
note-writers had invented and punctuated as verbatim testimony. Nothing in the
toolchain would have caught them before print.

THE RULE THIS ENFORCES
    You may SHORTEN a quotation. You may never EXTEND or ALTER one.

So a manuscript quotation passes if, after normalisation, it is a SUBSTRING of
some quotation in the bank. Anything else -- a word changed, a phrase spliced,
a line that appears nowhere -- fails and is named.

Bank format: markdown blocks with a line `- **quote:** > the text`, as produced
by the harvest agents. Also accepts a bare `> quoted line` beneath a `**quote:**`
label. Any file matching bank-*.md / quotes-*.md / *-quotes.md in the bank dir
is read.

Exit 0 = every quotation traced. Exit 1 = at least one could not be traced.
"""
import re, sys, glob, os, unicodedata

MIN_WORDS = 8   # below this it is a term or a title, not testimony


def norm(s):
    """Fold everything that varies between a source page and a manuscript."""
    s = unicodedata.normalize('NFKC', s)
    s = (s.replace('“', '"').replace('”', '"')
          .replace('‘', "'").replace('’', "'")
          .replace('—', '-').replace('–', '-')
          .replace('…', '...'))
    # EDITORIAL INTERPOLATION. `merely see[s] the value` is correct scholarly
    # practice -- the bracket marks a changed inflection so the quotation fits
    # the sentence without misrepresenting the source. Stripping the brackets
    # but keeping their contents leaves `see s`, which matches nothing, so the
    # checker failed the prose for being careful. Remove the whole interpolation
    # on BOTH sides of the comparison.
    #
    # ⚠ THE 15-CHARACTER CAP IS THE POINT, NOT A DETAIL. Without it this
    # becomes a hole: anything inside brackets would be invisible to the
    # verifier, and `"[the Emperor said] I forgive you"` would pass. A cap that
    # admits [s], [ed], [sic], [his] and refuses a smuggled clause keeps the
    # gate honest. An interpolation longer than that is a rewrite and should
    # fail until a human looks at it.
    s = re.sub(r'\[[^\]]{1,15}\]', ' ', s)
    s = re.sub(r'[^\w\s]', ' ', s)          # drop punctuation entirely
    s = re.sub(r'\s+', ' ', s)
    return s.strip().lower()


def load_bank(bank_dir, extra_pats=()):
    """Return [(id, speaker, episode, normalised_text, raw_text, file)].

    `extra_pats` adds project-specific evidence globs. Babylon 5 keeps all its
    testimony in `bank-*.md`; Warhammer 40k spreads verified transcriptions
    across `lib-*.md` (library-book surveys with page numbers), `ug-*.md` and
    `vis-*.md` (character-for-character transcriptions from page images). Those
    are primary-source transcriptions and belong in the bank.

    ⚠ WHAT MUST NEVER BE ADDED: web-research summary notes. 40k's `deep-*.md`
    files are known to contain [P] reconstructions that earlier passes
    punctuated AS quotations -- four are on the project's banlist. Indexing them
    would launder exactly the fabrications this script exists to catch. The test
    for admitting a glob is "does this file transcribe a source, or summarise
    one?" Only the first kind goes in.
    """
    out = []
    pats = ['bank-*.md', 'quotes-*.md', '*-quotes.md', 'facts-*.md'] + list(extra_pats)
    files = []
    for p in pats:
        files += glob.glob(os.path.join(bank_dir, p))
    for f in sorted(set(files)):
        txt = open(f, encoding='utf-8').read()
        # Split on ## AND ### headers. Splitting on ### alone let a grounding
        # dossier collapse into a SINGLE 8,269-word entry spanning 37 headers --
        # and because matching is substring-in-entry, anything anywhere in those
        # 8,269 words "verified" anything else in them.
        for block in re.split(r'\n(?=#{2,3}\s)', txt):
            # ★★ A BANK MAY NEVER CONTAIN THE BOOK'S OWN PROSE.
            # The dossier above included a section quoting chapters 01 and 02
            # back at the writers as drafting anchors. Indexing it meant the
            # manuscript could verify against ITSELF: three self-citations
            # passed as "sourced" because the book's own sentences were sitting
            # in the bank. A verifier that accepts the thing it is checking as
            # evidence for that thing is not a verifier.
            # ⚠ MATCH A FILE PATH, NOT A CHAPTER REFERENCE. The first version of
            # this guard also matched `07-part-...` in backticks -- which is
            # precisely how every bank records its "Belongs to:" chapter
            # ASSIGNMENTS. It therefore excluded ~22 legitimate entries and
            # un-traced six chapters that had verified clean for weeks. A guard
            # that silently deletes evidence is worse than the hole it closes.
            if re.search(r'Manuscript[\\/]\S+\.md', block):
                continue
            qid = (re.search(r'###\s*(\S+)', block) or [None, '?'])[1]
            spk = (re.search(r'\*\*speaker:\*\*\s*(.+)', block) or [None, ''])[1].strip()
            ep = (re.search(r'\*\*episode:\*\*\s*(.+)', block) or [None, ''])[1].strip()
            m = re.search(r'\*\*quote:\*\*\s*>?\s*(.+?)(?=\n\s*-\s\*\*|\n###|\Z)',
                          block, re.S)
            if m:
                raw = re.sub(r'^\s*>\s?', '', m.group(1), flags=re.M).strip()
                if raw:
                    out.append((qid, spk, ep, norm(raw), raw, os.path.basename(f)))
                continue
            # A fact block has no `quote:` field, but its `specifics:` field
            # routinely reproduces VERBATIM DOCUMENTS -- a broadcast, a pledge,
            # a treaty clause, a wiki's own wording. A chapter quoting a
            # document rather than a person was failing as untraceable because
            # of this gap. Index the whole block as searchable source.
            # (Found 2026-08-12 by a revision agent that hit it and reported it
            # instead of routing around the gate.)
            body = re.sub(r'^\s*-\s\*\*\w+:\*\*\s*', ' ', block, flags=re.M)
            body = re.sub(r'^###.*$', ' ', body, flags=re.M).strip()
            if len(body.split()) >= 8:
                out.append((qid, '(document)', 'fact block', norm(body), body[:400],
                            os.path.basename(f)))
    return out


def manuscript_quotes(path):
    """Every quoted span of MIN_WORDS+ in a markdown file, any convention."""
    raw = open(path, encoding='utf-8').read()
    raw = re.sub(r'^\s*>.*$', ' ', raw, flags=re.M)     # blockquotes handled separately
    found = []
    for pat in ('“([^”]{2,1500})”',
                '‘([^‘’]{2,1500})’',
                r'"([^"]{2,1500})"'):
        for s in re.findall(pat, raw):
            if len(s.split()) >= MIN_WORDS:
                found.append(s)
    # Block quotations: a > line of testimony length.
    #
    # A speaker-labelled line -- `> **Turhan:** I would very much like...` --
    # is TESTIMONY, not a heading. The old `startswith('**')` skip was meant to
    # ignore bold labels inside blockquotes and was silently excusing every
    # quotation set in that format from verification. A silent pass is worse
    # than a failure. Strip the label, then judge what remains.
    # ⚠ JOIN CONTIGUOUS `>` LINES FIRST. These manuscripts are hard-wrapped at
    # ~95 characters, so a block quotation is stored as many `>` lines. Harvesting
    # them LINE BY LINE splits one quotation into fragments, and a fragment whose
    # wrap happens to straddle an elision marker can never match the bank -- while
    # its neighbour, whose marker sits at line-start, passes. That produced four
    # phantom "untraceable" quotations in Volume II and sent a verification pass
    # hunting a bracket-stripping bug that did not exist.
    raw_full = open(path, encoding='utf-8').read()
    blocks, cur = [], []
    for ln in raw_full.split('\n'):
        m = re.match(r'^\s*>\s?(.*)$', ln)
        if m:
            cur.append(m.group(1).strip())
        elif cur:
            blocks.append(' '.join(cur).strip())
            cur = []
    if cur:
        blocks.append(' '.join(cur).strip())
    for s in blocks:
        s = re.sub(r'^\*\*[^*]{1,40}:\*\*\s*', '', s).strip()
        if len(s.split()) >= MIN_WORDS and not s.startswith('**'):
            found.append(s)
    return found


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 1
    ms_dir, bank_dir = argv[0], argv[1]
    extra = [a for a in argv[2:] if not a.startswith('-')]
    bank = load_bank(bank_dir, extra)
    if extra:
        print(f"[bank] extra evidence globs: {', '.join(extra)}")
    if not bank:
        print(f"!! NO QUOTATIONS FOUND IN BANK at {bank_dir}")
        print("   Nothing can be verified. Refusing to pass.")
        return 1
    print(f"[bank] {len(bank)} quotations loaded from {bank_dir}")

    total = traced = 0
    failures = []
    for p in sorted(glob.glob(os.path.join(ms_dir, '*.md'))):
        qs = manuscript_quotes(p)
        if not qs:
            continue
        for q in qs:
            total += 1
            # ELISION-AWARE MATCHING. A quotation may legitimately be shortened
            # -- "you may SHORTEN, you may never EXTEND or ALTER" -- and a
            # shortening is marked with an ellipsis. The joined block therefore
            # will NOT be a substring of any single source, because the source
            # has words in the gap. So: split on the elision, and require every
            # segment to appear in the SAME bank entry, IN ORDER.
            #
            # In order matters. Without it, a writer could assemble a sentence
            # the source never made from fragments scattered across one long
            # entry, and the checker would bless it.
            segs = [s for s in re.split(r'\s*(?:\[?\.\.\.\]?|\[?…\]?)\s*', q) if s.strip()]
            norms = [norm(s) for s in segs if len(s.split()) >= 3] or [norm(q)]

            def _fits(entry_text):
                pos = 0
                for seg in norms:
                    if not seg:
                        continue
                    i = entry_text.find(seg, pos)
                    if i < 0:
                        return False
                    pos = i + len(seg)
                return True

            n = norm(q)
            hit = next((b for b in bank if n and n in b[3]), None)
            if not hit and len(norms) > 1:
                hit = next((b for b in bank if _fits(b[3])), None)
            if not hit:
                # LAST RESORT: a DOCUMENT PRINTED ENTIRE. The book reproduces
                # whole artefacts -- a sixteen-article liturgy, a death notice,
                # a recruitment form -- which the banks store as separate
                # entries per article or per field. The joined block then
                # matches no single entry even though every word of it is
                # sourced. So: accept the block if every sentence-length piece
                # of it traces somewhere. That still catches an invented
                # sentence, which is the thing this script exists to catch.
                pieces = [norm(s) for s in re.split(r'(?<=[.!?;:])\s+', q)
                          if len(s.split()) >= MIN_WORDS]
                if pieces and all(any(p in b[3] for b in bank) for p in pieces):
                    hit = ('(composite)', '', 'document printed entire',
                           '', q[:200], 'multiple entries')
            if hit:
                traced += 1
            else:
                failures.append((os.path.basename(p), q))
        print(f"  {os.path.basename(p):<38} {len(qs):>3} testimony quotation(s)")

    print(f"\n{traced}/{total} quotations traced to the bank")
    if failures:
        print(f"\n!! {len(failures)} UNTRACEABLE QUOTATION(S) -- these are the "
              f"dangerous ones:\n")
        for f, q in failures:
            print(f"  [{f}]")
            print(f"     {q[:150]}")
            print()
        print("Every one of these must be either sourced or deleted before build.")
        return 1
    if total == 0:
        print("\n(no testimony-length quotations in the manuscript yet)")
    else:
        print("\nCLEAN -- every quotation in the manuscript traces to a sourced entry.")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
