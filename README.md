# PersianSubtitleLab

**A free, local-first English-to-Persian subtitle workflow for Windows.**

> Project status: Planning and repository bootstrap. No models or software have been downloaded or installed for this project.

## Purpose
PersianSubtitleLab aims to turn English speech in local video/audio files into accurate, editable Persian subtitles. It will support general conversation, documentaries, and technical/educational material.

## Planned pipeline
`Local media → FFmpeg → whisper.cpp → translation → review/edit → SRT/ASS`

Translation will support local model candidates and a manual ChatGPT-web workflow. The application—not a language model—will own subtitle cue IDs and timestamps.

## Target hardware
The primary test machine is Windows 11 with an Intel Core i3-12100F, 16 GB RAM, and AMD Radeon RX 580 8 GB. CPU inference is the fallback; Vulkan acceleration is an experimental path to validate. CUDA is not available on this AMD GPU.

## Current decisions
- ASR engine: whisper.cpp
- Preferred acceleration candidate: Vulkan (experimental), with CPU fallback
- Translation: benchmark selected local models; also support manual ChatGPT translation
- Interface: local web application
- Subtitle formats: SRT and ASS
- Benchmark scope: full comparison using conversation, documentary, and technical samples
- Priority: balance translation/transcription quality, speed, resource use, and stability

## Repository map
- `docs/PROJECT_PLAN.md` — goals, architecture, phases, and scope
- `docs/HARDWARE.md` — target hardware and constraints
- `docs/BENCHMARK_PLAN.md` — ASR and translation test methodology
- `docs/MODEL_COMPARISON.md` — candidate model register and licensing checks
- `docs/DOWNLOAD_GUIDE.md` — future acquisition and verification policy
- `configs/` — machine-readable project and benchmark settings
- `glossary/` — initial English–Persian technical glossary
- `reports/templates/` — benchmark report templates
- `tests/test_data/` — test media requirements

## Safety and project rules
- No model/software download or installation without explicit approval.
- Keep model weights, media, caches, and generated outputs out of Git.
- Verify exact model revisions, compatibility, and licenses before acquisition.
- Preserve stable cue IDs and original timing when translating.
- Keep media local by default; do not upload user files automatically.

## Next stage
Review the planning documents and confirm the candidate list and test-data approach before any acquisition or implementation involving downloaded dependencies.
