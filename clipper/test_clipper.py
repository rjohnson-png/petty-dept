"""Offline tests for the clipper: build a fake 2-minute stream, find the planted moment, render it.

Run: python -m unittest clipper/test_clipper.py   (needs ffmpeg; no network)
"""
import json
import os
import random
import subprocess
import importlib.util
import sys
import tempfile
import unittest
from types import SimpleNamespace

# Load clipper.py by path: the folder is also named "clipper", which would shadow a plain import.
_spec = importlib.util.spec_from_file_location("clipper_cli", os.path.join(os.path.dirname(__file__), "clipper.py"))
clipper = importlib.util.module_from_spec(_spec)
sys.modules["clipper_cli"] = clipper
_spec.loader.exec_module(clipper)


def make_stream(work: str) -> None:
    """120s stream: quiet noise, a loud burst at 70-74s, captions and a chat spike around it."""
    subprocess.run([
        "ffmpeg", "-v", "error", "-y",
        "-f", "lavfi", "-i", "testsrc2=size=1280x720:rate=30:duration=120",
        "-f", "lavfi", "-i", "anoisesrc=color=pink:amplitude=0.03:duration=120",
        "-f", "lavfi", "-i", "sine=frequency=440:duration=120",
        "-filter_complex",
        "[2:a]volume='if(between(t,70,74),0.9,0)':eval=frame[b];[1:a][b]amix=inputs=2:normalize=0[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac",
        os.path.join(work, "source.mp4"),
    ], check=True)
    lines = [(10, "hello chat"), (71, "NO WAY bro [ __ ] oh my god"), (100, "ok anyway")]
    events = []
    for t, text in lines:
        words = text.replace("[ __ ]", "[__]").split()
        segs = [{"utf8": (" " if j else "") + w.replace("[__]", "[ __ ]"), "tOffsetMs": j * 350}
                for j, w in enumerate(words)]
        events.append({"tStartMs": t * 1000, "dDurationMs": len(words) * 350 + 400, "segs": segs})
    with open(os.path.join(work, "source.en.json3"), "w") as f:
        json.dump({"events": events}, f)
    rnd = random.Random(0)
    with open(os.path.join(work, "source.live_chat.json"), "w") as f:
        for s in range(120):
            n = 10 if 74 <= s <= 79 else (1 if rnd.random() < 0.4 else 0)
            for _ in range(n):
                f.write(json.dumps({"replayChatItemAction": {
                    "actions": [{"text": "LMAO 💀"}], "videoOffsetTimeMsec": str(s * 1000 + 500)}}) + "\n")


def find_args(work):
    return SimpleNamespace(work=work, count=2, length=20, post=4, min_gap=40, chat_delay=4,
                           whisper=False, whisper_model="tiny.en")


def render_args(work):
    return SimpleNamespace(work=work, layout="blur", facecam=None, crop_x=0.5, zoom=1.0, fg_offset=120,
                           font="Inter Black", caption_size=86, caption_y=520, words_per_line=3,
                           highlight="00E5FF", uppercase=True, hook_seconds=3.0, hook_whole=False,
                           watermark="@test", duck=0.25, preset="ultrafast", only="1")


class ClipperTest(unittest.TestCase):
    def test_captions_keep_bleep_as_one_word(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.en.json3"), "w") as f:
                json.dump({"events": [{"tStartMs": 1000, "dDurationMs": 2000, "segs": [
                    {"utf8": "oh"}, {"utf8": " [ __ ]", "tOffsetMs": 300}, {"utf8": " no", "tOffsetMs": 700}]}]}, f)
            words = clipper.load_captions(d)
        self.assertEqual([w.text for w in words], ["oh", clipper.CENSORED, "no"])
        self.assertAlmostEqual(words[1].start, 1.3)

    def test_hype_scoring(self):
        W = clipper.Word
        hyped = [W(0, 1, "NO"), W(1, 2, "WAY"), W(2, 3, "bro")]
        calm = [W(0, 1, "ok"), W(1, 2, "anyway")]
        self.assertGreater(clipper.score_words(hyped), clipper.score_words(calm))
        self.assertEqual(clipper.display_text("[Laughter]"), "")
        self.assertEqual(clipper.display_text("[__]"), "****")

    def test_end_to_end(self):
        with tempfile.TemporaryDirectory() as work:
            make_stream(work)
            clipper.cmd_find(find_args(work))
            with open(os.path.join(work, "candidates.json")) as f:
                cands = json.load(f)
            top = cands[0]
            self.assertLessEqual(top["start"], 71)  # planted moment is inside the top clip
            self.assertGreaterEqual(top["end"], 74)
            self.assertIn("NO WAY", top["hook"])

            clipper.cmd_render(render_args(work))
            clips = [f for f in os.listdir(os.path.join(work, "clips")) if f.endswith(".mp4")]
            self.assertEqual(len(clips), 1)
            out = subprocess.run(
                ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                 "-of", "csv=p=0", os.path.join(work, "clips", clips[0])],
                check=True, capture_output=True, text=True).stdout.strip()
            self.assertEqual(out, "1080,1920")


if __name__ == "__main__":
    unittest.main()
