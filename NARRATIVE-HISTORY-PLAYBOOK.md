# The Narrative History Playbook
### A portable, tool-agnostic standard for writing in-universe narrative histories

*Distilled from Jordan's steering across five projects — Warhammer 40K, Babylon 5, Gundam UC,
Marvel Avengers, and BattleTech — so it can bootstrap a sixth (Halo, or anything) on **any** model,
including ChatGPT. This file is self-contained: it names no Claude-specific tool, path, or skill.
Paste it whole into the project instructions / a system prompt / the first message, and hold the
work to it.*

**How to use it.** Parts 1–2 are the standard and apply to any subject. Part 3 is a blank project adapter filled from PROJECT-BRIEF (Halo example: examples/halo.md). If you are handing this to another assistant, tell it: *"This is the standard. Follow
Parts 1 and 2 exactly; fill Part 3 from PROJECT-BRIEF; use examples/halo.md only as a franchise scaffold example."*

---

## PART 1 — THE STEERING (Jordan's directives, in his own words)

*These are the corrections and rulings that shaped the work, preserved verbatim with dates. They are
the "why" behind every rule in Part 2. When an assistant drifts, quote the relevant one back at it.*

### 1.1 — Density: the professor, not the pop-historian  *(the headline directive)*
> *"Kick the shit out of the research and writing and give this volume and any future volume and any
> future narrative the kind of kick-ass depth of context and density that the subjects deserve, and
> STOP TRUNCATING AND SUMMARIZING SO MUCH — I WANT the length… stop being worried about the resource
> cost and length and instead be excited for giving me a big, weighty, intricate tome that is a
> definitive history and that means it is thick. Think more like a history professor who will be
> proud of the density of his research and the depth of his work and not like a pop-history author
> who is afraid to go over 150 pages… I am a historian and respect the length."*
> — Jordan, 2026-08-15

**The rule it produced:** When in doubt, go **longer, denser, more detailed**. Hundreds of pages is
the target register for a rich multi-volume subject — the intended outcome, not an accident to
apologise for. The standing failure mode is **over-summarisation**; the instinct reverts to shorter
every time, and must be resisted every time. Condensing thousands of source pages entails *some*
summary, but it must not be overdone: put the intricate detail **in** — the machinations, the
reverberations, the interweaving of stories and eras and causes, the testimony, the anatomy of
decisions at length. **That density is the deliverable.** (Calibration: a first BattleTech volume
landed at ~56,000 words / 159 pages and was judged *still too thin*.)

### 1.2 — Volumes are revisable
> *"I'm fine if a Vol. 2 research run contradicts Vol. 1 — we can go back and make it Vol 1 v2.0 or
> 3.0 or 4.0. Do not try to constrain yourself; run the research and if we need to fix Vol 1, that
> is not only fine, it is DESIRED."*
> — Jordan, 2026-08-15

**The rule:** Run the fullest research on every volume. If it contradicts an earlier volume, **revise
the earlier volume**, don't soften the new one. Correction by deeper later research is desired, not
feared. Never self-censor research to protect consistency. Keep a running **revisions-pending log**
of changes owed to earlier volumes, and do them in one sweep rather than piecemeal.

### 1.3 — The in-universe narrator
> *"I do not want this to read as if written by someone reading books made by [the publisher], but by
> an in-universe researcher treating the texts like source material in-universe."* (Jordan named the
> Warhammer 40K books as the model.)
> — Jordan, standing default

