# Design Brief: [Project] / [Volume]

**Status:** DRAFT / PROOF SHOWN / APPROVED · **Jordan approval date:** · **Brief version:**

Design lives in the frame, never in the argument. The chapter body stays continuous prose under VOICE A5. Its only box is a sourced in-universe exhibit (A5a).

## 1. Document type
- **Frame** (from `templates/frames/`): intelligence dossier / archive monograph / case record / imperial codex / diplomatic record / field almanac / adapted:
- **Why it fits this narrator** (from PROJECT-BRIEF historian):
- **Frames rejected and why:**

## 2. Issuing identity (in-universe)
- **Issuing body / office:**
- **Archive series or collection:**
- **Reference scheme:** (e.g. `UC-HIST/0105-HF`, `ISA-ARC/3151-VIII`). Volume refs:
- **Handling / classification line:** (decorative only; a redaction bar may mark only a real `[U]` gap). **BattleTech: none.**
- **In-world issue date:**
- **Compiler line** (as on the issuing page):

## 3. Palette tokens (`design/tokens.css`)
| Token | Hex | Use |
|---|---|---|
| `--primary` | | cover field, rules, table heads |
| `--paper` | | page ground (PDF only) |
| `--ink` | | body text |
| `--accent` | | kickers, plate numbers, page numbers |
| `--alert` | | stamps, handling line |
| `--muted` | | captions, running heads |
| `--rule` | | hairlines |

EPUB check: does the design still read on white, sepia, and night themes with no background fills? Y/N

## 4. Type roles (OFL fonts only, vendored in `nb_build/fonts/`)
| Role | Font | Weights | Used for |
|---|---|---|---|
| Display | | | cover title, chapter titles |
| Body | | | prose (must survive a reader override to Georgia) |
| Label | | | kickers, captions, running heads, annex labels |
| Data | | | refs, dates, page numbers |

## 5. Furniture
- **Running head** (PDF): left `[ref]` · right `[chapter or office]` · footer `[handling line]` · `Page N`
- **Chapter opener:** era kicker format (`III · 3151`) · title · epigraph (only `[E]` from the quote bank: Y/N) · dateline
- **Stamp wording** (cover and issuing page only):
- **Plate numbering:** `Plate N.` / `Fig. N` / other:
- **Seal line:** `END OF HISTORICAL RECORD` (unchanged)

## 6. Front matter manifest (tick)
- [ ] Cover (titled, portrait, 1600×2400, thumbnail-checked, not an interior plate) · **Locked cover?** Y/N, ID: ____ (a locked cover is used as-is)
- [ ] Issuing page
- [ ] Archivist's note (in-universe: compiler, archive, limits)
- [ ] Contents (PDF page numbers; EPUB nav)
- [ ] Era strip / era map (a drawn map needs figure approval: FIG-ID ___)

## 7. Annex manifest (in-universe, before the seal)
- [ ] A Chronology (`CHRONOLOGY.csv`) · [ ] B Dramatis personae (`PERSONAE.csv`, harvested portraits only)
- [ ] C Glossary (`GLOSSARY.csv`, terms already explained in the prose) · [ ] D Maps / order of battle (FIG-IDs)
- [ ] E Note on conflicting accounts (from CONFLICT-REGISTER)
- **Annexes deliberately omitted and why:**

## 8. Sealed apparatus manifest (after the seal)
- [ ] Sources / crosswalk · [ ] Conflict rulings · [ ] Gaps · [ ] Plate list with provenance and rights · [ ] Release and version notes

## 9. Figure classes in use
`plate-full` / `wide` / `float` / `pair` / `card`. Note any class not used:
Caption voice sample (one in-universe plate caption):

## 9a. Exhibits (VOICE A5a: sourced in-universe documents only)
- **Exhibit tag style:** `Exhibit N` / `Document N` / other:
- **Typical document types in this history:** (treaty, signal, minute, order, broadcast, letter, ledger)
- **Max per chapter:** 2 (default) / other, with reason:
- **Register:** `EXHIBIT-REGISTER.csv`, every row `[E]` with a locator
- Out-of-world sidebars, reader's notes, definition boxes, and analysis boxes are **not** allowed in the body.

## 10. Editions
- **PDF archive edition:** trim Letter / 6×9 · chapter break page / right · margins · engine (per `builder-spec.md`). **BattleTech: Letter, plain page breaks, dense pagination.**
- **EPUB field edition:** mobile first · embedded fonts Y/N · features dropped vs PDF:

## 11. Proof and approval
- Proof files (cover, issuing page, opener spread with plate, cover at ~150 px thumbnail):
- Jordan feedback:
- **Approved by Jordan on:**
