# Trigger Aliases

## Portable triggers

These phrases are plain language and should work wherever the package is loaded as a project instruction or skill:

- **Narrative History Mode: _[universe]_**
- **Use the Grok Narrative Builder skill for _[universe]_.**
- **Create an in-universe narrative history of _[universe]_.**

The canonical skill identifier is `grok-narrative-builder` (formerly `portable-narrative-history`).

## Host mappings

| Host capability | Preferred trigger | Setup or limitation |
|---|---|---|
| Named-skill invocation | `$grok-narrative-builder` | Use the canonical identifier directly. |
| Custom slash commands | `/NarrativeHistory [universe]` | Bind the command to: `Use $grok-narrative-builder to create an in-universe narrative history of [universe]. Begin with the project brief.` |
| Project instructions / custom GPT-style instructions | `Narrative History Mode: [universe]` | Paste `SKILL.md` into the project's persistent instructions and use the phrase at the start of the request. |
| No persistent-skill support | `Use the attached Grok Narrative Builder skill for [universe].` | Upload `SKILL.md` and the relevant templates in the current conversation. |

## Activation boundary

Do activate for a long-form, evidence-led book or series that needs scope control, source research, in-universe narration, and release checks.

Do not activate merely because a user asks who a character is, requests a short timeline, asks a continuity question, or wants a recommendation. Offer the full workflow only if the user asks for it or the request clearly requires a complete narrative-history project.