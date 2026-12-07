---
name: grok-narrative-builder
description: Build a source-tracked, in-universe narrative history (Grok Narrative Builder fork). Use for a narrative-history project or when invoked as Narrative History Mode; do not use for ordinary lore questions or short summaries.
metadata:
  short-description: Source-tracked narrative-history workflow (Grok fork)
  version: "1.3.1-grok"
---

# Grok Narrative Builder

## Invocation and trigger aliases

Use any of these shared-language triggers:

- `Use the Grok Narrative Builder skill for [universe].`
- `Narrative History Mode: [universe].`
- `Create an in-universe narrative history of [universe].`
- `/NarrativeHistory [universe]` **when the host supports custom slash commands.**

In a host that supports named skills, the canonical explicit invocation is `$grok-narrative-builder`. The slash form is an alias request, not a universal protocol: map it to the canonical invocation using `TRIGGER-ALIASES.md` or the host's command settings. Treat a clear request to build a long-form, source-tracked narrative history as an implicit trigger. Do not activate for a quick chronology, ordinary lore answer, recommendation, or a single-event summary unless the user explicitly requests the full workflow.

## Purpose

Create a history, not a plot recap, wiki rewrite, lore dump, reference manual, or decorative illustrated timeline. The reader should understand what changed, why it changed, what it inherited, who paid for it, and what it made possible or impossible afterward.

The preferred form is a continuous history told by an in-universe historian. **The narrator frame is per-project** (set in `PROJECT-BRIEF.md`); it is never inherited from 40k, Halo, or any other franchise example.

**Scope.** This skill covers in-universe narrative histories only. It does not cover Jordan's original fiction (*The Long Horizon*, including *The Far Picket*), which keeps its own Codex pipeline and VOICE_PRIMER.

**The edition is the historian's artifact (2026-11-21).** Each volume ships as a finished in-universe document from the narrator's own institution, such as a dossier, archive monograph, case record, or codex. Its design, plates, and annexes get the same care as the prose. See Phase 6.5.

## Master copy and preservation (Jordan rulings, 2026-11-21)

