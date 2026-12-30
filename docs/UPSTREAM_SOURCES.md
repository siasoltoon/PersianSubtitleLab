# Upstream Sources

Checked during project planning on 2026-12-30. These links are references, not a guarantee that a specific binary or checkpoint is suitable for this machine.

| Topic | Official source |
|---|---|
| whisper.cpp features and Vulkan build | https://github.com/ggml-org/whisper.cpp |
| whisper.cpp model sizes and checksums | https://github.com/ggml-org/whisper.cpp/blob/master/models/README.md |
| whisper.cpp releases | https://github.com/ggml-org/whisper.cpp/releases |
| OpenAI Whisper Large-v3 Turbo model card | https://huggingface.co/openai/whisper-large-v3-turbo |
| NLLB-200 distilled 600M model card | https://huggingface.co/facebook/nllb-200-distilled-600M |
| Qwen3 4B model card | https://huggingface.co/Qwen/Qwen3-4B |
| Qwen3 8B model card | https://huggingface.co/Qwen/Qwen3-8B |
| MADLAD-400 3B MT model card | https://huggingface.co/google/madlad400-3b-mt |
| Argos Translate | https://github.com/argosopentech/argos-translate |
| FFmpeg legal/license notes | https://www.ffmpeg.org/legal.html |

## Important observations
- Current upstream whisper.cpp documentation describes Vulkan as a cross-vendor backend built with `GGML_VULKAN`; driver support and a local Windows build are prerequisites.
- The current upstream model table lists Large-v3 Turbo Q5_0 at 547 MiB and Large-v3 Turbo at 1.5 GiB.
- Qwen3 model cards list Apache-2.0 and multilingual support (100+ languages).
- MADLAD-400 3B MT model card lists Apache-2.0 and 400+ languages.
- NLLB distilled 600M is marked CC-BY-NC-4.0. This is a material non-commercial restriction.
- FFmpeg's base licensing is LGPL-2.1-or-later, but optional GPL components can change the applicable license. Select a compliant build and retain its notices.

Always revisit official sources at acquisition time because versions, files, model cards, and package indexes can change.
