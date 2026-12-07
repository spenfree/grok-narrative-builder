# Builder Spec: `nb_build`, `print.css` / `epub.css`, `check_edition.py`

**For:** Codex (via AI-Hub) · **Owner of rules:** Grok Narrative Builder skill v1.3 · **Status:** approved direction (Jordan, 2026-11-21). Implementation by Codex. First test rebuild: Blade Runner, to a candidates folder only, and only on Jordan's go-ahead
**Location (when approved):** fork root `<PROJECT_ROOT>\Grok Narrative Builder\`, in `nb_build\` and `check_edition.py`.
**Nothing ships until this exists (Jordan, 2026-11-21).** No volume is delivered on the old per-volume scripts in the meantime.
**Do not** modify existing project folders, released files, or the read-only `Narrative Histories` folder. Test only against copies, writing output to `<project>\candidates\<date>\`.

## 0. Goals and non-goals
- **Goal:** one shared, deterministic builder that turns a sealed manuscript, the registers, and a DESIGN-BRIEF into a designed PDF "archive edition" and an EPUB "field edition." A checker then fails bad editions.
- **Non-goals:** writing, rewriting, expanding, or templating prose. Generating images. Choosing figures. The builder may **never** add a sentence that is not in the manuscript or registers.
- **Replaces:** the per-volume `_build_vol_*.py` scripts and the ad-hoc fixers. Leave the old scripts untouched; they are historical record.

## 1. Inputs (project layout)
```
<project>/
  PROJECT-BRIEF.md
  DESIGN-BRIEF.md                 # status must be APPROVED for a full build (--proof allowed before)
  design/tokens.css               # palette + font-role variables (see §4.1)
  design/cover.jpg                # 1600x2400 portrait, title composed
  ms/<volume>.md                  # sealed manuscript
  registers/FIGURE-REGISTER.csv
  registers/PERSONAE.csv
  registers/GLOSSARY.csv
  registers/CHRONOLOGY.csv
  CONFLICT-REGISTER.md
  figures/harvest/FIG-*.{jpg,png}
  check_edition.overrides         # optional, see §6.4
```
Projects whose files sit elsewhere pass paths via `nb_build.toml` in the project root:
```toml
[project]
manuscript = "ms/Vol-VIII-The-ilClan-Claim.md"
figures_dir = "volumes/Vol-VIII-The-ilClan-Claim/figures/harvest"
registers_dir = "registers"
out_dir = "candidates/{date}"
title = "A History of the Inner Sphere"
volume = "Volume VIII — The ilClan Claim"
ref = "ISA-ARC/3151-VIII"
trim = "letter"       # or "6x9"; BattleTech default is letter
chapter_break = "page" # or "right"; BattleTech default is page (no forced recto)
frame = "archive-monograph"
stamps = false        # BattleTech: no classification stamps
handling_line = false # BattleTech: no handling line
cover_locked = false  # true = use design/cover.jpg byte-for-byte (see 1.0)
engine = "weasyprint" # or "chromium"
annexes = ["chronology","personae","glossary","conflicts"]
```

### 1.0 Locked covers and project defaults
- **Locked covers.** When `cover_locked = true` (with `cover_lock_note`, e.g. `"Vol I COV-02 Mackie, locked by Jordan"`), the builder copies `design/cover.jpg` byte-for-byte: no resize, crop, re-title, colour change, or regeneration, and `--proof` never proposes a replacement. The PDF cover page scales it to fit without cropping. P3 reports the locked cover's real size as `EXC (locked cover)` instead of failing it. BattleTech Vol I (COV-02 Mackie) is locked.
- **BattleTech defaults:** `trim = "letter"`, `chapter_break = "page"`, `frame = "archive-monograph"`, `stamps = false`, `handling_line = false`, and Jordan's dense pagination (tight margins and leading within §4.2's ranges, no decorative white space). No dossier furniture (classification stamps, handling lines, redaction styling) is emitted when `stamps` and `handling_line` are false.

### 1.1 Manuscript grammar (markdown subset)
- `# Chapter N — Title` starts a chapter (the existing convention). An optional next line `kicker: III · 3151` sets the era kicker, and `dateline: ...` sets the dateline.
- `## Heading` is a section heading inside a chapter.
- Paragraphs are separated by blank lines. Inline formatting: `*em*` and `**strong**` only.
- `::: figure FIG-012` (one line) places a figure here. Its data comes from the register row.
- `::: epigraph Q-031` is an epigraph from the quote bank. The text and attribution come from `QUOTE-BANK.md` or the quote register, and the row must be `[E]`.
- `::: exhibit EXH-03` places an in-universe exhibit box (allowed by VOICE A5a, 2026-11-21). The text comes **only** from `EXHIBIT-REGISTER.csv`; the manuscript never holds exhibit text inline. The build fails if the row is missing, the `evidence_state` is not `[E]`, the `source_locator` is empty, or a chapter has more than `max_exhibits_per_chapter` (toml, default 2).
- The literal line `END OF HISTORICAL RECORD` is the seal. Everything after it is sealed apparatus.
- Anything else that looks like a directive (`:::` or an unknown key) is a **build error**, never silently passed through as text.
- Bullets, numbered lists, and tables before the seal produce a **build error** (VOICE A5). After the seal they are allowed.

