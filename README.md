# Grok Narrative Builder

A method and a small toolkit for building source-tracked, in-universe narrative histories with an AI writer: every claim carries a source tag, quotes are verified against the source, and a voice linter keeps the prose consistent.

## What is here

- `Grok Narrative Builder Skill/` - the skill: constitution, phases, templates, and agent roles.
- `Authoring Method v1/` - the authoring method and a chapter workbench template.
- `builder-spec.md`, `NARRATIVE-HISTORY-PLAYBOOK.md` - the spec and the playbook.
- `POINTER-RESOLUTION.md`, `RESEARCH-COST-POLICY.md`, `FIGURE-HARVEST.md` - how pointers, research spend, and figures are handled.
- Tools: `voice_lint.py`, `verify_quotes.py`, `process_audit.py`, `pointer_audit.py`.
- `quote_banlist.EXAMPLE.txt` - an example banlist format.


## What was left out of this public copy

`VOICE.md`, the full voice-and-style standard, is not in this release. It contains quoted passages from published books and from in-universe manuscripts, so it was held back. The lint tools and the rest of the method are here.

## What is not here

Source corpora, volumes, project folders, and any manuscript. The tools expect you to bring your own source material.

License: MIT (see `LICENSE`).
