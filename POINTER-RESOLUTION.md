# POINTER-RESOLUTION.md

**Fork rule (2026-08-22).** Stops "paperwork theater": a citation that looks complete but never resolves to a usable primary.

## What `[E]` requires

An `[E]` (established) claim must carry a **primary / edition / owned-file locator**:

- Exact work title and edition (or identifiable archival unit);
- Page, folio, timestamp, clip ID, or other reproducible locator;
- Access state: owned file path, library call number, lawful public URL to the **underlying** publication, or institutional archive ID.

## What cannot be `[E]`

| Lead type | Role | Allowed tag |
|---|---|---|
| Wiki / fandom article URL | Navigation lead only | Lead / unresolved pointer — never `[E]` |
| Search snippet, model memory, another agent's report | Lead until reconciled | Lead |
| Publisher marketing blurb without pageable text | Insufficient | `[U]` or acquisition gap |

A wiki may *point* at a book. The book (edition + pages) is what earns `[E]`.

## Inheritance and register audit

When inheriting notes, registers, or another project's evidence packet:

1. **Follow every pointer** that claims `[E]` or `[E-note]`.
2. **Resolve** to primary/edition/owned-file locator, or downgrade the tag.
3. **Fail the audit** if any `[E]` still resolves only to a wiki/fandom domain or an empty locator.
4. Record negative findings: sources searched, what was not found.

C6 (provenance resolution) in the playbook is the same rule under another name.

## Checklist (also in RELEASE-CHECKLIST / EVIDENCE-PACKET)

- [ ] No `[E]` row cites only a wiki/fandom URL.
- [ ] Every `[E]` has title + edition + pageable locator (or owned-file path).
- [ ] Unresolved pointers listed and blocked from handoff.
- [ ] Inheritance audit followed pointers (not trusted at face value).

## Tooling

`pointer_audit.py` (fork root) scans `SOURCE-REGISTER.csv` and evidence-packet markdown for wiki/fandom domains tagged `[E]` and exits non-zero. It is a smoke check, not a substitute for human C6 review.