### 1.2 Register schemas (CSV, UTF-8, header row required)
- `FIGURE-REGISTER.csv`: keeps the existing columns `figure_id, proposed_placement, historical_job, subject, date_or_era, asset_or_source, creator_or_provenance, rights_or_access_note, disposition, caption, alt_text, spoiler_check, jordan_approval, final_status` and **adds** `plate_no, layout_class, focus, anchor, caption_inworld, provenance_sealed, ladder_rung, reuse_reason, file`.
  - `layout_class` ∈ `plate-full|wide|float|pair|card`. `pair` rows share a `pair_group` value in the `anchor` column, as `FIG-012+FIG-013`.
  - `focus` is a CSS object-position (default `center 30%`).
  - `final_status` ∈ `placed|unused|rejected`.
  - `disposition = propose-generate-with-approval` requires a non-empty `jordan_approval`, or the build fails.
- `PERSONAE.csv`: `id, name, role_at_close, significance, portrait_fig, first_chapter, evidence_state`
- `GLOSSARY.csv`: `term, definition_inworld, first_defined_in_chapter, evidence_state`
- `CHRONOLOGY.csv`: `sort_key, date_inworld, event, consequence, chapter, evidence_state`
- `EXHIBIT-REGISTER.csv`: `exh_id, exhibit_no, title_inworld, document_type, date_inworld, text, omissions_marked, source_locator, source_id, evidence_state, chapter, anchor, provenance_sealed, notes`
- `CONFLICT-REGISTER.md`: annex E pulls the rows under a heading `## Rulings`, in the form `### <question>` followed by a paragraph that holds the in-world ruling text. Rows tagged `[sealed-only]` go only to the apparatus.
- Rows with `evidence_state` of `[U]` are excluded from annexes unless the row text itself states the uncertainty.

## 2. Pipeline (`python -m nb_build <project> [--proof] [--pdf] [--epub]`)
1. **Load and validate.** Read the toml and DESIGN-BRIEF status. Parse the manuscript and validate the registers (schemas, IDs unique, anchors ↔ rows, files exist, approval for generated rows). Any error stops the build with a non-zero exit and a list of problems.
2. **Assemble semantic HTML** (one document; structure in §3).
3. **Images.** Copy placed figures to `out/img/`. Downscale an EPUB copy to 1,600 px on the long edge. Keep the full-resolution copy for the PDF. Never modify the source files.
4. **PDF.** Render the HTML with `print.css` through the configured engine:
   - **WeasyPrint ≥ 62 (default):** supports `@page` margin boxes, `string-set`, `target-counter`, and named pages.
   - **Chromium (Playwright) fallback:** needs Chrome ≥ 131 for margin boxes, with `print_background=True` and `prefer_css_page_size=True`.
