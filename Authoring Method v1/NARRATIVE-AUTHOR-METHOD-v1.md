# Narrative Author Method v1

**Status:** working method, 2026-08-12  
**Purpose:** make one readable, evidence-led history that lets Jordan understand a subject without consuming every adaptation, reference book, or secondary guide.

This is the operating layer above `VOICE.md`. `VOICE.md` governs the sentence; this document governs the decisions that make a reader want the next sentence.

## The reader contract

Before research expands or prose begins, write this one-page agreement.

| Question | Required answer |
|---|---|
| The promise | What will the reader understand after this book that they cannot get from a timeline or wiki? |
| The reading experience | What should the book feel like: urgent, investigative, tragic, argumentative, intimate, panoramic? |
| The balance | Desired share of narrative, analysis, archival material, and visual reference. |
| The exclusions | What must this never become: plot recap, lore dump, reference manual, viewing guide, or academic catalogue? |
| The delivery | One-tome reading edition first; mobile EPUB is the primary reading target. A visual edition may add maps and figures, but cannot substitute for prose. |
| The calibration | Three passages Jordan wants more of, and three he never wants to read again. Revise this list only after his direct feedback. |

The contract is the arbitration rule. A true fact that does not help fulfil it belongs in a ledger, appendix, or nowhere.

## The authoring loop

### 1. Map the complete field once

Build an external scope matrix before drafting. Every major work, event, era, or conflicting account is marked:

`out of scope` · `mentioned` · `summarized` · `narratively treated` · `conflict explained`.

The project’s internal expected-work list remains useful, but it may not certify its own completeness. The matrix is the independent answer to “will I have to go elsewhere to understand this?”

### 2. Run an evidence preflight before the story corpus

Measure usable testimony in every research note before drafting: an 8+ word quotation with a
source locator. A note below 1.0 such quotations per 1,000 words is a summary and may not be the
sole basis for a narrative chapter. Build a separate quote bank first. Wiki/fandom URLs cannot be [E]; resolve to primary/edition/owned-file locators (POINTER-RESOLUTION.md).

Every quote-bank entry carries the exact text, primary locator, `[E]` or `[E-note]` status,
speaker or document maker, date when known, institutional interest, confidence marker, and
planned chapter home. `[E-note]` is a lead, not publication-ready wording. It must be checked
against the primary before it reaches quotation marks.

Index a source before committing a survey wave. Contents, date range, format, and a spot-sample
are enough to establish whether it actually contains the target era or whether it is a duplicate,
a selective source, or better used for a specific dispute. Research agents must write incrementally
to their assigned files; findings held only in a live context do not count as research.

### 3. Create a story corpus, not a fact heap

For every proposed set-piece, make an evidence card with:

- the event and its confidence marker (`[E]`, `[P]`, `[C]`, `[U]`);
- the people who could act, what each knew, and what procedure constrained them;
- the rejected or unaffordable alternative;
- who paid the consequence;
- the sourceable voice, document, image, or material constraint that puts the event on the ground;
- exact source locations for all names, dates, figures, and quotations.

No quotation, gesture, or exact figure enters prose without a traceable line in the card. A claim made from `[P]` or `[C]` material stays visibly qualified in the prose.

### 4. Build the chapter before writing it

Use the Chapter Workbench template. A chapter is not ready for prose until it has:

1. One arguable sentence.
2. A declared architecture: sustained argument or short scene-bearing sections.
3. Three to five decision cards, not merely an event list.
4. A named human consequence for every major turn.
5. Two planned returns to an earlier through-line.
6. A content budget: full treatment, compact treatment, one-clause pointer, or omission.

This is where completeness becomes selection. The book can cover everything material without granting every discovery equal dramatic weight.

### 5. Handoff gate (block before single-writer prose)

Complete `HANDOFF-GATE.md` (skill templates). **Do not draft** until all three pass:

