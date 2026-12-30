# First Browser UI

A dependency-free static prototype is included in `web/`. It currently supports:
- Selecting a local video for preview.
- Importing SRT files.
- Editing subtitle text in the browser.
- Exporting SRT.
- Exporting translation batches as JSON with stable cue IDs.
- Importing one or multiple translated batches with strict ID validation.
- Keeping original cue timings during translation import.

## Run
Requires Python 3.10+ (no third-party packages for this prototype):
```powershell
cd PersianSubtitleLab
py run_local.py
```
Open http://127.0.0.1:8765 in the same computer. The server binds only to 127.0.0.1.

## Current limitation
This prototype does not yet transcribe media or call local translation models. It is the first usable editing/manual-translation surface; model execution is gated on the separate acquisition and compatibility review.
