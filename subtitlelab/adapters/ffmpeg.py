"""FFmpeg adapter for mono 16 kHz WAV extraction."""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess


def extract_audio(input_path: str, output_path: str, ffmpeg_path: str | None = None) -> subprocess.CompletedProcess[str]:
    source = Path(input_path)
    target = Path(output_path)
    if not source.is_file():
        raise FileNotFoundError(source)
    executable = ffmpeg_path or shutil.which("ffmpeg") or shutil.which("ffmpeg.exe")
    if not executable:
        raise FileNotFoundError("FFmpeg is not installed or not on PATH")
    target.parent.mkdir(parents=True, exist_ok=True)
    command = [
        executable, "-nostdin", "-y", "-i", str(source), "-vn",
        "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(target),
    ]
    return subprocess.run(command, check=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
