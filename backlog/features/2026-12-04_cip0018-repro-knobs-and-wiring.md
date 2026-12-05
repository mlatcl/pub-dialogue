---
id: "2026-12-04_cip0018-repro-knobs-and-wiring"
title: "Named metadata, temperature=0, n_init align, 07 repair, dead 01a paths"
status: "Completed"
priority: "High"
created: "2026-12-04"
last_updated: "2026-12-04"
completed: "2026-12-04"
category: "features"
related_cips: ["0018"]
owner: ""
dependencies: []
tags:
- backlog
- reproducibility
---

# Task: Named metadata, temperature=0, n_init align, 07 repair, dead 01a paths

## Description

Lock reproducibility knobs and fix broken wiring before the canonical run:

- Point `01`, `01a`, and `07` at one named metadata file (default
  `data/tech_metadata.xlsx`), not “first `.xlsx` in `data/`”.
- Set `temperature=0` on extraction, labelling, and lens grouping.
- Align `n_init` between canonical clustering and multiverse k / prompt arms.
- Repair `07_metadata_sensitivity` paths and current multiverse σ² rule names.
- Remove obsolete `run_sensitivity` k-path in `01a` and unused entropy /
  `soft_membership` dead code.
- Fix `03` document-map axis-1 caption (data/privacy = positive end).
- Document kaleido/Chrome as optional for radar PNGs.

## Acceptance Criteria

- [x] Metadata load uses a single named path/config key in `01`, `01a`, `07`
- [x] LLM calls for extract / label / lens use temperature 0
- [x] Canonical and multiverse clustering share the same explicit `n_init`
- [x] `07` runs against available metadata and accepted rule names
- [x] Bad k-sensitivity path and unused soft_membership / entropy print gone
- [x] `03` caption corrected; SETUP/README notes kaleido/Chrome

## Implementation Notes

Prefer central config / `AddressStage` defaults over one-off notebook literals.

## Related

- CIP: 0018

## Progress Updates

### 2026-12-04

Task created Ready after CIP-0018 acceptance.

Implemented: `AccessStage` named metadata paths + `data/tech_metadata_data_split.xlsx`;
`LLMClient.complete` defaults `temperature=0`; `DEFAULT_KMEANS_N_INIT=10` in
`run_sensitivity` and multiverse reclusters; `07` σ² rules aligned with `06`;
`01a` obsolete k-sensitivity removed; entropy classification print stripped;
`03` axis-1 caption flipped; SETUP kaleido/Chrome note.
