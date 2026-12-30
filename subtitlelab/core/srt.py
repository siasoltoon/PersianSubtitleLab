"""SRT parsing and serialization with stable cue identifiers."""
from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Iterable

_TIMESTAMP = re.compile(
    r"^(?P<sh>\d{2,}):(?P<sm>\d{2}):(?P<ss>\d{2})[,.](?P<ms>\d{3})$"
)


@dataclass
class Cue:
    id: str
    start_ms: int
    end_ms: int
    text: str

    def __post_init__(self) -> None:
        if not self.id.strip():
            raise ValueError("Cue id cannot be empty")
        if self.start_ms < 0 or self.end_ms <= self.start_ms:
            raise ValueError(f"Invalid cue interval for {self.id}")


def timestamp_to_ms(value: str) -> int:
    match = _TIMESTAMP.match(value.strip())
    if not match:
        raise ValueError(f"Invalid SRT timestamp: {value!r}")
    h, m, s, ms = (int(match.group(k)) for k in ("sh", "sm", "ss", "ms"))
    if m > 59 or s > 59:
        raise ValueError(f"Out-of-range SRT timestamp: {value!r}")
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def ms_to_timestamp(value: int) -> str:
    if value < 0:
        raise ValueError("Timestamp cannot be negative")
    hours, rem = divmod(value, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    seconds, millis = divmod(rem, 1_000)
    return f"{hours:02}:{minutes:02}:{seconds:02},{millis:03}"


def parse_srt(source: str) -> list[Cue]:
    normalized = source.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not normalized:
        return []
    blocks = re.split(r"\n\s*\n", normalized)
    cues: list[Cue] = []
    for block_index, block in enumerate(blocks, start=1):
        lines = block.split("\n")
        if len(lines) < 2:
            raise ValueError(f"Malformed SRT block {block_index}")
        try:
            sequence = int(lines[0].strip())
        except ValueError as exc:
            raise ValueError(f"Invalid cue sequence in block {block_index}") from exc
        timing = re.match(r"^\s*(\S+)\s+-->\s+(\S+)", lines[1])
        if not timing:
            raise ValueError(f"Invalid timing line in block {block_index}")
        start = timestamp_to_ms(timing.group(1))
        end = timestamp_to_ms(timing.group(2))
        text = "\n".join(lines[2:]).strip()
        cues.append(Cue(f"cue-{sequence:06d}", start, end, text))
    validate_cues(cues)
    return cues


def validate_cues(cues: Iterable[Cue], *, allow_overlap: bool = True) -> None:
    seen: set[str] = set()
    previous_start = -1
    previous_end = -1
    for cue in cues:
        if cue.id in seen:
            raise ValueError(f"Duplicate cue id: {cue.id}")
        seen.add(cue.id)
        if cue.start_ms < previous_start:
            raise ValueError(f"Cues are not ordered by start time at {cue.id}")
        if not allow_overlap and cue.start_ms < previous_end:
            raise ValueError(f"Overlapping cue at {cue.id}")
        previous_start, previous_end = cue.start_ms, cue.end_ms


def serialize_srt(cues: Iterable[Cue]) -> str:
    items = list(cues)
    validate_cues(items)
    blocks = []
    for index, cue in enumerate(items, start=1):
        blocks.append(
            f"{index}\n{ms_to_timestamp(cue.start_ms)} --> "
            f"{ms_to_timestamp(cue.end_ms)}\n{cue.text.strip()}"
        )
    return "\n\n".join(blocks) + ("\n" if blocks else "")
