"""Translation batch export/import. Timing is never accepted from translators."""
from __future__ import annotations

import json
from .srt import Cue


def export_batch(cues: list[Cue], *, profile: str = "general", context: str = "") -> str:
    payload = {
        "schema_version": 1,
        "source_language": "en",
        "target_language": "fa",
        "profile": profile,
        "context": context,
        "items": [{"id": cue.id, "text": cue.text} for cue in cues],
    }
    return json.dumps(payload, ensure_ascii=False, indent=2)


def import_batch(source: str, original_cues: list[Cue]) -> list[Cue]:
    """Merge translated text by ID while retaining original times and cue order."""
    payload = json.loads(source)
    if payload.get("schema_version") != 1:
        raise ValueError("Unsupported translation batch schema_version")
    translated = payload.get("items")
    if not isinstance(translated, list):
        raise ValueError("Batch items must be a list")
    mapping: dict[str, str] = {}
    for item in translated:
        if not isinstance(item, dict) or not isinstance(item.get("id"), str):
            raise ValueError("Every translated item must contain a string id")
        cue_id = item["id"]
        if cue_id in mapping:
            raise ValueError(f"Duplicate translated id: {cue_id}")
        text = item.get("text")
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Missing or empty translation for {cue_id}")
        mapping[cue_id] = text.strip()

    expected = {cue.id for cue in original_cues}
    received = set(mapping)
    missing, extra = expected - received, received - expected
    if missing or extra:
        raise ValueError(
            f"Batch ID mismatch; missing={sorted(missing)}, extra={sorted(extra)}"
        )
    return [
        Cue(cue.id, cue.start_ms, cue.end_ms, mapping[cue.id])
        for cue in original_cues
    ]
