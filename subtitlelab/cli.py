"""Small CLI for subtitle file and manual translation batch operations."""
from __future__ import annotations

import argparse
from pathlib import Path
from .core.srt import parse_srt, serialize_srt
from .core.batches import export_batch, import_batch


def main() -> None:
    parser = argparse.ArgumentParser(prog="persian-subtitle-lab")
    sub = parser.add_subparsers(dest="command", required=True)
    export_cmd = sub.add_parser("export-batch", help="Export SRT cues as stable-ID JSON")
    export_cmd.add_argument("input")
    export_cmd.add_argument("output")
    export_cmd.add_argument("--profile", default="general")
    export_cmd.add_argument("--context", default="")
    import_cmd = sub.add_parser("import-batch", help="Merge translated JSON into original SRT timing")
    import_cmd.add_argument("original_srt")
    import_cmd.add_argument("translated_json")
    import_cmd.add_argument("output_srt")
    args = parser.parse_args()

    if args.command == "export-batch":
        cues = parse_srt(Path(args.input).read_text(encoding="utf-8-sig"))
        Path(args.output).write_text(
            export_batch(cues, profile=args.profile, context=args.context), encoding="utf-8"
        )
    else:
        original = parse_srt(Path(args.original_srt).read_text(encoding="utf-8-sig"))
        translated = import_batch(Path(args.translated_json).read_text(encoding="utf-8"), original)
        Path(args.output_srt).write_text(serialize_srt(translated), encoding="utf-8-sig")


if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
