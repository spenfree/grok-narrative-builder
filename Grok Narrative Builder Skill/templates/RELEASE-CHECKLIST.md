# Release Checklist

## Historical and editorial

- [ ] Project brief and chronology cutoff are stated in the apparatus.
- [ ] Every major scope-matrix row has a disposition.
- [ ] Each chapter passed an individual evidence and narrative review.
- [ ] Claims, quotations, dates, numbers, paragraph-final assertions, and tricolon claims were rechecked.
- [ ] Conflicts, source gaps, and current-front limits remain visible.
- [ ] The historical body is hermetically in-universe.
- [ ] The real-world apparatus begins after a literal historical seal (`END OF HISTORICAL RECORD`).

## Pointer resolution (C6 / paperwork theater)

- [ ] No `[E]` row cites only a wiki/fandom URL (see `POINTER-RESOLUTION.md`).
- [ ] Every `[E]` has primary/edition/owned-file locator.
- [ ] Inheritance/register audit followed pointers; unresolved pointers failed closed.
- [ ] `pointer_audit.py` run (smoke) when registers/packets exist.

## Handoff record

- [ ] Each shipped chapter has a passed `HANDOFF-GATE.md` on file.

## Visual

- [ ] Every figure has a historical job, source/provenance, caption, alt text, placement check, and harvest disposition.
- [ ] No generated/constructed figure exists without explicit Jordan approval (figure ID named).
- [ ] Negative findings recorded where no image serves.
- [ ] Rights/access restrictions are stated accurately.
- [ ] Rendered pages show no clipped, duplicated, orphaned, or irrelevant figures.
- [ ] Every placed figure has a `::: figure` anchor, a layout class, an in-world caption, real alt text, and a sealed provenance line in the plate list.
- [ ] No figure is reused without a `reuse_reason`, and none is placed by paragraph count or cycling.

## Edition design (2026-11-21)

- [ ] `DESIGN-BRIEF.md` approved by Jordan (date: ____ ), with the proof (cover, issuing page, opener spread, ~150 px thumbnail) on file.
- [ ] Built only through the shared `nb_build/`, with no per-volume build script.
- [ ] Front matter, annexes, and apparatus match the DESIGN-BRIEF manifest and were generated from the registers.
- [ ] Every exhibit has an `[E]` row in `EXHIBIT-REGISTER.csv`, an in-world label, verbatim text, and no analysis inside the box. It appears in the sealed exhibit list.
- [ ] No out-of-world sidebar, reader's note, definition box, or analysis callout in the body.
- [ ] No script inserted or templated prose (constitution 11 in the fork `SKILL.md`, which governs the numbering).

## Edition check (2026-11-21)

- [ ] Built with the shared `nb_build` (nothing ships on the old per-volume scripts).
- [ ] `check_edition.py` exited 0 on the exact PDF and EPUB to be delivered. Report path: ____
- [ ] Overrides (if any) listed with reasons, each approved by Jordan (`approved_by=Jordan`, date). No whole-book override of T1, T3, or T4: ____
- [ ] Contact sheet and sample pages were inspected by eye.

## Formats and preservation

- [ ] Authoritative manuscript and output versions are identified.
- [ ] EPUB/PDF/DOCX contents, headings, and figures agree where multiple formats are supplied.
- [ ] Rendered PDFs and representative EPUB destinations were inspected.
- [ ] Release manifest, hashes, and review limits are recorded.
- [ ] Earlier releases and failed candidates were preserved, not overwritten.
- [ ] The rebuild was built to `<project>\candidates\<date>\` first.
- [ ] **A rebuild that replaces a current final has Jordan's explicit yes** (date and quote: ____ ).
- [ ] Prior finals were moved to `<project>\Completed-versions\<name>__<delivery-date>.<ext>` (next to `Completed`) in every mirror. The date came from `RELEASES.md` or a dated delivery record matched by hash, never the file's modified time. `Completed-versions\RELEASES.md` was updated with hashes.
- [ ] A locked cover (if any) was used byte-for-byte.

## Release statement

- **Status:** NOT READY / READY FOR USER REVIEW / RELEASE READY
- **What was actually checked:**
- **What was not checked:**
- **Known limitations:**