5. **EPUB 3.** Split the HTML per chapter or annex into XHTML and attach `epub.css`. Embed fonts. Build the nav document from the headings. Set the cover image (`design/cover.jpg`) and metadata (title, volume, language `en`, author = the in-world compiler from DESIGN-BRIEF, identifier `nb-<project>-<volume>-<date>`).
6. **Write** `out/<Name>.pdf`, `out/<Name>.epub`, `out/book.html`, and `out/build-manifest.json` (input file hashes, register row counts, figure list, engine and version, timestamp).
7. **Never copy to Completed.** Delivery is a separate step governed by the `narrative-completed-delivery` skill.

`--proof` builds only the cover, issuing page, contents, the first chapter opener plus its first figure, and one annex page. It also writes `proof/cover_thumb_150.png`, for DESIGN-BRIEF approval.

## 3. HTML structure (classes are the contract between the builder and the CSS)
```html
<section class="cover"><img src="img/cover.jpg" alt="…"></section>
<section class="issuing"> <div class="issuing-body">…</div> <div class="ref issuing-ref">ISA-ARC/3151-VIII</div>
  <div class="handling">…</div> <div class="issue-date">…</div> </section>
<section class="note archivist">…</section>                      <!-- from ms front matter -->
<nav class="toc"><ol><li><a href="#ch-01">…</a></li>…</ol></nav>
<section class="chapter" id="ch-01">
  <header class="opener"><div class="kicker">III · 3151</div><h1 class="chapter-title">…</h1>
    <blockquote class="epigraph"><p>…</p><cite>…</cite></blockquote><div class="dateline">…</div></header>
  <p>…</p>
  <figure class="fig wide" id="FIG-012" style="--focus:center 22%">
    <img src="img/FIG-012.jpg" alt="…"><figcaption><b class="plate">Plate 12.</b> …</figcaption></figure>
  <aside class="exhibit" id="EXH-03" data-exh="EXH-03"><div class="exh-tag">Exhibit 3</div>
    <div class="exh-title">Signal, Wolf watch command, 3151</div><div class="exh-body"><p>…</p></div></aside>
  <div class="fig-pair"><figure class="fig pair">…</figure><figure class="fig pair">…</figure></div>
</section>
<section class="annex" id="annex-a"><h1 class="annex-title"><span class="annex-letter">Annex A</span>Chronology</h1>
  <ol class="timeline"><li class="tl-row"><span class="tl-date">…</span><span class="tl-event">…</span><span class="tl-cons">…</span></li></ol></section>
<section class="annex" id="annex-b"><div class="who-grid"><article class="card"><img …><h4>…</h4><div class="role">…</div><p>…</p></article></div></section>
<section class="annex" id="annex-c"><dl class="gloss"><dt>…</dt><dd>…</dd></dl></section>
<section class="annex" id="annex-e">…conflict notes…</section>
<p class="seal">END OF HISTORICAL RECORD</p>
<section class="apparatus">…sources… <table class="plate-list">…plate_no, subject, provenance_sealed, rights…</table> <table class="exhibit-list">…exhibit_no, title_inworld, provenance_sealed…</table></section>
```

## 4. Stylesheets
### 4.1 `design/tokens.css` (per project)
```css
:root{ --primary:#101826; --paper:#f4eee3; --ink:#1c1915; --accent:#b08a3e; --alert:#8a2a2a;
  --muted:#5e584e; --rule:#c9bda8;
  --f-display:"Cinzel",serif; --f-body:"Crimson Pro",Georgia,serif;
  --f-label:"IBM Plex Sans Condensed",sans-serif; --f-data:"IBM Plex Mono",monospace; }
```
Fonts are `@font-face` declarations in `nb_build/fonts/fonts.css` with **relative** URLs. Vendor only OFL fonts and include each licence file.

