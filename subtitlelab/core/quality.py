"""Deterministic subtitle and translation validation."""
from __future__ import annotations

from .srt import Cue, validate_cues


def validate_translation(original: list[Cue], translated: list[Cue]) -> list[str]:
    issues: list[str] = []
    try:
        validate_cues(translated)
    except ValueError as exc:
        issues.append(str(exc))
    if [c.id for c in original] != [c.id for c in translated]:
        issues.append("Cue IDs or cue order changed")
        return issues
    for source, target in zip(original, translated):
        if (source.start_ms, source.end_ms) != (target.start_ms, target.end_ms):
            issues.append(f"Timing changed for {source.id}")
        if not target.text.strip():
            issues.append(f"Empty translated text for {target.id}")
        if len(target.text) > max(500, len(source.text) * 8):
            issues.append(f"Unusually long translation for {target.id}")
    return issues
