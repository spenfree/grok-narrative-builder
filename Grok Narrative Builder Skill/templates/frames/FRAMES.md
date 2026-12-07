# Edition frames: starter library (2026-11-21)

A frame is a palette, furniture, and an annex set. It is never prose. Pick one in Phase 1 (provisional) and finalize it in `DESIGN-BRIEF.md`. Adapt it to the narrator's own institution; never inherit another franchise's frame by default. Hex values are starting points.

| Frame | Fits | Furniture | Palette (primary · paper · accent · alert) | Type roles (display · body · label · data) |
|---|---|---|---|---|
| **Intelligence dossier** | military-political settings (reference: Gundam UC briefing HF-0105) | ref numbers, classification stamp, annex letters, "file portrait" captions, Exhibit tags | #101826 · #f4eee3 · #b08a3e · #8a2a2a | Cinzel · Crimson Pro · IBM Plex Sans Condensed · IBM Plex Mono |
| **Archive monograph** | long institutional histories (e.g. a post-3151 Sphere archivist) | archive series and accession numbers, volume plate, "Plate VII" numbering, heraldry bar | #2b2a26 · #f3ecdc · #7a5c2e · #6d1f1f | Cormorant Garamond · EB Garamond · Source Sans 3 · Source Code Pro |
| **Case record / inquiry file** | legal and civic framing (e.g. two sealed records) | docket numbers, exhibit tabs, Record I/II banding, redaction bars **only** for real `[U]` gaps | #23262b · #eeece8 · #d08a1e · #c2185b | Oswald · Source Serif 4 · IBM Plex Sans Condensed · IBM Plex Mono |
| **Imperial codex** | theocratic or bureaucratic empires | rubricated initials, seal marks, shelf marks | #3a1f1a · #efe4cc · #8c6a2f · #7b1e1e | Cinzel Decorative · Crimson Pro · Alegreya Sans SC · IBM Plex Mono |
| **Diplomatic record** | multi-power settings | session and minute numbers, delegation tags | #1d3557 · #f7f7f2 · #8d99ae · #9b2226 | Libre Caslon Display · Libre Caslon Text · Inter · JetBrains Mono |
| **Field almanac** | exploration and survival settings | survey grid refs, map-first chapter openers | #3b4a3f · #ede6d2 · #c4682b · #a23b2a | Bitter · Merriweather · Barlow Condensed · Space Mono |

**Project defaults.** BattleTech uses the **Archive monograph** frame on Letter trim with plain chapter breaks and Jordan's dense pagination, and carries **no** classification stamps, handling lines, or other dossier furniture (Jordan, 2026-11-21). The intelligence-dossier reference build is in `reference\design\` at the fork root.

All fonts listed are under the SIL Open Font License. Vendor them in `nb_build/fonts/` with their licence files.

**Exhibit styling per frame:** a dossier gets a stamped "Exhibit N" tag; a monograph, "Document N" in small caps; a case record, a tab-labelled "Exhibit N"; a codex, a rubricated "Item N"; a diplomatic record, "Annex to Minute N"; an almanac, "Field Copy N". The label is in-world only, and the sourcing rules (VOICE A5a) are identical for every frame.
