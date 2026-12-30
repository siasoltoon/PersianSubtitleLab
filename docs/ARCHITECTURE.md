# Software Architecture

## Layers
- UI: local browser interface; no remote account required for core processing.
- Application services: projects, jobs, imports/exports, orchestration.
- Domain core: cue model, SRT/ASS, stable IDs, translation batches, validation.
- Adapters: FFmpeg, whisper.cpp, local translation runtimes.
- Storage: project metadata, original media references, intermediate artifacts, reports.

## Data flow
A media import creates a project record. Audio extraction creates a normalized mono 16 kHz WAV. ASR produces source-language text and timestamps. The app assigns immutable cue IDs. Translation changes only cue text. A validation/merge step joins translations by ID onto the original timeline. Export writes SRT/ASS and optionally remuxes a subtitle stream into a media container.

## Data integrity invariants
1. Cue IDs are unique within a project.
2. Cue order is deterministic.
3. Translation import cannot create or modify timestamps.
4. Missing, duplicate, or unexpected IDs fail closed.
5. Original ASR output remains available for comparison.
6. Every model run records model revision, backend, settings, and logs.

## First release strategy
Start with a dependency-light Python backend and static local web UI. Keep model integrations behind adapters so model/runtime choices can change without rewriting subtitle logic.
