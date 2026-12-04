---
id: "2026-12-04_cip0018-delete-tex-archive-notebooks"
title: "Delete paper .tex; archive legacy notebooks; update README"
status: "Completed"
priority: "High"
created: "2026-12-04"
last_updated: "2026-12-04"
category: "features"
related_cips: ["0018"]
owner: ""
dependencies: []
tags:
- backlog
- housekeeping
---

# Task: Delete paper .tex; archive legacy notebooks; update README

## Description

Remove `pub-dialogue-analysis.tex` (never belonged in the analysis repo). Move
legacy monolith notebooks under `archive/notebooks/` and document the live
numbered run path (`01` before `00`).

## Acceptance Criteria

- [x] `pub-dialogue-analysis.tex` removed from the working tree
- [x] Legacy notebooks under `archive/notebooks/` with a short README
- [x] Root README run-order table lists `01` before `00` and points at archive

## Implementation Notes

CIP-0018 design: delete tex; archive notebooks (do not delete).

## Related

- CIP: 0018

## Progress Updates

### 2026-12-04

Tex deleted; notebooks moved; README and archive README updated.