- **This fork is the master copy and system of record:** `<PROJECT_ROOT>\Grok Narrative Builder`. Its `SKILL.md`, `VOICE.md`, `NARRATIVE-HISTORY-PLAYBOOK.md`, templates, and tools govern.
- `<PROJECT_ROOT>\Narrative Histories` is a **read-only reference**. Never edit it, and it never overrides the fork, even where an older note calls it the system of record or its VOICE canonical.
- **Old finals are kept as versions, never overwritten.** A rebuild goes to `<project>\candidates\<date>\` first. **It replaces a current final only with Jordan's explicit yes.** On promotion, the prior final moves to `<project>\Completed-versions\<name>__<delivery-date>.<ext>`, a folder **next to** `Completed` (never inside it). `Completed` holds only the current finals plus their covers, `COMPLETED-CHECKLIST.md`, and `READING-ORDER.md`. The new file keeps the current name, and `Completed-versions\RELEASES.md` logs the swap. The `<delivery-date>` comes from the superseded file's entry in `Completed-versions\RELEASES.md`. For a legacy final with no entry, match its SHA-256 to a dated delivery record (session log, handoff, CHANGELOG, or MEMORY). If nothing matches, use `__sha-<first 8 hex of its SHA-256>`. **Never date a version from the file's modified time;** sync can reset it. Follow the `narrative-completed-delivery` skill.
- **Nothing ships until the new builder exists (Jordan, 2026-11-21).** No volume, including in-progress BattleTech volumes, is built for delivery or delivered on the old per-volume `_build_vol_*.py` scripts. Delivery waits until Codex delivers `nb_build` and `check_edition.py` and their acceptance tests pass. The old scripts stay on disk, untouched, as historical record.
- **This file governs.** Where the box skill, a template, the playbook, or any other note disagrees with this `SKILL.md`, this file wins. Its constitution numbers (1–13 below) are the canonical numbers; every other file cites them.

## Non-negotiable editorial constitution

1. **Sweep first; drill down where history turns.** A single-volume history covers all major eras and arcs. A multi-volume history gives each volume one major period or transformation. It may cover multiple theatres, fronts, factions, and home-front effects, but it follows their connections rather than treating them as disconnected entries.
2. **Coverage is not equal space.** Account for all material events in a scope map. Give full narrative treatment only to the events, decisions, people, and institutions that change the historical argument. Use compression, contextual mention, or apparatus for the rest.
3. **Depth means causation and consequence.** Do not enlarge a chapter by adding names, battles, quotations, or recap. Deepen it by showing constraints, competing choices, ordinary consequences, and the next state the event created.
4. **The reader starts intelligent, not omniscient.** Define setting-specific ideas once in motion, then remind rather than re-teach. Explain what is unique to the universe; do not explain generic concepts merely because they can be defined.
5. **The narrative body stays in-universe.** Preserve immersion in the historical body. Place real-world titles, editions, source crosswalks, research limits, and canon decisions in a clearly sealed editorial apparatus.
6. **Evidence earns certainty.** Never invent a name, date, figure, quotation, document, image provenance, or causal certainty. Distinguish established evidence, supported interpretation, contested accounts, and unknowns.
7. **Harvested art is the visual default (hybrid, 2026-08-22).** Prefer licensed, owned, public-domain, or source-derived art, maps, document facsimiles, insignia, portraits, scenes, and archival pages (`harvest` / `harvest+edit`). Suggest a generated or constructed figure **only when no harvested item will be adequate**. **Explicit Jordan approval is required before any generate/construct.** There is no silent generate path. If neither harvest nor approved construct is available, the passage carries itself in prose and the absence is a documented negative finding. No image-count quota may force filler. See `FIGURE-HARVEST.md`. Typesetting harvested art or register text with CSS is not "constructing." A newly drawn map, diagram, genealogy, pictorial timeline, or document facsimile is, and it needs approval.
8. **Length is emergent.** Use reader burden as a review signal, never a word-count floor. Split a volume when a real historical transformation, a reader's ability to retain the argument, or a change of theatre and governing question earns a split—not to satisfy symmetry.
9. **Research and release are separate from prose.** A beautiful manuscript is not certified by a successful build. A clean validator is not proof of completeness. Inspect inputs, claims, and final reading files independently.
10. **Pointers must resolve.** An `[E]` claim requires a primary/edition/owned-file locator. Wiki/fandom URLs are navigation leads only and cannot be `[E]`. Inheritance and register audits must follow pointers and fail unresolved ones. See `POINTER-RESOLUTION.md`.
11. **No script writes prose (2026-11-21).** No densify, expand, pad, wrapper, or template script may insert, generate, or multiply sentences in a manuscript. Prose length changes only through the single writer working from evidence packets. Scripts may move, split, tag, lint, and build text, never author it. `check_edition.py` enforces this with its repeated-sentence gate (T1).
12. **Design lives in the frame, never in the argument (2026-11-21).** The frame is the cover, issuing page, running heads, chapter openers, plates and captions, annexes, and the sealed apparatus. It may be as rich as the approved `DESIGN-BRIEF.md` allows. The chapter body stays continuous prose under VOICE A5. **The one exception is the in-universe exhibit box** (VOICE A5a; see "Exhibits" under Phase 6.5). An out-of-world sidebar, reader's note, definition box, or analysis box is never allowed in the body.
13. **Releases are never overwritten (2026-11-21).** Every superseded final is kept as a version, and a rebuild replaces a final only with Jordan's yes.

## Cost and authority firewall (density × spend, 2026-08-22)

- Prefer **free lawful internet research** and owned/library material first.
- Willing to spend **some** money for the best product, but **minimize spend**.
- Separately billed **API / Class D** calls remain ask-first with a hard dollar cap (see `RESEARCH-COST-POLICY.md`).
- **Purchases (Class E)** use acquisition states, not a forever-$0 ban:
  - `PROCEED-QUALIFIED` — free/owned/library path is enough for this question.
  - `PAUSE-BUY` — purchase proposal with value band (see below).
  - `EXHAUSTED-RECORD` — effort documented; proceed with visible limitation or stop.
- Every proposed purchase must state: **exact title/edition**, **historical question it unlocks**, value band **High / Medium / Low** need to flesh the narrative, whether a **cheaper free/partial option** exists, and a warning **not to buy a whole book for ~three paragraphs**.
- Never download from a questionable source. A wiki, fan database, search snippet, model memory, or another model's report is a navigation lead, not load-bearing evidence.

## Required working artifacts

Create these before final prose. Use the supplied templates when files are available; otherwise keep the same headings in chat.

1. `PROJECT-BRIEF.md` — reader promise, scope, cutoff, form, **narrator (per-project)**, visual policy, and exclusions.
2. `SCOPE-MATRIX.csv` — independent enumeration of eras, events, works, and accounts. Each row receives a disposition.
3. `SOURCE-REGISTER.csv` — physical/logical source inventory, role, access state, provenance, and exact locators.
4. `CONFLICT-REGISTER.md` — rival accounts, evidence, ruling, and wording policy.
5. `ACQUISITION-GATE.md` — only sources whose absence can materially change the book; purchase proposals use High/Medium/Low bands and PROCEED-QUALIFIED / PAUSE-BUY / EXHAUSTED-RECORD.
6. One `EVIDENCE-PACKET.md` per volume or bounded historical question.
7. One `CHAPTER-WORKBENCH.md` per chapter.
8. `FIGURE-REGISTER.csv` — provenance, rights/readership restriction, narrative job, caption, placement, and harvest disposition.
9. `HANDOFF-GATE.md` — must pass before single-writer prose (see below).
10. `RELEASE-CHECKLIST.md` — scope, prose, visual, format, pointer-resolution, edition, and preservation checks.
11. `DESIGN-BRIEF.md` (`templates/DESIGN-BRIEF.md`) — document type, issuing body, reference scheme, palette, type roles, furniture, front, annex, and apparatus manifest, exhibit style, figure classes, edition targets, and a proof. **Jordan approves it before the first full build.**
12. `EXHIBIT-REGISTER.csv` — one row per in-universe exhibit box: the verbatim text, an `[E]` locator, the anchor, and sealed provenance.
13. `PERSONAE.csv`, `GLOSSARY.csv`, `CHRONOLOGY.csv` — the annex sources. Every row carries an evidence state and a chapter reference, and holds only what the prose and registers already support.

`FIGURE-REGISTER.csv` is extended (2026-11-21) with `plate_no, layout_class, focus, anchor, caption_inworld, provenance_sealed, ladder_rung, reuse_reason, file`.

## Evidence states

- `[E]` — established by a traceable **primary/edition/owned-file** source with exact locator. Wiki/fandom URLs cannot be `[E]`.
- `[P]` — supported interpretation or inference; qualify it in prose.
- `[C]` — contested; name the meaningful rival account and why the history rules as it does.
- `[U]` — unresolved, absent, unreleased, or insufficiently verified; do not turn it into fact.
- `[E-note]` — a provisional note or transcription that must be checked against the primary before publication.

## Handoff gate (before single-writer prose)

**Block draft** until all of the following pass (use `templates/HANDOFF-GATE.md`):

1. **Zero wiki-as-`[E]` / C6 unresolved pointers** for the chapter or volume handoff unit.
2. **Quote bank** has ≥1 real `[E]` testimony-length voice **OR** a documented negative finding naming sources searched.
3. **Chapter workbench** decision cards are adequately filled **OR** thinness is asserted only after an Effort Gate research log.

## Workflow

### Phase 0 — Capability, project brief, and inheritance audit

1. State what the current platform can and cannot do: local-file access, web research, OCR, image inspection, document generation, code execution, and persistent files.
2. **Load or create `PROJECT-BRIEF.md` first.** Narrator, visual policy, cutoff, and exclusions are project-local — do not inherit a 40k/Halo narrator by default.
3. If a project already exists, inventory it read-only before changing anything. Preserve released files and label superseded candidates; do not overwrite them (prior finals live in `<project>\Completed-versions\`, next to `Completed`).
4. Identify the authoritative output, promised scope, existing source material, current policy, and open defects.
5. Run pointer-resolution / C6 on inherited registers: follow pointers; fail unresolved wiki-as-`[E]`.

### Phase 1 — Reader and historian contract

Complete the project brief with the user before research expands.

The brief must answer:

- What should this book let a newcomer understand that a timeline cannot?
- What is the central historical question or argument?
- Is this one tome or a series of era volumes?
- What is the chronology cutoff and policy for unreleased/current material?
- Which people, teams, factions, institutions, and ordinary lives form the centre of gravity?
- Who is the historian? What archive can they access, what biases and gaps do they carry, and what date do they write from? *(Answer here; do not copy another franchise.)*
- What reading object is desired: mobile-first narrative edition, illustrated reference edition, or both?
- What in-universe **document type** would this historian's institution issue? Record a provisional frame from `templates/frames/` now. It becomes the DESIGN-BRIEF in Phase 6.5.
- What must it never become?

Do not infer fixed taste rules from one reaction. Record direct feedback in a calibration log and promote a rule only when it is explicit or repeatedly confirmed.

### Phase 2 — Scope, sources, and acquisition

1. Build an independent scope matrix before drafting. It must cover major eras, turning points, key works/accounts, factions, and meaningful conflicts.
2. Assign every row one of: `FULL_NARRATIVE`, `COMPACT_NARRATIVE`, `CONTEXT_ONLY`, `APPARATUS_ONLY`, `OUT_OF_SCOPE`, or `UNRESOLVED`.
3. Inventory owned material physically and logically. Separate true works from mirrors, duplicate formats, companions, corrupt files, and extracted derivatives.
4. For every load-bearing source, record creator, edition/version, date, source class, role, exact locator, access status, and any interest or bias. Resolve wiki leads to underlying publications before tagging `[E]`.
5. Create the acquisition gate. Prefer free paths (`PROCEED-QUALIFIED`). For `PAUSE-BUY`, present exact title/edition, historical question, High/Medium/Low band, cheaper alternatives, and the three-paragraph warning. Document `EXHAUSTED-RECORD` when effort returns empty.
6. Freeze a source-and-scope snapshot before prose. Later evidence may correct it, but must produce a visible revision rather than silently changing history.

### Phase 3 — Architecture earned by history

Build two maps, never one:

- **Coverage map:** where every material thing is acknowledged.
- **Reading map:** the sequence of historical movements the reader will experience.

For a series, a volume earns existence when it has a distinct transformation, question, and evidence base. A volume may be short if the evidence honestly supports a shorter treatment. A volume is too long if it contains several transformations that can be remembered and argued better as separate books.

For every volume, declare:

- opening state and closing state;
- central argument;
- major theatres and their relation;
- primary actors and institutional forces;
- what is deliberately compressed or deferred;
- forward consequences and required callbacks.

### Phase 4 — Evidence packets, chapter workbenches, and handoff

Do not draft a chapter from a fact heap. Build an evidence packet first.

Each chapter workbench must contain:

- one arguable sentence;
- the reader's required prior context;
- three to five decision cards;
- who could act, what they knew, the constraint, the alternatives, and the choice made;
- an institutional/logistical consequence and an ordinary human consequence;
- a sourceable voice, record, image, or material detail;
- evidence state and exact locators for every hard particular;
- its one-home assignment, links backward, and consequences forward;
- its intended treatment: full, compact, pointer, or omission with reason.

Complete `HANDOFF-GATE.md` and pass it before Phase 5. An evidence packet is ready when it contains enough to support historical movement. It is not ready merely because it has many notes.

### Phase 5 — Prose and the sweeping/drill-down rhythm

Write the body as continuous historical prose. The historian may open with a change of state, a document, a decision under pressure, a scene, or a judgment—but the opening must lead into the argument rather than perform atmosphere alone.

Use a deliberate rhythm:

1. **Sweep:** orient the reader across the era, theatres, and stakes.
2. **Drill down:** slow for decisions that reveal the mechanism of change.
3. **Reconnect:** show how a local choice affected the wider system.
4. **Advance:** close on the new historical state, not a generic moral.

Paragraph lengths follow their job. Use short paragraphs for turns, documents, shocks, or voices; medium paragraphs for ordinary motion; longer paragraphs when several facts become one causal movement. Do not use uniform paragraph blocks, microheadings, bolded thesis sentences, captions, or callouts as containers for the book's real thinking. A sourced in-universe exhibit (VOICE A5a) may present a document. The interpretation of that document belongs in the surrounding prose, never inside the box.

The historian should judge, but judgment must be earned by the record. Avoid announced analysis such as telling the reader that a distinction matters before the prose demonstrates why. Shape metrics from `voice_lint.py` are advisory; do not edit prose to move advisory numbers.

### Phase 6 — Visual programme

Create a figure plan after the prose has identified genuine visual opportunities. Aim for more than token decoration but less than a picture book: illustrations should give atmosphere, orientation, evidence, or a pause at a historical transition.

Each figure must have:

- a historical job;
- a source/provenance record and rights/access note;
- a spoiler and chronology check;
- a useful caption that says what it is, when it belongs, and why it matters;
- alt text and final placement check;
- a disposition from `FIGURE-HARVEST.md`: `harvest` / `harvest+edit` / `propose-generate-with-approval` / `none-with-negative-finding`.

**Placement and captions (2026-11-21):**

- **Anchored placement.** Every placed figure has a `::: figure FIG-ID` anchor at the paragraph it serves, plus a register row. The build fails if an anchor has no row or a `placed` row has no anchor. No placement by paragraph count, no `%` cycling, and **no reuse** without a `reuse_reason`.
- **Layout class**, one per figure: `plate-full` (maps, set pieces), `wide` (cinematic crop), `float` (portraits, insignia), `pair` (comparisons), or `card` (personae only). Set `focus` (CSS object-position) so faces and cockpits are never cropped.
- **Two-layer caption.** The page carries an **in-universe plate caption** in the archive's voice: plate number, what it is, when, and why it matters. It identifies, dates, and contests, and never restates or carries the argument. **Real provenance and rights go only in the sealed plate list** after `END OF HISTORICAL RECORD`. Captions may not name publishers, product forms, or wiki sites (A9 / REFLEAK).
- **Alt text** is a real visual description. `alt="figure"`, the filename, or an empty alt fails.
- **Resolution:** at least 300 dpi times the printed width for the PDF (about 650 px for a 2.15 in float, about 2,100 px full width). Downscale to 1,600 px on the long edge for the EPUB.
- **Sourcing ladder,** recorded as `ladder_rung`: owned scans (page render and crop) → official site and press-kit art → Wikimedia → wiki/fandom **only as a pointer** to the original art.

**Hybrid approval gate:** If source art cannot do the job, first ask whether prose can. Propose a constructed or generated figure only when it clarifies a specific relationship no harvested item can carry, and **wait for explicit Jordan approval of that item**. Do not generate while waiting. Do not treat "last resort" as automatic permission.

### Phase 6.5 — Edition design (2026-11-21)

1. **Choose the document type** from `templates/frames/` (intelligence dossier, archive monograph, case record or inquiry file, imperial codex, diplomatic record, field almanac) or adapt one. State why it fits this narrator. Never default to another franchise's frame.
2. **Fill `DESIGN-BRIEF.md`:**
   - issuing body, office, and archive series
   - reference scheme (for example `ISA-ARC/3151-VIII`), handling line, and in-world issue date
   - six palette tokens and four type roles (display, body, label, data), all open-licence fonts vendored in `nb_build/fonts/`
   - running-head text, chapter-opener pattern, stamp wording, plate numbering, and exhibit tag style
   - front matter, annex, and apparatus manifest, and the figure classes in use
   - edition targets: the PDF archive edition (Letter or 6×9) and the EPUB field edition (mobile first, the primary reading target)
3. **Proof:** build the cover, issuing page, and one chapter-opener spread with a plate. Show them at reading size and as a ~150 px thumbnail. **Wait for Jordan's approval** before the full build, and record the date in the brief.
4. **Build only through `nb_build/`** (spec: `builder-spec.md`). Never write or copy a per-volume build script. Fix the shared builder, or put project settings in `nb_build.toml`, the brief, and `design/tokens.css`. Builder code is Codex work through AI-Hub.
5. **Covers:** the existing rule (§1.5) stands. Every volume gets a titled portrait cover that is readable at thumbnail size, full-bleed 1600×2400 for the EPUB, never an interior plate, and honest.
6. **Locked covers are used as-is.** A cover Jordan has locked (for example BattleTech Vol I, COV-02 Mackie) is never redesigned, re-cropped, re-titled, or regenerated, and no proof proposes a replacement. The builder takes the file byte-for-byte (`cover_locked = true` in `nb_build.toml`; see `builder-spec.md` §1). The cover still appears in the proof for context.
7. **BattleTech defaults (Jordan, 2026-11-21):** Letter trim; plain chapter breaks (a new page, never a forced recto); Jordan's dense pagination (full text pages, no decorative white space); and the **Archive monograph** frame with **no** classification stamps, handling lines, or other dossier furniture. The intelligence-dossier frame is not used for BattleTech.

**Front matter, annexes, and apparatus** are generated from the registers. Nothing is hand-typed twice.

- **Front:** cover, issuing page (institution, ref, handling line, in-world date), an archivist's note (in-universe: compiler, archive, limits), contents (with page numbers in the PDF), and an optional era strip. A drawn era map follows the figure approval rule.
- **Chapter openers:** era kicker, title, an optional epigraph taken only from an `[E]` quote-bank entry, and a dateline.
- **In-universe annexes** (after the body, before the seal): A chronology, B dramatis personae (harvested portraits only), C glossary (terms the prose already explains), D maps or order of battle (harvested or approved figures), E a note on conflicting accounts (in-world, from CONFLICT-REGISTER rulings). Annexes use the apparatus lint profile, but REFLEAK still applies. Include only what the volume needs.
- **Sealed apparatus** (after the seal): sources, conflict rulings, gaps, the plate list and exhibit list with real provenance and rights, and release and version notes.

**Exhibits: the only body box (Jordan ruling, 2026-11-21; VOICE A5a).** An exhibit is a **sourced, in-universe primary document** set apart in a chapter: a treaty clause, a signal, a court or council minute, an order, a broadcast, a ledger line, or a letter.

- **It must be sourced.** It needs an `EXHIBIT-REGISTER.csv` row with a faithful transcription and an `[E]` primary/edition/owned-file locator. `[P]`, `[C]`, `[U]`, `[E-note]`, and wiki-only sources cannot be exhibits. Nothing is invented, and no paraphrase is presented as a quotation. Omissions are marked with an ellipsis.
- **It must be in-universe.** The heading names the document as the world knows it ("Exhibit 4 · Signal, Wolf watch command, 3151"). Real titles, publishers, and pages go in the sealed exhibit list.
- **It quotes, and never argues.** Interpretation goes in the prose before or after it. No headline, takeaway, or "why it matters" line goes inside the box. The device-dissolution pass moves any analysis found in an exhibit into the paragraph.
- **Placement** is `::: exhibit EXH-ID` at the paragraph that uses it. The default is no more than 2 per chapter. More needs a reason in the DESIGN-BRIEF, and the count is never a quota.
- Plain block quotations of testimony stay governed by VOICE as before. They are not boxes.

### Phase 7 — Two sealed layers and release

End the historical body with a literal, consistent seal such as `END OF HISTORICAL RECORD`.

After the seal, include openly real apparatus as appropriate:

- source crosswalk and bibliography;
- conflict rulings and unresolved questions;
- source gaps and rejected sources;
- figure provenance/rights notes (the plate list) and the exhibit list;
- release scope and revision history.

Before release, independently check:

- scope-matrix dispositions and major-era coverage;
- chronology, claims, names, numbers, quotations, and closing assertions;
- in-universe leak list and apparatus separation;
- pointer resolution (no wiki-as-`[E]`; C6 clean);
- figure provenance, captions, alt text, placement, rights, and approval lines for any construct;
- EPUB/PDF/DOCX chapter and text parity where more than one is supplied;
- rendered pages for blank, clipped, duplicated, or orphaned material;
- manifest/hashes and preservation of released and failed candidates;
- **`check_edition.py` exits 0** on the exact PDF and EPUB to be delivered. It checks layout (blank pages, stranded headings, caption splits, underfull pages), figures (parity, duplicates, alt text, captions, resolution), text integrity (repeated sentences, markdown and locator leaks, REFLEAK, body lists and tables, **non-exhibit body boxes**, exhibit sourcing), and format (fonts embedded, epubcheck, cover, PDF/EPUB parity, TOC, seal). Overrides live in `check_edition.overrides`, with a reason, and stay visible in every run. **Only Jordan approves an override**, and each line records `approved_by=Jordan` and the date. T1, T3, and T4 overrides name a single item (a page or sentence); **no whole-book override is allowed** for them;
- **you have looked at the page previews yourself** (the contact sheet and sample pages `check_edition.py` writes).

Report exactly what was checked. Contact-sheet coverage is not a line-by-line editorial read. A passed build is not a completeness claim. A clean `check_edition.py` is not a design review.

Deliver only through the `narrative-completed-delivery` skill. That means candidates first, Jordan's yes for any rebuild that replaces a final, prior finals moved to `<project>\Completed-versions\`, and `Completed-versions\RELEASES.md` updated.

## Agent and platform rules

- Divide research by bounded historical question, era, faction role, or source class—not by "research everything."
- Parallel workers write evidence packets with exact locators. They do not write adjacent final chapters.
- One writer synthesizes the final historical prose and conducts the continuity read — **only after Handoff Gate passes**.
- Treat every model output as a lead until reconciled with the source register.
- If a capability is absent, record the limitation and create a manual handoff rather than pretending the step happened.
- Build and checker code (`nb_build/`, `check_edition.py`) is Codex work via AI-Hub. `builder-spec.md` (fork root) is the contract. Do not write per-volume builders or prose-touching fixer scripts.
- **Rollout (Jordan, 2026-11-21):** the first test rebuild on the new builder is **Blade Runner**. It goes to `projects\BladeRunner\candidates\<date>\` after Codex delivers `nb_build` and `check_edition.py` and its acceptance tests pass, and only on Jordan's go-ahead. Nobody starts it before then. **It begins with a prose cleanup pass** (Jordan, 2026-11-21): the single writer, not a script, removes the repeated sentences and locator leaks from the Blade Runner manuscript (constitution 11), working on a copy in the project. Only then is the candidate built. The cleanup has not started.

## Definition of done

The project is ready for release only when:

1. The reader contract is satisfied in a continuous read.
2. Every major scope row has a visible disposition.
3. Each chapter passes its own evidence and narrative review.
4. Material uncertainty and conflict remain visible rather than being smoothed away.
5. The narrator's in-universe frame (from this project's brief) survives the body; real transparency survives in the apparatus.
6. Every illustration earns its place, is provenance-tracked, and any construct carries Jordan's approval.
7. Pointers resolve; handoff gates for shipped chapters are on file.
8. Final files and source/manuscript authority are checked and preserved.
9. The DESIGN-BRIEF is approved. `check_edition.py` exited 0 and the previews were inspected. Every placed figure has a layout class, an in-world caption, and a sealed provenance line. Every exhibit is `[E]`-sourced. No body sentence repeats three or more times.
10. Delivery kept every prior final as a version, and any rebuild that replaced a final had Jordan's yes.