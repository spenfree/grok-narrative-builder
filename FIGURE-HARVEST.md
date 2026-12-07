# FIGURE-HARVEST.md

**Policy (2026-08-22 hybrid).** Prefer harvested. Suggest generate/construct only when no harvested item will be adequate. **Explicit Jordan approval required** before any generate or construct. No silent generate path.

## Disposition ladder (use in FIGURE-REGISTER)

| Disposition | Meaning | Approval |
|---|---|---|
| `harvest` | Real plate/map/heraldry/portrait/document/scene from owned or licensed source | None beyond ordinary rights check |
| `harvest+edit` | Same real content; crop, brand-mark removal, legible re-set of authentic wording, title over real image | Ordinary rights/presentation check |
| `propose-generate-with-approval` | No harvested item will be adequate; prose alone cannot carry the relationship | **Jordan must approve the specific item before build** |
| `none-with-negative-finding` | Searched; nothing serves; passage carries itself in prose; search recorded | Document the negative finding |

## Forbidden silent paths

- Do not allocate a figure count per chapter.
- Do not run a generator because a chapter "looks sparse."
- Do not invent diagrams (genealogies, org charts, timelines, campaign schematics) without a written approval line naming the figure ID and the historical question it alone can clarify.
- Do not treat contact-sheet coverage or a clean build as figure-programme certification.

## Negative finding template

```
Searched: [works / archives / owned folders]
For: [passage / historical job]
Result: none adequate
Disposition: none-with-negative-finding
Date:
```
## Placement, captions, and tags (2026-11-21)

- **Tag every placement:** `::: figure FIG-ID` at the paragraph the figure serves. A register row marked `placed` with no anchor, or an anchor with no row, fails the build. No index-based placement and no cycling. A reuse needs a `reuse_reason`.
- **Register columns added:** `plate_no, layout_class (plate-full|wide|float|pair|card), focus, anchor, caption_inworld, provenance_sealed, ladder_rung (owned-scan|official|wikimedia|wiki-pointer-only), reuse_reason, file`. `final_status` is `placed|unused|rejected`.
- **Captions:** `caption_inworld` is printed under the plate in the archive's voice. It identifies, dates, and contests, and never restates the prose or names publishers, products, or wikis. `provenance_sealed` is printed only in the plate list after `END OF HISTORICAL RECORD`.
- **Alt text** describes the image. `figure`, `image`, the filename, or an empty alt fails `check_edition.py` (F3).
- **Resolution:** at least 300 dpi times the printed width (F5).
- **Typesetting is not constructing.** CSS layout of harvested art, or a text chronology rendered from a register, needs no approval. A newly drawn map, diagram, genealogy, pictorial timeline, or document facsimile is a construct and needs Jordan's per-item approval.
- **Exhibits are not figures.** Sourced in-universe documents go in `EXHIBIT-REGISTER.csv` (VOICE A5a).

## Preservation

Figure files that have shipped in a released edition are never overwritten or deleted. A changed plate gets a new file name. Released editions are kept as versions in `<project>\Completed-versions\`, next to `Completed` (see `narrative-completed-delivery`). A locked cover is never replaced or re-cropped.
