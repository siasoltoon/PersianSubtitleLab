# Test Data Requirements

Keep audio/video samples and reference transcripts in local storage; do not commit copyrighted or private media to this repository.

## Planned samples
- AUD-01: clear English conversation, approximately 3 minutes.
- AUD-02: English documentary narration, approximately 3 minutes.
- AUD-03: technical/educational English, approximately 3 minutes.
- AUD-04: mixed content, approximately 10 minutes.
- AUD-05: long-form content, approximately 30 minutes.

## Per-sample files
- Source audio (or locally extracted audio)
- Human-reviewed English reference transcript
- `metadata.json`
- `notes.md`
- Optional human-timed `reference.srt`

## Selection criteria
Prefer clear speech, varied sentence lengths, natural pauses, more than one speaker where appropriate, and a range of technical terms and accents. Use content with appropriate rights for the intended testing and keep source/license notes with the local sample.

## Example metadata
```json
{
  "id": "AUD-03",
  "category": "technical_education",
  "language": "en",
  "duration_seconds": 180,
  "sample_rate": 16000,
  "channels": 1,
  "difficulty": "medium",
  "has_technical_terms": true
}
```
