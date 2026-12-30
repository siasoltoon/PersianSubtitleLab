# Testing and Acceptance Criteria

## Unit tests
- SRT parse/serialize round-trip.
- Timestamp conversion including hour boundaries and milliseconds.
- Reject malformed timestamps and malformed cue blocks.
- Reject duplicate cue IDs.
- Reject translation batches with missing, extra, duplicate, or empty items.
- Confirm translations preserve exact original cue IDs and timestamps.

## Integration tests (after tools/models are approved)
- FFmpeg extraction to mono 16 kHz PCM WAV.
- whisper.cpp CPU smoke test.
- whisper.cpp Vulkan smoke test and CPU fallback.
- Batch translation import/export through ChatGPT manual workflow.
- SRT/ASS export and optional MKV remux.

## Acceptance criteria
- No timing drift after translation import.
- No silent loss of cues.
- Local-only operation by default.
- Clear errors when a dependency/model is absent.
- Reproducible reports for each benchmark run.
- Persian RTL display and editing behave correctly in the browser.
