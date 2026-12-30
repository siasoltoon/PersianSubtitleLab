# PersianSubtitleLab

**A free, local-first English-to-Persian subtitle workflow for Windows.**

> Status: planning + first usable subtitle editor prototype. No model weights or application binaries have been downloaded.

## What is already in the repository
- Project architecture, hardware constraints, benchmark methodology, model/license register.
- Python core for SRT parsing/serialization, stable cue IDs, JSON translation batches, validation, and timestamp-preserving merge.
- CLI for exporting ChatGPT batches and importing translated batches.
- Dependency-free browser prototype: SRT import/edit/export, local video preview, translation batch export/import.
- Optional FFmpeg and whisper.cpp subprocess adapters (they require separately installed binaries and model files).
- Unit tests and a GitHub Actions test workflow.

## Run the current prototype
Requires Python 3.10+; the first browser prototype uses only Python's standard library.

```powershell
py run_local.py
```

Open http://127.0.0.1:8765 on the same computer. The server listens on loopback only.

## CLI examples
```powershell
# Export an SRT into ChatGPT translation JSON
py -m subtitlelab.cli export-batch input.srt batch.json --profile technical_educational

# Merge translated JSON back into the original SRT timeline
py -m subtitlelab.cli import-batch input.srt translated.json output-fa.srt

# Run tests
py -m unittest discover -s tests -v
```

## Planned pipeline
`Local media → FFmpeg → whisper.cpp → local/manual translation → review → SRT/ASS`

The application—not a language model—owns cue IDs and timestamps. Translation import is keyed by cue ID and cannot alter the original timeline.

## Target hardware
Primary test machine: Windows 11, Intel Core i3-12100F, 16 GB RAM, AMD Radeon RX 580 8 GB. whisper.cpp Vulkan is an experimental backend to validate on the exact driver/build; CPU remains the fallback. CUDA is not available on this AMD GPU.

## Current model candidates
- ASR: Small.en, Medium.en, Large-v3 Turbo, Large-v3 Turbo Q5_0.
- Translation: NLLB distilled 600M, Qwen3 4B/8B, MADLAD-400 3B MT, Argos Translate if an English→Persian package is confirmed.
- ChatGPT web: manual translation workflow, not an API integration.

See `docs/MODEL_ACQUISITION_MANIFEST.md` for exact artifacts and license cautions. NLLB distilled 600M is marked CC-BY-NC-4.0; it must not be treated as an unrestricted commercial-use model.

## Repository map
- `docs/` — project plan, architecture, benchmark, model comparison, acquisition, privacy, testing, and release checklist
- `configs/` — project and benchmark settings
- `subtitlelab/` — Python core, CLI, and optional external-tool adapters
- `web/` — local browser editor prototype
- `tests/` — unit tests and test-data requirements
- `glossary/` — initial English–Persian technical glossary
- `reports/templates/` — benchmark report templates

## Non-negotiable rules
- No model/software download or installation without explicit approval.
- Keep model weights, media, caches, and generated outputs out of Git.
- Verify exact revisions, checksums, compatibility, and licenses before acquisition.
- Preserve original cue IDs and timestamps through translation.
- Keep media local by default; do not upload user files automatically.

## What remains before a full release
The browser prototype is not yet the complete transcription application. Project save/resume, ASR job orchestration, live progress/resource monitoring, translation-model adapters, ASS styling, synchronized subtitle preview, and Windows end-to-end testing remain. See `docs/IMPLEMENTATION_STATUS.md` and `docs/RELEASE_CHECKLIST.md`.
