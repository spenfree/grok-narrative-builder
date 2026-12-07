# CHANGELOG — Grok Narrative Builder fork

**Date:** 2026-08-22  
**Scope:** Jordan's NEW fork only (`Grok Narrative Builder`). Original Narrative Histories SoR is frozen reference and was not modified.

## v1.3.1-grok — 2026-11-21 — Narrative Builder review fixes

Jordan approved these after the Narrative builder bot reviewed v1.3. No manuscript, Completed folder, or Narrative Histories file was changed, and no rebuild or cleanup was started.

- **Nothing ships until the new builder exists.** In-progress volumes may not be built for delivery on the old per-volume scripts.
- **Versions live next to Completed:** `<project>\Completed-versions\<name>__<delivery-date>.<ext>`, with `RELEASES.md` in that folder. Version dates come from the RELEASES.md delivery record (or a dated record matched by SHA-256, else `__sha-<8 hex>`), never from file modified times.
- **Blade Runner rebuild starts with a single-writer prose cleanup pass** (repeated sentences, locator leaks). Not started.
- `CLAUDE.md`, `README.md`, and the playbook's closing note now name this fork as the master copy.
- Constitution numbering unified: the fork `SKILL.md` governs (1–13), and the box skill and RELEASE-CHECKLIST cite those numbers.
- Locked-cover exemption (BattleTech Vol I, COV-02 Mackie) in the skill and `builder-spec.md` §1.0.
- BattleTech defaults: Letter, plain chapter breaks, dense pagination, Archive monograph frame with no stamps or handling lines.
- `Completed` may also hold covers, `COMPLETED-CHECKLIST.md`, and `READING-ORDER.md`.
- Overrides: Jordan approves every override; no whole-book override for T1, T3, or T4.
- `builder-spec.md` §7: AI-Hub runs with the network off, so dependencies are pre-installed or the install step is flagged for network; exact list given. §6.5 now points at `reference\design\` (the Gundam UC briefing PDF and its HTML source, copied into the fork).
- The skill states that it does not cover Jordan's original fiction (The Long Horizon / The Far Picket).
- Backups: `_backup_2026-11-21\<stamp>-v1.3.1\`. Revert plan updated.

## v1.3-grok — 2026-11-21 — edition design and release preservation

Jordan approved these policy changes on 2026-11-21. Grok Narrative Builder is the master; Narrative Histories stays read-only. No project manuscript, Completed folder, or frozen-reference file was changed in this upgrade.

- Phase 6.5: an approved DESIGN-BRIEF, project-local in-universe frame, cover/interior proofs, deliberate typography, separate PDF archive and EPUB field editions.
- Sourced in-universe exhibit boxes are allowed (VOICE A5a), and nothing else. No out-of-world sidebar or analysis callout. EXHIBIT-REGISTER rows carry verbatim text and `[E]` locators; the checker specification adds T6/T7 for non-exhibit boxes and unsourced or mismatched exhibits.
- Figures are placed by tags, never paragraph-count math or cycling, with layout classes and two-layer captions (in-world on the page, real provenance sealed after the record).
- Register-backed personae, glossary, chronology, and annexes; new templates for DESIGN-BRIEF, PERSONAE, GLOSSARY, CHRONOLOGY, and EXHIBIT-REGISTER.
- No script may insert, template, or pad prose. Shared builder only; `builder-spec.md` specifies `nb_build`, two stylesheets, and `check_edition.py` for Codex to implement. **The builder and checker are not implemented yet; the new full-build gate fails closed until they exist.**
- Delivery keeps old finals as versions; rebuilds need Jordan's explicit yes before they replace a current final. No Released output was moved today.
- Blade Runner is the first test rebuild after Codex implements and verifies the builder. **Not started.**
- The box skill texts are prepared separately; applying them is the parent agent's job.
- New starter frame library: `Grok Narrative Builder Skill\templates\frames\FRAMES.md`.
- Backups of every pre-change file: `_backup_2026-11-21\20261121-072039\` (with `SHA256-before.txt`). Revert plan: `_backup_2026-11-21\REVERT-PLAN.md`.

## Jordan rulings implemented 2026-08-22

### 1. Figure policy — hybrid harvest-first with approval gate
- Prefer harvested / harvest-plus-edit.
- Suggest generate/construct **only** when no harvested item will be adequate.
- **Explicit Jordan approval required** before any generate/construct.
- Silent generate paths removed from skill, playbook, and templates.

### 2. VOICE Part F — align with 2026-08-12 ruling
- Gates = truth/thinking absences + fabrications/tics.
- Shape metrics = **advisory only**; never edit prose to move advisory numbers.
- Stale "Current linter gates" density/rhythm bands removed.

### 3. `verdicts_per_1k` redesign (fork `voice_lint.py`)
- Stop overweighting moral-military cues (especially bare `deserves`).
- Broader adjudication cues; brittle regex demoted to advisory context.
- Human gate: name the sentence that decides.
- Documented in `voice_lint.py` comment block and this changelog; CLAUDE.md updated.

### 4. Paperwork theater → pointer resolution
- `[E]` requires primary/edition/owned-file locator; wiki/fandom URLs are navigation leads only.
- Inheritance/register audits must follow pointers and fail unresolved ones.
- New `POINTER-RESOLUTION.md`, checklist items, stub `pointer_audit.py`.

### 5. Density × spend (replaces forever-$0 Class D absolutism for purchases)
- Prefer free lawful internet research first.
- Willing to spend some money for the best product; minimize spend.
- Every purchase proposal: exact title/edition, historical question unlocked, High/Medium/Low value band, cheaper free/partial option, warn against buying a whole book for ~three paragraphs.
- States: `PROCEED-QUALIFIED` / `PAUSE-BUY` / `EXHAUSTED-RECORD`.
- Class D separately-billed **API** spend remains ask-first with hard cap; Class E purchases use the new acquisition states.

### 6. Handoff gate
- Block single-writer prose until: (a) zero wiki-as-`[E]` / C6 unresolved pointers; (b) quote bank has ≥1 real `[E]` voice OR documented negative finding; (c) chapter workbench decision cards filled OR thinness only after Effort Gate log.
- New template `HANDOFF-GATE.md`.

### Medium / branding
- Narrator frame is per-project (`PROJECT-BRIEF`), not inherited from 40k/Halo; Phase 0 loads the brief.
- `is_apparatus` recognizes `END OF HISTORICAL RECORD` / apparatus markers.
- Playbook Part 3 Halo content moved to `examples/halo.md`; Part 3 is a generic PROJECT-BRIEF adapter.
- New `FIGURE-HARVEST.md`.
- README marks this fork authoritative for Grok work; original SoR = frozen reference.
- Skill frontmatter renamed to Grok Narrative Builder.