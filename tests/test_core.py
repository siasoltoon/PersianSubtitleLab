import json
import unittest

from subtitlelab.core.srt import Cue, parse_srt, serialize_srt
from subtitlelab.core.batches import export_batch, import_batch
from subtitlelab.core.quality import validate_translation


SAMPLE = """1
00:00:01,000 --> 00:00:02,500
Hello world.

2
00:00:03,000 --> 00:00:04,000
How are you?
"""


class SubtitleCoreTests(unittest.TestCase):
    def test_srt_round_trip(self):
        cues = parse_srt(SAMPLE)
        self.assertEqual(len(cues), 2)
        self.assertEqual(cues[0].start_ms, 1000)
        self.assertEqual(parse_srt(serialize_srt(cues))[1].text, "How are you?")

    def test_batch_preserves_timing_and_ids(self):
        cues = parse_srt(SAMPLE)
        payload = json.loads(export_batch(cues, profile="general"))
        payload["items"][0]["text"] = "سلام دنیا."
        payload["items"][1]["text"] = "حالت چطوره؟"
        merged = import_batch(json.dumps(payload, ensure_ascii=False), cues)
        self.assertEqual(merged[0].start_ms, cues[0].start_ms)
        self.assertEqual(merged[1].end_ms, cues[1].end_ms)
        self.assertEqual(merged[0].text, "سلام دنیا.")
        self.assertEqual(validate_translation(cues, merged), [])

    def test_batch_rejects_missing_id(self):
        cues = parse_srt(SAMPLE)
        payload = json.loads(export_batch(cues))
        payload["items"].pop()
        with self.assertRaises(ValueError):
            import_batch(json.dumps(payload), cues)

    def test_batch_rejects_duplicate_id(self):
        cues = parse_srt(SAMPLE)
        payload = json.loads(export_batch(cues))
        payload["items"][1]["id"] = payload["items"][0]["id"]
        with self.assertRaises(ValueError):
            import_batch(json.dumps(payload), cues)

    def test_invalid_time_rejected(self):
        with self.assertRaises(ValueError):
            parse_srt("1\n00:99:00,000 --> 00:99:01,000\nBad")


if __name__ == "__main__":
    unittest.main()
