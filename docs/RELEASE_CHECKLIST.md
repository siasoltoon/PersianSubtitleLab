# Release Readiness Checklist

## Repository and core
- [x] Public repository and planning documents
- [x] SRT parse/serialize core
- [x] Stable cue ID translation batch format
- [x] Import validation and timestamp preservation
- [x] CLI for manual batch workflow
- [x] Local browser prototype for SRT editing and batch import/export
- [x] whisper.cpp and FFmpeg process adapter stubs
- [x] Initial unit tests and CI workflow

## Before first model downloads
- [ ] User approves exact ASR and translation candidates
- [ ] Re-check official source pages, exact revisions, checksums, and licenses
- [ ] Confirm disk space and download location
- [ ] Decide whether NLLB's non-commercial license is acceptable
- [ ] Confirm Vulkan build plan and CPU fallback

## Before first full application release
- [ ] Run Python unit tests and record CI result
- [ ] Add project save/resume and job status
- [ ] Connect media extraction and ASR to the UI
- [ ] Add model-specific translation adapters
- [ ] Add robust subtitle editing, preview synchronization, and ASS export
- [ ] Add optional MKV remux with compliant FFmpeg distribution
- [ ] Test on the target Windows desktop
- [ ] Benchmark all selected models and select defaults from measured results
- [ ] Document installation, update, backup, and troubleshooting
