# Manual ChatGPT Translation Workflow

1. Import an English SRT into the application.
2. Choose a profile: general, documentary, or technical/educational.
3. Export a JSON batch containing schema version, profile, optional context, and cue `id` + `text` only.
4. Translate the batch manually in ChatGPT web. Ask it to return the same JSON schema and preserve every ID.
5. Import the returned JSON.
6. The application validates IDs and merges translated text into the original cues. Original cue order and timestamps are authoritative.
7. Review line length, punctuation, names, glossary consistency, and reading speed before export.

Recommended batch size: 30–60 cues, adjusted for text length and available context. Include a short context note from preceding cues when needed, but do not duplicate cues in the batch.

Never ask the language model to rewrite SRT timing. Never trust model-supplied timestamps.
