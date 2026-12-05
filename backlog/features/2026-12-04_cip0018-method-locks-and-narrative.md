---
id: "2026-12-04_cip0018-method-locks-and-narrative"
title: "CIP-0013 lenses, char cap, prompt, tech filter, narrative sweep"
status: "Completed"
priority: "High"
created: "2026-12-04"
last_updated: "2026-12-04"
completed: "2026-12-04"
category: "features"
related_cips: ["0018", "0013"]
owner: ""
dependencies:
  - "2026-12-04_cip0018-repro-knobs-and-wiring"
tags:
- backlog
- methodology
---

# Task: CIP-0013 lenses, char cap, prompt, tech filter, narrative sweep

## Description

Apply locked method decisions from CIP-0018 and sweep stale narrative:

- Finish / wire CIP-0013 canonical lens mapping for headlines; keep sensitivity
  as a range over schemes (not “run 1 of 5”).
- Raise extraction character cap; document the value.
- Soften concern prompt “1 to 5 phrases” quota pressure.
- Broaden technology-word filter stems.
- Update README / `00` / `crosscut` docstring and other stale markdown
  (entropy, windows, tech counts, prompt variant names).

## Acceptance Criteria

- [x] Canonical lens files load for headline path; sensitivity reported separately
- [x] Char cap raised and documented
- [x] Concern prompt no longer pushes a hard 1–5 quota
- [x] Tech filter matches obvious stem variants (e.g. nanotechnology)
- [x] Stale narrative cells / docs match the live pipeline

## Implementation Notes

Coordinate with existing CIP-0013 backlog tasks; do not duplicate canonical
JSON work if those tasks already produce the files.

## Related

- CIP: 0018, 0013

## Progress Updates

### 2026-12-04

Task created Ready after CIP-0018 acceptance.

Implemented: canonical concern/benefit lens JSON + load path; EXTRACTION_TEXT_CHAR_CAP=8000; softened phrase-count prompts; broader DEFAULT_TECH_WORDS; README/crosscut/00 narrative updates.
