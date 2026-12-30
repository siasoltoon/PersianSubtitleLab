# Benchmark Plan

## Principles
All candidates must use the same test inputs and documented settings. Keep a separate result directory for each model/backend. Do not download models until the candidate list, licenses, and storage plan are approved.

## ASR candidates
Initial candidates:
- Whisper Small.en
- Whisper Medium.en
- Whisper Large-v3 Turbo (multilingual)
- A quantized Turbo variant (Q5 or Q8, exact artifact to be verified)

Compare CPU and whisper.cpp Vulkan where supported. Record exact model filename, quantization, whisper.cpp version/commit, build flags, backend, and driver.

### ASR metrics
- Processing duration and real-time factor (RTF = processing seconds / media seconds)
- Peak system RAM and GPU VRAM
- CPU/GPU utilization where measurable
- Word error rate (WER) and character error rate (CER) against a human reference transcript
- Missing/repeated words, punctuation, segmentation, and technical vocabulary
- Timestamp alignment quality
- Stability, crashes, warnings, and reproducibility

## Translation candidates
- NLLB-200 distilled 600M
- Argos Translate
- Qwen3 4B
- Qwen3 8B
- MADLAD-400-3B-MT
- ChatGPT web, manual workflow, as a quality/reference option

Exact checkpoints, quantization, runtime compatibility, and licenses must be re-verified before acquisition. NLLB distilled 600M is associated with CC-BY-NC-4.0; assess non-commercial restrictions before any use beyond personal evaluation.

## Translation test set
Use the same 100 English sentences for every candidate:
- Conversation: 30
- Documentary: 25
- Technical/educational: 30
- Ambiguous or difficult: 15

Human review rubric (internal project score):
- Semantic accuracy: 30
- Persian fluency: 25
- Terminology: 20
- Faithfulness/completeness: 15
- Speed: 10

Score each category and the overall result. Record examples of mistranslations and glossary compliance. Speed must not outweigh semantic accuracy.

## Audio test set
- AUD-01: conversation, about 3 minutes
- AUD-02: documentary, about 3 minutes
- AUD-03: technical education, about 3 minutes
- AUD-04: mixed content, about 10 minutes
- AUD-05: long-form video, about 30 minutes

Each sample should have source audio, human English transcript, metadata, and notes. Human reference timestamps are desirable for subtitle timing evaluation. Use media with suitable usage/redistribution rights.

## Reproducibility
Record machine state, model/runtime versions, settings, date, and logs. Repeat unstable or surprising tests. Do not compare results produced with different input audio or materially different settings without clearly labeling the difference.
