# Hardware and Runtime Constraints

## Primary desktop
- OS: Windows 11
- CPU: Intel Core i3-12100F (4 cores / 8 threads)
- RAM: 16 GB DDR4 3200 MHz
- GPU: AMD Radeon RX 580, 8 GB dedicated VRAM
- Storage: 1 TB SSD

## Secondary laptop
- Model family: ASUS R521JA / X509JA
- OS: Windows 10 Pro 1909
- CPU: Intel Core i3-1005G1
- RAM: 4 GB
- Intended role: lightweight administration or file preparation only; not the primary inference machine.

## Acceleration constraints
- The RX 580 is an AMD GPU and does not provide CUDA.
- Vulkan support in whisper.cpp is an experimental candidate to verify against the actual Windows driver and build.
- CPU execution must remain available as a reliable fallback.
- Do not assume ROCm/HIP support on this Windows/RX 580 setup.
- Benchmark actual peak RAM/VRAM and stability; advertised model requirements are not enough.

## Storage policy
Keep model files, media samples, caches, and generated outputs outside the Git repository. Prefer a dedicated data directory on a drive with sufficient free space (planned local root: `D:\PersianSubtitleLab`). Check available space before any future download.

## Performance priorities
Choose the final ASR and translation combination by balancing quality, speed, memory use, and stability—not by peak speed alone.