### 4.2 `nb_build/css/print.css` (PDF archive edition), required behaviors
- `@page` sizes: `letter` = 8.5×11in, `6x9` = 6×9in, with mirrored margins (`@page :left/:right`) for 6×9.
- Margin boxes: top-left `string(ref)`, top-right `string(chapter)`, bottom-outside `counter(page)`, bottom-inside handling line (omitted when `handling_line = false`). Named pages `cover`, `issuing`, and `opener` suppress the heads, and `plate` suppresses everything.
- `.issuing-ref{string-set:ref content()}` and `.chapter-title{string-set:chapter content()}`.
- `.chapter{break-before:right}` when `chapter_break = "right"`, and `page` when `chapter_break = "page"` (the default for Letter and for BattleTech). `.opener` uses the `opener` page.
- TOC: `.toc a::after{content:leader('.') target-counter(attr(href),page)}`.
- Body: `--f-body`, 10–11pt, line-height 1.4, `hyphens:auto`, `orphans:3; widows:3`.
- Figures: `.fig img{width:100%;object-fit:cover;object-position:var(--focus)}`. `wide` is a fixed-height crop (≈2.4in Letter, ≈1.8in 6×9). `float` is a right float at ≈2.15in. `plate-full` uses the `plate` page and `break-before:page`. `.fig-pair` is flex with a gap of .14in. `figure, .card, .tl-row{break-inside:avoid}`. Headings use `break-after:avoid`.
- Do **not** set `break-inside:avoid` on a whole timeline or glossary. Set it on rows only (this avoids half-empty pages).
- Exhibits: `.exhibit{border-top:1.5px solid var(--primary);border-bottom:1px solid var(--rule);background:color-mix(in srgb,var(--paper) 85%,var(--accent) 15%);padding:.09in .14in;margin:.14in 0;break-inside:avoid;font-family:var(--f-body);font-size:.92em}`, `.exh-tag{font:600 7pt var(--f-label);letter-spacing:.2em;text-transform:uppercase;color:var(--alert)}`, `.exh-title{font:600 8.5pt var(--f-label);color:var(--primary);margin-bottom:4px}`. For a WeasyPrint version without color-mix, precompute the fill.
- Annex styling follows the dossier: dot-rail timeline, 3-up `who-grid` cards, two-column `dl.gloss` grid.
- The palette and fonts come only from tokens. No hex values in print.css except fallbacks.

### 4.3 `nb_build/css/epub.css` (EPUB field edition), required behaviors
- No `@page`, no margin boxes, no absolute positioning, no `transform`, no `float` (floats and pairs become full-width stacked figures).
- No large background fills (they fight night and sepia modes). Use rules and borders: annex and card blocks get `border-left:3px solid var(--accent)`, with CSS variables resolved to literal values at build time, because some readers ignore `var()`.
- `.who-grid{display:block}`, so cards stack.
- Exhibits: no fill. Use `border-top:2px solid; border-bottom:1px solid; padding:.5em 0; margin:1em 0`, with the tag and title as small caps text, so the box still reads in night mode.
- `img{max-width:100%;height:auto}`. Captions sit in the same `figure`.
- Font stack falls back to Georgia/serif, and the layout must read correctly with publisher fonts off.
- Paragraphs are never split across XHTML files (Kindle mid-sentence blank issue). Split only at chapter or annex boundaries.

## 5. Determinism and safety
- The same inputs produce the same HTML byte-for-byte (sorted registers, no timestamps in the HTML).
- The builder only reads inputs and writes inside `out_dir`. It never writes to `ms/`, `registers/`, `figures/`, or any `Completed` folder.
- Every build error message names the file, the line or row, and the rule.

