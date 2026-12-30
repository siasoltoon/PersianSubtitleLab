# Implementation Status

## Implemented in the repository
- Dependency-free SRT parser/serializer with millisecond precision.
- Stable cue ID assignment when reading numbered SRT entries.
- Translation JSON batch export/import keyed by cue ID.
- Strict missing/extra/duplicate ID checks.
- Timing preservation: imported translation text is merged onto the original cue timeline.
- Translation profiles and glossary-aware prompt helper.
- Optional subprocess adapters for FFmpeg and whisper.cpp.
- CLI commands for batch export and import.
- Unit tests for SRT round-trip, ID validation, timing preservation, and malformed timestamps.

## Not yet implemented
- Browser-based project dashboard and media preview.
- Project persistence/database and job queue.
- End-to-end ASR orchestration and progress/resource monitoring.
- Translation model adapters (each needs a selected runtime and model artifact).
- ASS styling editor and MKV remux workflow.
- Installer/packaging and Windows-specific smoke tests.

## Gate before model acquisition
The model manifest and download checklist must be reviewed. No weights or executables are included in this repository.