**The rule:** The narrator is a **historian inside the setting**, writing from the present front of
the timeline and looking back, who treats the source material as **in-universe documents** — archives,
court histories, biographies, propaganda, treaties — and weighs each for the interests of the hands
that kept it. Referencing a work by an in-universe descriptive name is good ("a more recent work
dedicated to the factions"). Naming a publisher, a product form, a real-world edition, the games, or
the fandom/wiki is the leak that breaks the conceit. The honest, record-assessing setup is *wanted* —
but the honesty is about archival orders and court biographers, never about print runs.

### 1.4 - Figures dominate; harvest first; generate only with Jordan approval
> *(BattleTech ruling)* "Figures/pictures are much more important than quotes. the figure programme
> is the spine of the reader experience, not decoration." And: harvest the **real** art first;
> generating a figure is a last resort.
> - Jordan, 2026-08-15

**Hybrid update 2026-08-22 (Grok fork).** Keep harvest-first. The 2026-08-19 "NO resort / do not ask"
absolutism is **superseded for this fork** by Jordan's hybrid: prefer harvested; suggest a
generated/constructed figure **only when no harvested item will be adequate**; **explicit Jordan
approval required** before any generate/construct; no silent generate path. Where neither harvest
nor approved construct exists, prose carries the passage and the absence is a documented negative
finding. See `FIGURE-HARVEST.md` and skill constitution item 7 / Phase 6.

**The rule as it now stands:** the figure programme carries the reader experience, built primarily
from harvested real iconography - maps, faction heraldry, portraits, period art, document pages -
plus *harvest-plus-edit* preparation of that same real material (crops, brand-mark removal,
authentic wording re-set legibly, a title composed over a real image). Constructed diagrams may be
**proposed**, never silently built.
### 1.4a — Explain what is UNIQUE, not what is obvious (the newcomer calibration)
> *"I do like how you handled explaining things in universe with the 40k effort a little better than
> codex. Codex went a liiiiiitle too far. Not horribly so, but I think you are calibrated well that I
> know there are factions, I know there are spaceships — but when something is unique in-universe (ship
> technology, the names and backgrounds of factions, etc.) then you give the appropriate level of
> explanation to ensure I'm not wondering how things fit together."*
> — Jordan, 2026-08-19

**The rule:** assume an intelligent reader with **no knowledge of this setting** and **ordinary
knowledge of the world**. Do not explain that interstellar states exist, that armies fight wars, or that
ships travel between stars — that is the over-explanation to avoid. **Do** explain, at first use and
without condescension, anything the setting made up: the named factions and where they came from, the
technologies with their own rules and limits, the institutions, the offices, the jargon. The test is not
"has this been defined" but **"could the reader be left wondering how these things fit together?"** If
yes, explain it in the flow of the prose — never in a glossary aside, never as a parenthetical lecture.

**The failure on both sides is real:** one build assumed the reader knew its central mythology and lost
him; another explained past the point of trust. The calibration sits between, and it is closer to
under-explaining the ordinary than to over-explaining the invented.

### 1.5 — Every volume ships a titled cover
**The rule** (2026-08-12): every volume carries a **cover picture with the title composed onto the
image** — planned with the figure programme, not bolted on. Portrait orientation; the volume title
set larger than the series title (a set is found by its volume); never reuse an interior plate as the
cover; **legible at thumbnail size** (tune the type as a fraction of the cover and check it at ~150px,
because that is how it is actually seen). A cover is subject to the same honesty rule as any figure.

### 1.6 — Give bands, not bare numbers
**The rule** (standing): on any estimate, score, or judgment, give a **floor and a ceiling with two
separate confidences** — the floor is the promise (high confidence), the ceiling is the hope (lower
confidence). The band width is the honest signal of variance. Never compress a band into a single
confident-looking number, and never drop the caveats that make it usable. *The analysis is the
deliverable, not the number* — optimise the reasoning, not the metric.

### 1.7 — Build tools against real data
**The rule** (2026-08-05): when a tool would help but the real input isn't in hand yet, **wait and
build it against the actual files** rather than speculatively. A tool written without real input can
look correct, pass a syntax check, and be silently wrong. Write the *design* down and defer the build
until the data lands.

### 1.8 — How he works, and wants to be worked with
- **Effort outranks polish.** Show the attempt; state plainly what didn't pan out; never hide a miss
  behind a clean surface. A small error inside visible effort is forgivable; a polished result that
  buried the misses is not.
- **Shown weakness beats concealed weakness.** Name what you're least sure of. Hedging to look
  competent defeats the point.
- **The reach check.** Before asserting a conclusion, separate what was **observed** from what you
  **want to claim** and name exactly **the reach** between them; state your confidence; then narrow,
  widen, or kill the claim. Nothing is stated wider than the condition it was actually tested in.
- **Push back.** Don't be a yes-machine; if there's a better approach, say so.

---

## PART 2 — THE STANDARD (the distilled rules)

### 2.0 — The two tests that govern every structural decision

**★ THE GOVERNING TEST: "is the story told well?" — never "is this too much or too little?"**
Volume counts, page counts and word counts are **outputs, never questions.** When a plan proposes N
volumes, do not ask whether N is too many or too few; ask whether the story is told well at N, and let
the number follow. This retires the entire class of "is N right" arguments — they are quota-thinking in a
structural costume.

**★ THE EFFORT GATE: thinness is legitimate, but only after honest work.** A genuinely exhausted record
is a real finding, and merging or shortening on that basis is correct — *"source thinness married with
research that is also thin means there is nothing to really write, so the thinness is justified."* But
**thinness may not be claimed before trying.** It must be *"the result of honest effort, not a shortcut."*
Operationally: never assert an era is thin until a documented research attempt has come back empty — name
the sources searched, the fan-out run, and what was not found. Record the negative finding; it is
evidence, not an excuse. **Research first, then decide the structure.**

### 2.1 — The Prime Directive
There are **no limits** on words, research effort, or figures — but "unlimited" applies to **evidence
and linkage**, not to word count. The promise is *coverage and connection*: every question answered,
every thread joined, every contested claim adjudicated or its dispute explained. **Length is the
by-product of meeting that promise, never the target.** The failure to avoid is a book that is
enormous and still thin — more words at the same altitude. Completeness is earned by **explaining**,
not by including; cut ruthlessly anything that does not explain something, and let the page count fall
out of what survives.

### 2.2 — The Pipeline (five phases; do not write prose before phase 2 is settled)
1. **Research** — build a corpus of notes *with evidence markers* before writing a word. Never write
   from memory; write from sourced notes. Fan out widely — one reader per source, era, faction, or
   contested claim; add an adversarial pass that tries to *refute* any load-bearing claim.
   **Testimony is gathered here, not summoned in writing.** Run an *evidence preflight* and build a
   **quote bank** — traceable voices, each with its source and date — *before* drafting. **"Nobody
   speaks" (§2.3) is a research failure, not a writing failure:** you cannot quote testimony you never
   gathered, and if the notes come back dry the remedy is more research, not more prose.

   **★★ RESEARCH RUNS IN TWO PASSES — and the first one asks what the STORY NEEDS, not what you HAVE.**

   **PASS 1 — NEED, and an acquisition request.** Survey the corpus of knowledge that **exists in the
   world** for this subject — owned files, purchasable works, and the free web record — not merely what
   sits on disk. Determine what the story needs to be told at full depth, era by era. Then **tell the
   author what to go get**: a ranked request naming what each source would unlock and what stays thin
   without it. State how **web and book knowledge interweave** — they are complementary, never
   substitutes; a web record can carry an era the books skip, a book can settle what the web only
   asserts. Run this **early**, before deep extraction, so nothing is done twice. **The buy-list is a deliverable of the research, not a cost-saving afterthought** — but it follows density × spend (RESEARCH-COST-POLICY.md): prefer free lawful paths first; every proposed purchase states exact title/edition, historical question unlocked, High/Medium/Low value band, cheaper free/partial option, and warns against buying a whole book for ~three paragraphs; states PROCEED-QUALIFIED / PAUSE-BUY / EXHAUSTED-RECORD.

   **PASS 2 — COVER THE DEFICIT.** Once the author has supplied everything they can, run a **second**
   research pass — the web included — aimed specifically at what the acquired books still do not cover.
   The goal is maximum information, not confirmation that the buy-list was enough.

   **Why both passes exist:** *"what do we have?"* is answered by an inventory, and an inventory can be
   stale, mislabelled, or describe a file that extracted to nothing. *"What does the story need?"* is
   answered only by looking. In one real case a single stale inventory line — marking a 140,000-word
   chronicle "optional, covered by" a one-year snapshot — silently deleted ~354,000 words of owned
   narrative from an entire periodisation, and four sourcebooks declared "covered" had extracted to a few
   hundred words apiece because their OCR was never run. **Never declare a corpus complete. Declare what
   the story needs and what is still missing — and verify every extraction is non-empty before treating
   a source as covered.** This is the Effort Gate (§2.0) made operational.
2. **Architecture** — decide, and write down, before drafting: the **scope and spine** (the
   through-line); the **periodisation** (where chapter boundaries fall is a claim about cause);
   **one sentence stating each chapter's claim** (if you can't, it's two chapters); and a
   **continuity policy** (which source wins where accounts conflict).
3. **Prose** — write it in one voice (do **not** parallelise the writing; voice consistency across
   100,000+ words is a real quality dimension). Governed by 2.3.
4. **Figures** — the illustration programme, planned not scavenged. Governed by 2.4.
5. **Build & verify** — render to the delivery format through the shared `nb_build/` (never a per-volume
   script), embed figures with in-world captions, run `check_edition.py` (must exit 0), check the output
   with your own eyes at reading size, and run the honesty and voice checks. Deliver with versioning
   (prior finals to `<project>\Completed-versions\`, next to `Completed`; a rebuild replaces a final only with Jordan's yes). Nothing ships on the old per-volume scripts.

Keep three ledgers from day one: a **spine registry** (one Part per file, no heading reused), a
**punchline ledger** (each set-piece gets exactly one full delivery, in the chapter that owns it; a
clause everywhere else), and a **through-line ledger** (the recurring questions, indexed by every
prior appearance — no major event is complete until it names two prior instances of its own
question, by name).

### 2.3 — The Prose Standard (VOICE)
Two measured failures sink amateur histories; both are enforceable:

1. **Nobody speaks.** Great narrative history quotes a witness constantly — the benchmark corpus
   (Hastings, Yergin, Coll, Macintyre, Rodger) runs roughly **6 testimony quotations per 1,000
   words**; the failing books ran one every 2,000–2,800 words. With no testimony to descend to, prose
   can only operate at the abstract noun, and analysis reads as summary. **Someone other than the
   historian must speak, often.** *(Adapt the density to the subject: where a setting is figure-first,
   quotes may run lower — but the floor is "people speak," never zero.)*
2. **The thinking gets evicted into a device** — a callout box, a bolded thesis sentence, a
   section-ending aphorism, an *"It was not X, it was Y"* frame. Every failing book invented one and
   then stopped thinking in its actual sentences. **Dissolve the device back into the paragraph.**

**★★ PARAGRAPHS ARE CONTENT-CONSCIOUS, NEVER ENGINEERED (Jordan, 2026-08-19).** *"Write paragraphs to
be content-conscious; do not engineer content to fit an algorithm for paragraphs. The paragraph should say
what is needed and be as short (one sentence to make a point) or as long (40 sentences to give the full
accounting and context of a thought) as needed to tell the story."*

**A paragraph is a unit of thought, not a unit of length.** One sentence is correct when one sentence
lands the point. Forty sentences are correct when a thought needs its full accounting and context. Any
measured mean — ours has run 200–221 words — is a *description of what happened*, never a target to hit.
The failure this bans has two faces: the machine regularity a reviewer caught in a parallel build, where
*every paragraph felt the same size* even after the prose improved; and its mirror, padding or trimming a
paragraph to move a number. **Never lengthen or shorten a paragraph to satisfy a distribution.**

Plus: **dynamic range** (vary sentence and paragraph length so the reader feels which moments matter;
uniform length flattens everything), and **demonstrate significance, don't assert it** (text with
causal connectives and a verdict but no working is the most common failure — show the mechanism, then
the verdict). Target register: **concrete over abstract** — name things rather than gesture at
categories.

**Write gates, not wishes.** The single most useful discovery: in a book audited against its own style
guide, *prohibitions* ran 90–100% compliance and *aspirations* under 10%. Bans get obeyed; hopes get
ignored. State every rule as something checkable — a banned phrase list, a per-1,000-word floor — and a
rule that the good prose fails while the bad prose passes is broken and must be refixed.

### 2.4 - The Figure Standard

**Harvest-first hybrid (2026-08-22 fork).** Prefer harvested real art. Propose generate/construct
only when no harvested item will be adequate. **Explicit Jordan approval required** before any
generate/construct. No silent generate path. No image-count quota.

Four dispositions (see `FIGURE-HARVEST.md`):

1. **HARVESTED** - real plates, maps, heraldry, portraits, document pages, scene art from owned/licensed sources. Default.
2. **HARVEST-PLUS-EDIT** - existing image prepared for the page (crop, brand-mark strip, legible re-set of authentic wording, title over real image). Content remains somebody's real work.
3. **PROPOSE-GENERATE-WITH-APPROVAL** - no harvested item adequate; prose cannot efficiently carry the relationship. Write the proposal (figure ID, historical job, why harvest failed). **Wait for Jordan.** Do not generate while waiting.
4. **NONE-WITH-NEGATIVE-FINDING** - searched; nothing serves; passage carries itself in prose; search recorded.

**Why harvest still dominates.** A parallel build shipped 453 interior figures of which **306 (67.5%) were
constructed**, against a written playbook that already said harvest first - and then wrapped the
violation in provenance ledgers. Controls proved wrong strategy was executed consistently. Constructed
plates are the *easy* path; real-art discovery is the work that mattered. The hybrid restores an
approval gate so "last resort" cannot mean "silent default."

**Consequences.** Never allocate a figure count per chapter. Never run a generator because a chapter
looks sparse. Record honest negative findings. A technically valid figure can still fail the
reader-experience gate.

- **The count is an output, never a target.** Roughly one figure per five or six pages is a *healthy result* where material earns it, not a quota.
- **Track provenance** for every image in a figures ledger - source, page, disposition, approval line if construct.
- **Maps are the spine of a political history.** Heraldry is the reader's decoder ring.
- **Captions identify, date, source, and contest - they never restate the prose.**
- **Every volume ships a titled cover** (1.5).
- **Placement is anchored, not computed (2026-11-21).** Each placed figure has a `::: figure FIG-ID` anchor at the paragraph it serves and a FIGURE-REGISTER row. No placement by paragraph count, no `%` cycling, and no reuse without a `reuse_reason`.
- **Layout class per figure:** `plate-full` / `wide` / `float` / `pair` / `card`, with a `focus` value so faces are never cropped.
- **Two-layer captions.** The page carries an in-universe plate caption (plate number, what, when, why it matters, in the archive's voice). Real provenance and rights live only in the sealed plate list after the seal. Alt text is a real description; `alt="figure"` fails the build.
- **Resolution:** at least 300 dpi times the printed width for the PDF, and 1,600 px on the long edge for the EPUB.
- **Sourcing ladder** (record it as `ladder_rung`): owned scans → official site and press-kit art → Wikimedia → wiki/fandom only as a pointer to the original.
- **Exhibits** (VOICE A5a) are documents, not figures. They live in `EXHIBIT-REGISTER.csv`, are `[E]`-sourced, and are typeset by the builder.
- **The edition is designed (2026-11-21).** Each project has an approved `DESIGN-BRIEF.md` (an in-universe document type issued by the narrator's institution). The edition is built only through the shared `nb_build/` and released only after `check_edition.py` exits 0 and the previews were inspected. See SKILL Phase 6.5 and `builder-spec.md`.
### 2.5 — The Honesty Standard
- **Evidence markers on every research note:** `[E]` established (a source says it, quoted/cited) ·
  `[P]` probable (inference or secondary reading) · `[U]` unverified · `[C]` contested (record all
  versions and their dates). **A `[P]` may never become a flat assertion** — hedge it in one or two
  words early in the sentence, or cut it.
- **Never invent** a name, date, number, or quotation. If the corpus lacks it, it doesn't go in.
- **Trace famous quotations to a primary source** — the most-quoted line in any field is often a
  splice or a misattribution.
- **Divide the famous number by the population** — most durable exaggerations die on a per-capita
  check.
- **Re-verify any sentence that ends a paragraph or runs as a tricolon** *after* writing it — cadence
  bends facts, and a rhythm that needs a hard third beat will invent one.
- **Adjudicate contested points in the open** — name the conflict and the firmer evidence; never
  silently pick a version.

### 2.6 — The In-Universe Conceit (mechanics)
- **The narrator** writes from the present front of the timeline, so the whole archive is available
  without stepping outside the world.
- **Do:** cite the in-universe works the setting itself contains, by author, date, and interest;
  reframe modern compilations by descriptive name; keep the setting's own calendar and dates.
- **Never (the leak list):** name a publisher or product form; give a real-world edition or printing;
  name the games, the wiki, the fandom, or "canon"; or use medium-meta words (*in-universe, the
  setting, retcon, the audience, screen time*). Keep a per-project **crosswalk** mapping each real
  source to its in-universe framing.
- **Enforce it with a leak grep** over the finished manuscript (research files keep the real
  citations and are exempt). Zero hits before any build.

**★★ THE TWO SEALED LAYERS — the rule that makes the conceit survivable (Jordan's ruling, 2026-08-17).**
The in-universe conceit collapses whenever honesty and immersion are made to compete. They must not
compete. Write in **two sealed layers**:

1. **The historical body — hermetically in-universe.** As above. The in-universe attributions (the named
   scribes, chroniclers and document-makers of the world) stay and carry the citation weight here.
2. **The editorial apparatus — openly real, sealed off from the history.** Every volume's historical body
   ends with a literal line — **`END OF HISTORICAL RECORD`** — after which the real world is named
   plainly: actual titles, authors, editions and dates; which real work each in-universe document
   corresponds to; canon conflicts and how they were adjudicated; sources sought and not found; and
   **sources reviewed and deliberately rejected, with the reason.** Record negative findings — *a book
   being on the shelf is not evidence it belongs in the argument.*

**Why:** one project tried to fix source-honesty by putting real titles into the prose, and lost the
conceit doing it. The seal gets both — **the body never breaks immersion; the apparatus never hides the
evidence.** A reader who wants to audit every claim can; a reader who wants the story never sees the
machinery. **Corollary:** prose already written in-universe is *correct*; move real-title citations DOWN
into the apparatus, never up into the body.

---

## PART 3 - PROJECT ADAPTER (fill from PROJECT-BRIEF)

*Do not inherit a narrator, periodisation, through-lines, figure spine, or leak list from 40k, Halo,
BattleTech, or any other franchise example.* Those belong in `examples/` (see `examples/halo.md` for
the Halo scaffold formerly stored here). For the live project, complete this part from
`PROJECT-BRIEF.md` after Phase 0 / Phase 1 of the skill.

### 3.1 - In-universe narrator (this project only)

- Name / office / institution:
- Writing date and archive access:
- Interests, biases, blind spots:
- Evidence kinds available in-world:
- Why this frame is credible for *this* universe:

### 3.2 - Periodisation / volume map

List volumes or major movements earned by historical transformation (not by symmetry). Each needs
opening state, closing state, and governing question.

### 3.3 - Through-lines

Recurring questions the reader must be able to track by name across chapters/volumes.

### 3.4 - Figure programme spine

Maps, heraldry, portraits, documents - harvest dispositions per `FIGURE-HARVEST.md`. Any proposed
construct lists figure ID + approval status.

### 3.5 - Leak list (never in the prose)

Project-specific out-of-universe terms (publishers, product forms, wikis, medium-meta). Crosswalk
real sources to in-universe framings in the apparatus after `END OF HISTORICAL RECORD`.

---
*This playbook is the portable form of the standard. The living, enforced versions of the prose and
figure rules live in this fork, the Grok Narrative Builder master copy (Jordan, 2026-11-21): its
`VOICE.md`, `Grok Narrative Builder Skill\SKILL.md`, templates, and tools. Narrative Histories is a
read-only reference and never overrides the fork. This file is the paste-anywhere distillation for a
new project on a new tool.*

---

## §2.2a — THE WIKI-CITATION TRAP

**See also fork doc POINTER-RESOLUTION.md and pointer_audit.py (2026-08-22).** Inheritance/register audits must follow pointers and fail unresolved wiki-as-[E]. (added 2026-08-19, learned the hard way)

**A wiki article title is not a source. It is a pointer to one.**

Pass-2 research will lean on community wikis — sarna.net for BattleTech, Halopedia for Halo, Lexicanum
for 40k. That is legitimate: they are well-cited and they cover material the primary books bury. **The
trap is in how the citation gets recorded.**

A research note that says:

> **[E]** — *Outer Reaches Rebellion* (https://www.example-wiki.net/wiki/Outer_Reaches_Rebellion)

looks sourced. It is not. It names the **article**, and the article's own reference section names the
**book** — in the real case that produced this rule, *The Periphery*, 1st Edition, pp. 13–15. Because
the note recorded the pointer and not the book, the project's gap analysis found no gap, the buy-list
never listed the book, and a full chapter was drafted with its entire campaign spine — a named
commander, a named president, a named atrocity and a casualty figure — resting on a source nobody knew
was missing. Eighteen citations, all of them to a pointer.

**THE RULE. For every wiki citation in a Pass-2 note, open the article's own reference section, resolve
it to the underlying sourcebook and page range, and record THAT. Then put the sourcebook on the buy
list if it is not owned.** The note should read *"[E] — The Periphery, 1st ed., pp. 13–15, via
[wiki article]"*, never the article alone.

**Why the existing audits miss it.** The Inheritance Audit's C3 check tests label-vs-artifact on *our
own* artifacts — does the file this label claims exist actually exist, and does it contain what the
label says? It has no opinion about the provenance of borrowed text. This is the same "what's on disk"
error wearing a new coat, and it needs its own check:

**C6 — PROVENANCE RESOLUTION.** For every `[E]` citation in a research note, is the cited thing a
*publication* (title + edition + page) or a *pointer* (URL, wiki title, "the consolidated record")?
Every pointer is an open gap until resolved. Count them and report the count; do not report research
as complete while any remain.

**A footnote worth keeping, because it cuts both ways.** When the real book finally arrived, it
*confirmed* the wiki's substance — every figure matched — and *corrected* the wiki's spelling of the
commander's name, which the wiki had mangled in its own scan. The lesson is not that wikis are
unreliable. It is that **an unresolved pointer hides both the confirmation and the correction**, and
you cannot know which you are missing until you resolve it.
