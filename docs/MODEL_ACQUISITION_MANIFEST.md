# Model Acquisition Manifest

**Status: research register only. No files have been downloaded.** Re-check every source, revision, checksum, license, and compatibility immediately before acquisition.

## ASR: whisper.cpp model artifacts

The upstream whisper.cpp model table currently lists these artifacts and SHA values:

| Candidate | Artifact | Published size | SHA-1 shown upstream | Notes |
|---|---|---:|---|---|
| Small.en | `ggml-small.en.bin` | 466 MiB | `db8a495a91d927739e50b3fc1cc4c6b8f6c2d022` | English-only baseline |
| Medium.en | `ggml-medium.en.bin` | 1.5 GiB | `8c30f0e44ce9560643ebd10bbe50cd20eafd3723` | English-only quality candidate |
| Large-v3 Turbo | `ggml-large-v3-turbo.bin` | 1.5 GiB | `4af2b29d7ec73d781377bfd1758ca957a807e941` | Multilingual |
| Large-v3 Turbo Q5_0 | `ggml-large-v3-turbo-q5_0.bin` | 547 MiB | `e050f7970618a659205450ad97eb95a18d69c9ee` | Quantized candidate |

Official model list: https://github.com/ggml-org/whisper.cpp/blob/master/models/README.md

The upstream table exposes SHA-1 values, not SHA-256. Preserve the published value as upstream SHA-1 and calculate a local SHA-256 after download for the local manifest; do not mislabel one as the other.

## Translation candidates

| Candidate | Official model ID / package | License shown on model card | Status |
|---|---|---|---|
| NLLB distilled 600M | `facebook/nllb-200-distilled-600M` | CC-BY-NC-4.0 | Personal/non-commercial evaluation only unless legal review says otherwise |
| Qwen3 4B | `Qwen/Qwen3-4B` | Apache-2.0 | Candidate; evaluate Persian quality and quantized runtime |
| Qwen3 8B | `Qwen/Qwen3-8B` | Apache-2.0 | Candidate; higher memory pressure |
| MADLAD-400 3B MT | `google/madlad400-3b-mt` | Apache-2.0 | Candidate; verify Persian direction and runtime |
| Argos Translate | Official package index | Software project license differs from package model license | Verify that a current English→Persian package is actually published before including |

Model cards:
- https://huggingface.co/facebook/nllb-200-distilled-600M
- https://huggingface.co/Qwen/Qwen3-4B
- https://huggingface.co/Qwen/Qwen3-8B
- https://huggingface.co/google/madlad400-3b-mt
- https://www.argosopentech.com/

## Hardware and runtime notes
- Primary target: Windows 11, i3-12100F, 16 GB RAM, RX 580 8 GB.
- whisper.cpp has a Vulkan backend, but a Windows build and the exact RX 580 driver combination must be tested; do not assume a ready-made Vulkan binary exists.
- The RX 580 does not support CUDA. Vulkan is the experimental GPU path; CPU is the required fallback.
- Qwen3 4B is the first LLM candidate to evaluate on this machine. 8B is optional and may need conservative quantization/context settings.
- Translation models are not all GGUF/llama.cpp-compatible in their original form. Confirm the chosen runtime and exact artifact before downloading.
- Keep model folders separate and record actual disk size, peak RAM/VRAM, speed, and quality.

## Download approval gate
Nothing in this manifest authorizes downloading. The user must approve the exact artifacts and the chosen order.
