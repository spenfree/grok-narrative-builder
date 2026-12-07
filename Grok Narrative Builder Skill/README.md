# Grok Narrative Builder Skill v1.2

Fork of Portable Narrative History Skill v1.1 for R2D2 / Grok Bot work (2026-08-22).
Authoritative with the rest of `Grok Narrative Builder\`. Original Narrative Histories SoR is frozen reference.

## Use

1. Upload or paste `SKILL.md` into the platform's skill, project-instructions, or persistent-context mechanism.
2. Upload the `templates` folder if the platform supports project files. Otherwise, create the same artifacts manually from the templates.
3. Begin with `PROJECT-BRIEF.md` (narrator is per-project); do not research or draft before the brief is agreed.
4. Pass `HANDOFF-GATE.md` before single-writer prose.
5. Use `PLATFORM-ADAPTER.md` only to record tool limitations. Do not weaken editorial, evidence, cost, pointer-resolution, or visual rules to accommodate a platform.

## Trigger it

Natural-language: **"Narrative History Mode: [universe]."** or **"Use the Grok Narrative Builder skill for [universe]"**.

Named-skill trigger: `$grok-narrative-builder`. Bind `/NarrativeHistory` to that canonical invocation when the host supports slash commands. See `TRIGGER-ALIASES.md`.

## Package contents

- `SKILL.md` — constitution, phases, hybrid figure policy, density×spend, handoff gate, pointer resolution.
- `templates/PROJECT-BRIEF.md` — reader, narrator (per-project), scope, visual, spend contract.
- `templates/SCOPE-MATRIX.csv` — independent coverage control.
- `templates/SOURCE-REGISTER.csv` — source custody and exact locators.
- `templates/ACQUISITION-GATE.md` — PROCEED-QUALIFIED / PAUSE-BUY / EXHAUSTED-RECORD.
- `templates/EVIDENCE-PACKET.md` — volume/era research packet + pointer checklist.
- `templates/CHAPTER-WORKBENCH.md` — chapter-level decision and evidence plan.
- `templates/HANDOFF-GATE.md` — block draft until pointers, quote bank, workbench clear.
- `templates/CONFLICT-REGISTER.md` — canon/account reconciliation.
- `templates/FIGURE-REGISTER.csv` — art provenance, disposition, Jordan approval.
- `templates/RELEASE-CHECKLIST.md` — release, pointer, handoff, preservation gate.
- `templates/PLATFORM-ADAPTER.md` — capability record and manual handoff.
- `TRIGGER-ALIASES.md` — invocation map.
- `agents/openai.yaml` — optional UI metadata.

## Intentional limits

This package does not set word-count floors, figure quotas, or a universal narrator. It makes those decisions evidence- and reader-contract-dependent. Harvest-first figures; generate/construct only with explicit Jordan approval. Shape metrics are advisory.