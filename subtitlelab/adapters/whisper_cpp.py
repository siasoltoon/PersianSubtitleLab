"""Thin adapter for an already-installed whisper.cpp executable."""
from __future__ import annotations

from pathlib import Path
import shutil
import subprocess


def locate_whisper(explicit_path: str | None = None) -> str:
    if explicit_path:
        path = Path(explicit_path)
        if path.is_file():
            return str(path)
        raise FileNotFoundError(f"whisper-cli not found: {explicit_path}")
    found = shutil.which("whisper-cli") or shutil.which("whisper-cli.exe")
    if not found:
        raise FileNotFoundError("whisper-cli is not installed or not on PATH")
    return found


def transcribe(
    audio_path: str,
    model_path: str,
    *,
    executable: str | None = None,
    language: str = "en",
    threads: int = 4,
    output_prefix: str | None = None,
    timeout_seconds: int | None = None,
) -> subprocess.CompletedProcess[str]:
    audio = Path(audio_path)
    model = Path(model_path)
    if not audio.is_file():
        raise FileNotFoundError(audio)
    if not model.is_file():
        raise FileNotFoundError(model)
    command = [
        locate_whisper(executable), "-m", str(model), "-f", str(audio),
        "-l", language, "-t", str(max(1, threads)), "--output-srt",
    ]
    if output_prefix:
        command += ["-of", output_prefix]
    return subprocess.run(
        command, check=True, capture_output=True, text=True,
        encoding="utf-8", errors="replace", timeout=timeout_seconds,
    )