## 6. `check_edition.py` (fork root)
`python check_edition.py <project> --pdf <file> --epub <file> [--html out/book.html] [--report out/check/]`
Exit codes: `0` = all gates pass · `1` = at least one gate failure · `2` = usage or input error.
It writes `report.md` and `report.json` plus page previews to `--report`.

### 6.1 Page previews (always produced; for the human look, not a gate)
- A contact sheet of every PDF page at 40 dpi (PNG grid, 6 per row).
- Sample pages at 110 dpi: the cover, issuing page, first opener, first `plate-full`, first annex page, the seal page, and the last page.
- The EPUB cover at 150 px and 1600 px.

### 6.2 Gates (each a failure unless overridden)
| ID | Gate | Method |
|---|---|---|
| L1 | Blank page | Page with no text and no image area over 2%, except a deliberate verso blank in 6×9 before a `break-before:right` |
| L2 | Stranded heading | A heading's bounding box in the bottom 12% of a page with no body text after it on that page (PyMuPDF text blocks + font-size heuristics from the HTML heading list) |
| L3 | Caption split | `figcaption` text on a different page from its image |
| L4 | Underfull page | Below 40% filled, outside chapter ends, annex ends, or plate pages |
| F1 | Figure parity | Placed register rows = images embedded in the PDF = `<img>` in the EPUB (excluding the cover) |
| F2 | Duplicate image | Same perceptual hash (pHash distance ≤ 4) appears twice without `reuse_reason` |
| F3 | Alt text | Missing, empty, `figure`, `image`, or the filename |
| F4 | Caption | Missing `caption_inworld` for a placed figure |
| F5 | Resolution | Effective PDF dpi below 300 × printed width (warn 200–299, fail below 200) |
| T1 | Repeated sentence | Any body sentence of 40+ characters (normalized whitespace and quotes) appearing **3+ times** before the seal fails. 2 times is a warning |
| T2 | Markdown leak | `^#{1,6} `, `**`, `__`, `^---$`, `:::` in the rendered text |
| T3 | Locator leak | `.html#`, `LinkTarget`, `split_\d`, `[E]`, `[P]`, `[C]`, `[U]`, `[E-note]`, `C:\`, `D:\`, `http` before the seal |
| T4 | REFLEAK | Reuse the `REFLEAK` list from `voice_lint.py` (import it; do not copy it) on body, captions, and annexes |
| T5 | Body formatting | Lists or tables before the seal (from the HTML) |
| T6 | Non-exhibit body box | Before the seal, any `aside`, `.sidebar`, `.note`, `.callout`, `.box`, bordered or filled `div`, or markdown blockquote beginning with a bold label (`> **…**`) that is not `aside.exhibit` with a valid `data-exh` fails. The VOICE A5a exception covers sourced in-universe exhibits only |
| T7 | Exhibit sourcing | Each `aside.exhibit` maps to an EXHIBIT-REGISTER row with `[E]` and a non-empty locator. Its rendered text equals the register `text` (whitespace-normalized). More than `max_exhibits_per_chapter` in a chapter fails |
| P1 | Fonts | `pdffonts` (or PyMuPDF) shows every font embedded |
| P2 | EPUB validity | `epubcheck` has 0 errors (needs Java and epubcheck ≥ 5; if missing, exit 2 with install instructions, never skip silently) |
| P3 | Cover | EPUB cover exists, is portrait, ≥ 1600×2400 |
| P4 | Parity | Chapter titles and order are identical across PDF outline/text, EPUB nav, and HTML |
| P5 | TOC | Every TOC entry has a page number (PDF) and a resolving href (EPUB) |
| P6 | Seal | Exactly one `END OF HISTORICAL RECORD`, after all chapters and annexes |

### 6.3 Report
`report.md` lists each gate with PASS/WARN/FAIL/EXC, counts, the first 20 offending items (page number, text snippet ≤ 120 chars, figure ID), and the preview paths. It ends with the literal lines `Previews must be inspected by a person before delivery.` and `A clean check is not a design review or a completeness claim.`

### 6.4 Overrides
`check_edition.overrides` holds one line per exception: `GATE_ID  scope  approved_by=Jordan  YYYY-MM-DD  reason` (scope = page number, FIG-ID, sentence hash, or `*`). **Only Jordan approves overrides:** a line without `approved_by=Jordan` and a date is an input error (exit 2). An overridden gate prints `EXC` with the approver, date, and reason in every run. **T1, T3, and T4 allow no whole-book override:** scope `*`, a chapter range, or a pattern is an input error for them; each override names one page or one sentence hash.

### 6.5 Regression fixtures (required with the implementation)
- Run the checker read-only against **copies** of the current Completed PDFs and EPUBs for BattleTech Vol VIII and Blade Runner. Expected: it fails on T1 (repeated sentences), F3/F4 (Vol VIII captions and alt), L1 (Vol VIII p.1 blank), and T3 (Blade Runner locators). Save the reports as fixtures.
- Run it against the design reference in the fork, `reference\design\UC_Briefing_Hathaway.pdf` (HTML source: `reference\design\src\briefing.html`, images in `reference\design\images\`), as a design reference (it is expected to fail P5 because it has no TOC, and T4 for real-world names; record which gates fire).
- A synthetic mini-project (2 chapters, 3 figures including a pair, 1 valid exhibit, all annexes). Also two negative fixtures: one with a `> **Note:**` callout (must fail T6), and one with an exhibit whose text differs from its register row (must fail T7). The mini-project itself must build and pass 0 failures in both engines.

## 7. Dependencies
Python 3.11+, `ebooklib`, `Pillow`, `PyMuPDF`, `imagehash`, `weasyprint>=62` (default) and/or `playwright` (Chromium), Java and `epubcheck` for P2. Pin the versions in `nb_build/requirements.txt`.

**AI-Hub tasks run with the network off.** Either a person pre-installs everything below on Deskzilla4 before the Codex task starts, or the task is explicitly flagged `network: on` for the install step only. Exact list:
- pip (into the fork's `.venv`): `weasyprint>=62`, `PyMuPDF`, `ebooklib`, `Pillow`, `imagehash`, `tomli` (only if Python < 3.11), `pytest`; optional `playwright` plus `python -m playwright install chromium` for the Chromium engine.
- WeasyPrint's native libraries on Windows: Pango/GTK3 runtime (via MSYS2 `mingw-w64-x86_64-pango`).
- Java 17+ runtime (e.g. Eclipse Temurin JRE 17) on `PATH`.
- `epubcheck` 5.x jar, unpacked to `nb_build\vendor\epubcheck\`.
- Fonts: the OFL files from `templates\frames\FRAMES.md` (at least Cinzel, Crimson Pro, IBM Plex Sans Condensed, IBM Plex Mono, Cormorant Garamond, EB Garamond, Source Sans 3, Source Code Pro) with licences, in `nb_build\fonts\`.
- Optional: `pdffonts` (poppler) for P1; PyMuPDF covers it if absent.
If anything is missing at run time, the tool exits 2 naming the missing piece; it never downloads silently.

## 8. Acceptance
1. The synthetic project builds both editions with `check_edition.py` exiting 0.
2. The first test rebuild is Blade Runner (Jordan, 2026-11-21), started only after items 1, 3, and 4 pass and Jordan gives the go-ahead. It lands in `projects\BladeRunner\candidates\<date>\` only, with nothing in Completed touched. **Before that build, the single writer (never a script) does a prose cleanup pass** that removes the repeated sentences and locator leaks; the cleaned manuscript must pass T1 and T3 with no override.
3. The fixture reports reproduce the known defects listed in §6.5.
4. A README in `nb_build\` documents the commands, the toml keys, and the manuscript grammar.
