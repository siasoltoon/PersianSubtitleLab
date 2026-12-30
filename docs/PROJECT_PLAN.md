# Project Plan

## Goal
Build a free, local-first Windows application that turns English audio/video into accurate, editable Persian subtitles. The workflow must support general, documentary, and technical/educational content.

## Current status
Planning and repository bootstrap. No model or application has been downloaded or installed as part of this project.

## Core workflow
1. Import a local audio or video file.
2. Extract/normalize audio with FFmpeg.
3. Transcribe English speech with whisper.cpp.
4. Translate locally, or prepare batches for manual translation in ChatGPT web.
5. Validate and merge translations using stable cue IDs.
6. Review and edit text and timing.
7. Export SRT/ASS; optionally remux subtitles into MKV.

## Architecture principles
- Keep the application local-first; no cloud API is required for the core pipeline.
- Keep source media, model weights, and generated outputs out of Git.
- Preserve cue IDs and timestamps in application code. Never rely on an LLM to reconstruct timing.
- Provide CPU fallback if Vulkan is unavailable or unstable.
- Make model/backend/version choices explicit and record them in reports.
- Separate general translation from technical/educational translation profiles.
- Respect model and dataset licenses, including non-commercial restrictions.

## Translation modes
- Local model mode: benchmark selected translation models before choosing a default.
- ChatGPT manual mode: export ID/text batches, let the user translate through ChatGPT web, then import structured results.
- Profiles: general, documentary, and technical/educational, with a project glossary.

## Planned phases
1. Requirements, hardware profile, test design, and licensing review.
2. ASR benchmark: CPU and experimental Vulkan paths.
3. Translation benchmark on a fixed, human-reviewed test set.
4. Reliable ChatGPT batch export/import and validation.
5. Local web UI with editing, RTL support, save/resume, and export.
6. End-to-end testing and final model/pipeline selection.

## Out of scope for the initial version
- Automatic cloud translation APIs.
- Uploading private media to external services.
- Downloading or installing anything before the plan and candidate list are approved.
