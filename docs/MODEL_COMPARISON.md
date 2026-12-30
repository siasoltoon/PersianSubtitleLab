# Model Candidate Register

This document is a planning register, not an endorsement or a download instruction. Candidate availability, exact checkpoint names, quantization, hardware compatibility, and licenses must be checked again before use.

## Speech recognition
| Candidate | Language scope | Evaluation notes |
|---|---|---|
| Whisper Small.en | English | Lightweight baseline |
| Whisper Medium.en | English | Quality/performance comparison |
| Whisper Large-v3 Turbo | Multilingual | Higher-capacity candidate |
| Turbo quantized Q5/Q8 | Multilingual | Exact compatible artifact to be selected |

Engine: whisper.cpp. Backends: CPU baseline and experimental Vulkan on the RX 580.

## Translation
| Candidate | Initial role | Checks before use |
|---|---|---|
| NLLB-200 distilled 600M | Multilingual translation baseline | CC-BY-NC-4.0 non-commercial restriction |
| Argos Translate | Offline translation option | English-to-Persian package availability and quality |
| Qwen3 4B | General multilingual LLM candidate | Runtime, quantization, license, memory |
| Qwen3 8B | Higher-capacity LLM candidate | Runtime, quantization, license, memory |
| MADLAD-400-3B-MT | Multilingual MT candidate | Checkpoint and runtime compatibility |

## Selection policy
- Verify primary model-card and repository sources at decision time.
- Record the exact license text and source URL in the eventual acquisition manifest.
- Distinguish personal/non-commercial evaluation from commercial deployment.
- Do not put model weights in Git.
- Do not choose a model based only on parameter count or speed.
