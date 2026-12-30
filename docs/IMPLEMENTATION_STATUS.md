# Implementation Status

## Implemented in the repository
- Dependency-free SRT parser/serializer with millisecond precision.
- Stable cue ID assignment when reading numbered SRT entries.
- Translation JSON batch export/import keyed by cue ID.
- Strict missing/extra/duplicate ID checks.
- Timing preservation: imported translation text is merged onto the original cue timeline.
- Translation profiles and glossary-aware prompt helper.
- Optional subprocess adapters for FFmpeg audio extraction and whisper.cpp execution.
- CLI commands for batch export and import; executable as both a package entry point and Python module.
- Local browser prototype: SRT import/edit/export, local video preview, translation batch export/import.
- Loopback-only local static server launcher.
- Unit tests and GitHub Actions CI for the dependency-free core.

## Still not implemented
- Persistent project database and save/resume.
- Browser dashboard for ASR jobs, logs, progress, and resource monitoring.
- Connecting FFmpeg and whisper.cpp adapters to the browser workflow.
- Translation model adapters and runtime selection.
- Subtitle preview synchronized to playback time.
- ASS styling editor and MKV remux workflow.
- Windows packaging/installer and end-to-end smoke tests on the target PC.
- Full benchmark execution and measured model selection.

## Validation status
The GitHub Actions core-test workflow completed successfully for the initial CI commit. The latest CLI guard was added afterward; the test suite itself was unchanged. Re-run CI on the current branch before treating the latest revision as fully verified.

## Gate before model acquisition
The model manifest and download checklist must be reviewed. No weights or executables are included in this repository.
