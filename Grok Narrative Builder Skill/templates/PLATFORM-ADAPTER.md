# Platform Adapter

This file records local capability. It may change procedure, never the skill’s evidence, cost, reader, or preservation rules.

| Capability | Available? | How it will be used | Limitation / manual handoff |
|---|---|---|---|
| Local file inventory |  |  |  |
| Full-text extraction/OCR |  |  |  |
| Web research |  |  |  |
| Image inspection |  |  |  |
| EPUB/PDF/DOCX generation |  |  |  |
| Code / validation |  |  |  |
| Persistent project files |  |  |  |
| Parallel research workers |  |  |  |

## Adapter rules

- If persistent files are unavailable, return each completed artifact in a fenced block and ask the user to save it before moving on.
- If local corpus access is unavailable, request an inventory/export; do not pretend the corpus was audited.
- If web access is unavailable, prepare a bounded research request and mark findings as unverified until source files arrive.
- If file generation is unavailable, deliver canonical Markdown first and describe what remains to be rendered.
- If parallel workers are unavailable, research sequentially by the same bounded questions.