1. **Zero wiki-as-`[E]` / C6 unresolved pointers** for the chapter unit (see `POINTER-RESOLUTION.md`).
2. **Quote bank** has ≥1 real `[E]` testimony-length (8+ word) voice **OR** a documented negative finding naming sources searched.
3. **Chapter workbench** decision cards are adequately filled **OR** thinness is asserted only after an Effort Gate research log.

### 6. Draft body prose first

Write the chapter as a reader encounters it. Start from a change of state, a document, a person in a concrete problem, or a stated judgment. Do not draft the chapter as a sequence of labeled facts and then attempt to make it read later.

The body carries its own analysis. A callout, bold sentence, caption, source note, or section-ending aphorism may identify a record problem; it may not contain the reason an event happened or the book’s only cross-chapter insight. If it does, dissolve it into the preceding paragraph.

### 7. Run category passes, not page passes

Do not polish a paragraph that may be cut. Run these passes across the chapter or book in order:

1. **Structure:** reverse outline, duplicate homes, missing decisions, dead sections.
2. **Device dissolution:** recover analysis trapped in boxes, bold, captions, or formulae.
3. **Evidence:** fill empty evidence cells; prefer contemporary documents; re-check cadence-heavy factual claims.
4. **Linkage:** pay the planned through-line returns by name.
5. **Line:** tense, rhythm, paragraph shape, diction, punctuation, and tics.
6. **Release:** structural integrity, scope matrix, rendered reading files, figures, provenance,
   and a closing-claim audit. Re-check every paragraph-final, section-final, and three-beat
   factual sentence against its source line. No unsupported hard specific survives because it
   lands well.

### 8. Use the right check for the right material

Run three profiles instead of applying narrative style metrics blindly to everything:

- **Narrative body:** evidence, people, paragraph and sentence rhythm, causal reasoning, devices,
  and reader momentum.
- **Archival apparatus:** source provenance, confidence handling, heading integrity, and clear
  separation of record from argument. It is not expected to meet narrative testimony or rhythm
  floors.
- **Release package:** independent scope matrix, duplicate headings and numbering, figure
  provenance, fresh output provenance, and rendered EPUB/PDF inspection.

Lint chapter by chapter. Whole-book metrics are useful trend data, never a pass certificate.

### 9. Judge with both instruments and a reader

`voice_lint.py` is a detector, not a substitute for taste. It catches measurable failure modes; the reader contract decides whether the prose earns its space. Each chapter review ends with three questions:

- Did I want to keep reading?
- Did the chapter make a claim and prove it through events?
- Could I now explain why this event mattered without repeating its plot?

Record Jordan’s answers in the project calibration file. Do not convert a single reaction into a permanent rule until it has survived a second passage.

Before acting on the abstraction:naming gate, measure it on at least three passages Jordan has
approved and one passage he has rejected in the same project. If subject matter, rather than
register, explains a legitimate high score, keep a visible project exception with that measurement
in its reason. Never solve the metric by adding names.

## The minimum useful quality bar

A review pilot is ready for reader feedback when it contains a real claim, at least one documented voice or record, a reconstructed decision, one human consequence, and a clear statement of what remains uncertain.

A publishable chapter is ready only when it also has an evidence trace, its through-line returns, an explicit scope status, and either a clean lint result or visible, justified exceptions. “The build completed” is never a publication claim.

## What this deliberately does not do

- It does not demand a fixed word count. Length follows explanatory work.
- It does not equate quotation volume with good writing. A document must change the reader’s understanding, not merely decorate a paragraph.
- It does not make every chapter a miniature database. The workbench is disposable scaffolding; the book is the deliverable.
- It does not permit worldbuilding to replace evidence. In-universe documents are evidence only when their provenance and limitations are named.

## Initial calibration from the UC audit

Keep the UC project’s concrete, dry, decisive energy. Replace the thin beat-by-beat cadence with longer causal paragraphs, and move the strongest callout thinking into them. The pilot in the UC review packet tests that move on Laplace’s Box without modifying the released edition.
