#!/usr/bin/env python3
"""South Side Petty clipper: turn a long stream into captioned vertical Shorts.

Pipeline:
  fetch   download a stream VOD (or record a live stream) plus captions and chat replay
  find    score every second of the stream (loudness spikes, chat spikes, hype words)
          and write the best moments to candidates.json for you to review and edit
  render  cut each candidate into a 1080x1920 clip with burned-in captions and a hook
  run     fetch + find + render in one go

Everything lives in one work folder per stream:
  source.mp4, *.json3 (captions), *.live_chat.json (chat), candidates.json, clips/*.mp4
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass

import numpy as np

# ---------------------------------------------------------------- helpers


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    print("  $ " + " ".join(cmd if len(" ".join(cmd)) < 300 else cmd[:6] + ["..."]), flush=True)
    return subprocess.run(cmd, check=True, **kw)


def need(tool: str) -> None:
    if not shutil.which(tool):
        sys.exit(f"'{tool}' is not installed or not on PATH. See clipper/README.md.")


def probe_duration(path: str) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    return float(out)


def hms(seconds: float) -> str:
    seconds = max(0.0, seconds)
    h, rem = divmod(int(seconds), 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}"


def find_source(work: str) -> str:
    for name in ("source.mp4", "source.mkv", "source.webm", "source.mov"):
        p = os.path.join(work, name)
        if os.path.exists(p):
            return p
    sys.exit(f"No source video in {work}. Run 'fetch' first, or copy your video there as source.mp4.")


# ---------------------------------------------------------------- fetch


def cmd_fetch(args) -> str:
    need("yt-dlp")
    need("ffmpeg")
    os.makedirs(args.work, exist_ok=True)
    out = os.path.join(args.work, "source.%(ext)s")

    if args.record_minutes:
        # Live stream: record N minutes from now. No chat replay or captions are available this way;
        # 'find' will rely on loudness and (optionally) Whisper transcription.
        url = subprocess.run(["yt-dlp", "-g", "-f", "b", args.url], check=True,
                             capture_output=True, text=True).stdout.strip().splitlines()[0]
        run(["ffmpeg", "-y", "-i", url, "-t", str(int(args.record_minutes * 60)), "-c", "copy",
             os.path.join(args.work, "source.mp4")])
        return args.work

    cmd = [
        "yt-dlp", args.url, "-o", out,
        "-f", "bv*[height<=1080]+ba/b[height<=1080]/b", "--merge-output-format", "mp4",
        "--write-subs", "--write-auto-subs", "--sub-langs", "en.*,en,live_chat,rechat",
        "--sub-format", "json3/json/best", "--no-playlist",
    ]
    if args.section:
        cmd += ["--download-sections", f"*{args.section}", "--force-keyframes-at-cuts"]
    run(cmd)
    with open(os.path.join(args.work, "meta.json"), "w") as f:
        json.dump({"url": args.url, "section": args.section}, f, indent=2)
    return args.work


# ---------------------------------------------------------------- signals


@dataclass
class Word:
    start: float
    end: float
    text: str


def loudness_per_second(path: str) -> np.ndarray:
    """RMS loudness in dB for each second of audio."""
    sr = 8000
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
        check=True, capture_output=True,
    ).stdout
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    n = len(a) // sr
    if n == 0:
        return np.zeros(1)
    rms = np.sqrt(np.mean(a[: n * sr].reshape(n, sr) ** 2, axis=1) + 1e-10)
    return 20 * np.log10(rms + 1e-10)


def chat_per_second(work: str, seconds: int) -> np.ndarray | None:
    """Messages per second from a YouTube live_chat replay (one JSON object per line)."""
    files = glob.glob(os.path.join(work, "*.live_chat.json"))
    if not files:
        return None
    counts = np.zeros(seconds, dtype=np.float32)
    hype = re.compile(r"(lmao|lmfao|lol|kekw|lul|omegalul|💀|😭|😂|no way|nah|bro|w+$|clip|wtf)", re.I)
    offset_re = re.compile(r'"videoOffsetTimeMsec"\s*:\s*"?(\d+)')
    with open(files[0], encoding="utf-8", errors="ignore") as f:
        for line in f:
            m = offset_re.search(line)
            if not m:
                continue
            t = int(m.group(1)) / 1000.0
            if 0 <= t < seconds:
                texts = " ".join(re.findall(r'"text"\s*:\s*"([^"]*)"', line))
                counts[int(t)] += 1.0 + (1.0 if hype.search(texts) else 0.0)
    return counts


def load_captions(work: str) -> list[Word]:
    """Word timings from YouTube json3 captions (auto-captions carry per-word offsets)."""
    files = sorted(glob.glob(os.path.join(work, "*.json3")), key=lambda p: ("orig" not in p, p))
    files = [p for p in files if "live_chat" not in p]
    if not files:
        return []
    with open(files[0], encoding="utf-8") as f:
        data = json.load(f)
    words: list[Word] = []
    for ev in data.get("events", []):
        segs = ev.get("segs")
        if not segs:
            continue
        t0 = ev.get("tStartMs", 0) / 1000.0
        dur = ev.get("dDurationMs", 0) / 1000.0
        parts = [(s.get("tOffsetMs", 0) / 1000.0, s.get("utf8", "")) for s in segs]
        parts = [(o, t.replace("[ __ ]", CENSORED).strip()) for o, t in parts]
        parts = [(o, t) for o, t in parts if t]
        if not parts:
            continue
        # Manual captions arrive as whole lines: spread their words across the event.
        if len(parts) == 1 and len(parts[0][1].split()) > 1:
            toks = parts[0][1].split()
            step = (dur or len(toks) * 0.3) / len(toks)
            parts = [(i * step, tok) for i, tok in enumerate(toks)]
        for i, (off, text) in enumerate(parts):
            start = t0 + off
            end = t0 + parts[i + 1][0] if i + 1 < len(parts) else t0 + max(dur, off + 0.3)
            for tok in text.split():
                words.append(Word(start, max(end, start + 0.15), tok))
    words.sort(key=lambda w: w.start)
    for i in range(len(words) - 1):  # caption events overlap; trim each word to the next start
        words[i].end = min(words[i].end, max(words[i + 1].start, words[i].start + 0.1))
    return words


CENSORED = "[__]"  # YouTube auto-captions write bleeped swears as "[ __ ]"; we keep it as one token

HYPE = {
    # phrase: weight. A censored swear is a decent hype signal.
    CENSORED: 1.0, "no way": 2.0, "oh my god": 2.0, "what the": 1.5, "let's go": 2.0, "lets go": 2.0,
    "bro": 0.7, "yo": 0.6, "chat": 0.6, "what": 0.4, "nah": 0.8, "run": 0.6, "help": 0.8,
    "[laughter]": 2.0, "haha": 1.5, "lmao": 1.5, "crazy": 1.0, "insane": 1.0, "dude": 0.6,
    "oh no": 1.5, "get out": 1.0, "stop": 0.7, "wait": 0.7, "clip that": 3.0, "clip it": 3.0,
    "i'm dead": 1.5, "rage": 1.0, "police": 0.5, "cops": 0.5, "lucia": 0.5, "jason": 0.4,
}
NEGATIVE = {"[music]": -1.0, "[applause]": 0.0}


def _norm(tok: str) -> str:
    return tok.lower().strip(".,!?\"'")


def word_weight(lowered: list[str], i: int) -> float:
    """Hype score contributed by the word at index i (and any phrase starting there)."""
    score = 0.0
    for table in (HYPE, NEGATIVE):
        for phrase, weight in table.items():
            n = phrase.count(" ") + 1
            if " ".join(lowered[i:i + n]) == phrase:
                score += weight
    return score


def score_words(words: list[Word]) -> float:
    lowered = [_norm(w.text) for w in words]
    total = 0.0
    for i, w in enumerate(words):
        total += word_weight(lowered, i)
        if w.text.isupper() and len(w.text) > 2 and w.text != CENSORED:
            total += 0.5
        if w.text.endswith("!"):
            total += 0.5
    return total


def keyword_per_second(words: list[Word], seconds: int) -> np.ndarray:
    kw = np.zeros(seconds, dtype=np.float32)
    lowered = [_norm(w.text) for w in words]
    for i, w in enumerate(words):
        sec = int(w.start)
        if 0 <= sec < seconds:
            kw[sec] += word_weight(lowered, i)
            if w.text.isupper() and len(w.text) > 2 and w.text != CENSORED:  # shouting
                kw[sec] += 0.5
            if w.text.endswith("!"):
                kw[sec] += 0.5
    return kw


def robust_z(x: np.ndarray, window: int = 61) -> np.ndarray:
    """How far each value sits above its local baseline, in robust standard deviations."""
    if len(x) < 3:
        return np.zeros_like(x)
    pad = window // 2
    padded = np.pad(x, pad, mode="edge")
    view = np.lib.stride_tricks.sliding_window_view(padded, window)[: len(x)]
    med = np.median(view, axis=1)
    mad = np.median(np.abs(view - med[:, None]), axis=1) * 1.4826
    floor = max(float(np.median(mad)), 1e-3)
    return (x - med) / np.maximum(mad, floor)


def smooth(x: np.ndarray, width: int) -> np.ndarray:
    if width <= 1:
        return x
    k = np.ones(width) / width
    return np.convolve(x, k, mode="same")


# ---------------------------------------------------------------- transcription (fallback)

_whisper = None


def transcribe(path: str, start: float, end: float, model_name: str) -> list[Word]:
    """Whisper on just one window (cheap), for Twitch or local files without YouTube captions."""
    global _whisper
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("  (faster-whisper not installed: clips will have no captions)")
        return []
    if _whisper is None:
        print(f"  loading Whisper model '{model_name}' (first run downloads it)...")
        _whisper = WhisperModel(model_name, device="auto", compute_type="int8")
    tmp = path + f".{int(start)}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-to", str(end), "-i", path,
                    "-vn", "-ac", "1", "-ar", "16000", tmp], check=True)
    try:
        segs, _ = _whisper.transcribe(tmp, word_timestamps=True, vad_filter=True, language="en")
        return [Word(start + w.start, start + w.end, w.word.strip())
                for s in segs for w in (s.words or []) if w.word.strip()]
    finally:
        os.remove(tmp)


# ---------------------------------------------------------------- find


def snap(words: list[Word], t: float, side: str, slack: float = 3.0) -> float:
    """Move a cut point to a natural pause near t so clips don't start or end mid-word."""
    if side == "start":
        cands = [(i, w) for i, w in enumerate(words) if abs(w.start - t) <= slack]
        if not cands:
            return t
        def gap(i):
            return words[i].start - words[i - 1].end if i > 0 else 9.0
        i, w = max(cands, key=lambda c: (gap(c[0]) > 0.35, -abs(c[1].start - t)))
        return max(0.0, w.start - 0.15)
    cands = [(i, w) for i, w in enumerate(words) if abs(w.end - t) <= slack]
    if not cands:
        return t
    def gap_after(i):
        return words[i + 1].start - words[i].end if i + 1 < len(words) else 9.0
    i, w = max(cands, key=lambda c: (gap_after(c[0]) > 0.35, -abs(c[1].end - t)))
    return w.end + 0.35


def display_text(text: str) -> str:
    """What viewers see: bleeps as ****, caption sound tags like [Laughter] removed."""
    text = text.replace(CENSORED, "****")
    return re.sub(r"\[[^\]]*\]", "", text).strip()


def suggest_hook(words: list[Word]) -> str:
    """Default on-screen hook: the most hyped 8-word stretch of the clip. Meant to be rewritten."""
    if not words:
        return ""
    best = max(range(len(words)), key=lambda i: score_words(words[i:i + 6]))
    text = " ".join(display_text(w.text) for w in words[best:best + 8])
    return re.sub(r"\s+", " ", text).strip().strip(",")


def cmd_find(args) -> None:
    need("ffmpeg")
    source = find_source(args.work)
    duration = probe_duration(source)
    seconds = int(duration)
    print(f"Analyzing {source} ({hms(duration)})")

    loud = loudness_per_second(source)[:seconds]
    loud = np.pad(loud, (0, max(0, seconds - len(loud))), constant_values=loud.min() if len(loud) else -90)
    loud_z = np.clip(robust_z(loud), -2, 6)

    chat = chat_per_second(args.work, seconds)
    chat_z = np.clip(robust_z(smooth(chat, 3)), -2, 8) if chat is not None else np.zeros(seconds)

    words = load_captions(args.work)
    kw = keyword_per_second(words, seconds) if words else np.zeros(seconds)
    print(f"  signals: loudness=yes  chat={'yes' if chat is not None else 'no'}  "
          f"captions={'yes (' + str(len(words)) + ' words)' if words else 'no'}")

    # Chat reacts a few seconds after the moment; shift it back so it lines up with the stream.
    chat_z = np.roll(chat_z, -args.chat_delay)
    score = 1.0 * smooth(loud_z, 3) + 1.4 * chat_z + 0.8 * smooth(kw, 5)
    score = smooth(score, 5)

    picked: list[int] = []
    for sec in np.argsort(-score):
        if len(picked) >= args.count * (3 if not words else 1):
            break
        if sec < 5 or sec > seconds - 3:
            continue
        if all(abs(int(sec) - p) >= args.min_gap for p in picked):
            picked.append(int(sec))

    candidates = []
    for peak in picked:
        end = min(duration, peak + args.post)
        start = max(0.0, end - args.length)
        clip_words = [w for w in words if start - 4 <= w.start <= end + 4]
        if not clip_words and args.whisper:
            clip_words = transcribe(source, max(0, start - 4), min(duration, end + 4), args.whisper_model)
            peak_bonus = score_words([w for w in clip_words if start <= w.start < end])
        else:
            peak_bonus = 0.0
        if clip_words:
            start = snap(clip_words, start, "start")
            end = min(duration, snap(clip_words, end, "end"))
        start, end = round(start, 2), round(end, 2)
        inside = [w for w in clip_words if start <= w.start < end]
        candidates.append({
            "id": len(candidates) + 1,
            "start": start, "end": end, "length": round(end - start, 1),
            "start_hms": hms(start),
            "score": round(float(score[peak]) + 0.5 * peak_bonus, 2),
            "signals": {"loudness": round(float(loud_z[peak]), 2),
                        "chat": round(float(chat_z[peak]), 2),
                        "hype_words": round(float(kw[max(0, peak - 5):peak + 5].sum()), 2)},
            "transcript": " ".join(w.text for w in inside),
            "hook": suggest_hook(inside).upper()[:60],
            "commentary_audio": "",
            "keep": True,
            "words": [[round(w.start, 2), round(w.end, 2), w.text] for w in inside],
        })

    candidates.sort(key=lambda c: -c["score"])
    candidates = candidates[: args.count]
    for i, c in enumerate(candidates, 1):
        c["id"] = i
    path = os.path.join(args.work, "candidates.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(candidates, f, indent=2, ensure_ascii=False)
    print(f"\nTop {len(candidates)} moments -> {path}")
    for c in candidates:
        print(f"  #{c['id']}  {c['start_hms']}  {c['length']:>4}s  score {c['score']:>5}  "
              f"{c['transcript'][:70]!r}")
    print("\nEdit 'hook' (your on-screen take), set 'keep': false to skip, or add a "
          "'commentary_audio' voice file, then run 'render'.")


# ---------------------------------------------------------------- render

W, H = 1080, 1920


def ass_time(t: float) -> str:
    t = max(0.0, t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def ass_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace("{", "(").replace("}", ")").replace("\n", " ")


def build_ass(words: list[list], clip_start: float, clip_len: float, hook: str, opts) -> str:
    font = opts.font
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},{opts.caption_size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,3,2,60,60,{opts.caption_y},1
Style: Hook,{font},64,&H00000000,&H00000000,&H0000E5FF,&H0000E5FF,-1,0,0,0,100,100,0,0,3,18,0,8,70,70,170,1
Style: Tag,{font},38,&H90FFFFFF,&H90FFFFFF,&H90000000,&H00000000,-1,0,0,0,100,100,0,0,1,3,0,3,40,50,60,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    events = []
    if hook:
        hook_end = clip_len if opts.hook_whole else min(clip_len, opts.hook_seconds)
        events.append(f"Dialogue: 2,{ass_time(0)},{ass_time(hook_end)},Hook,,0,0,0,,"
                      f"{{\\fad(120,200)}}{ass_escape(hook)}")
    if opts.watermark:
        events.append(f"Dialogue: 1,{ass_time(0)},{ass_time(clip_len)},Tag,,0,0,0,,{ass_escape(opts.watermark)}")

    # Rel-time words, grouped into short punchy chunks (max N words, break on pauses/punctuation).
    rel = [(s - clip_start, e - clip_start, display_text(t)) for s, e, t in words]
    rel = [(max(0.0, s), min(clip_len, e), t) for s, e, t in rel if e > 0 and s < clip_len and t]
    chunks, cur = [], []
    for i, wd in enumerate(rel):
        cur.append(wd)
        nxt = rel[i + 1] if i + 1 < len(rel) else None
        brk = (len(cur) >= opts.words_per_line or nxt is None or nxt[0] - wd[1] > 0.6
               or wd[2][-1:] in ".?!,")
        if brk:
            chunks.append(cur)
            cur = []
    for ci, chunk in enumerate(chunks):
        chunk_end = chunk[-1][1] + 0.25
        if ci + 1 < len(chunks):
            chunk_end = min(chunk_end, chunks[ci + 1][0][0])
        for wi, (s, e, _) in enumerate(chunk):
            e2 = chunk[wi + 1][0] if wi + 1 < len(chunk) else chunk_end
            if e2 <= s:
                continue
            parts = []
            for wj, (_, _, t) in enumerate(chunk):
                t = ass_escape(t.upper() if opts.uppercase else t)
                if wj == wi:
                    parts.append(f"{{\\c&H{opts.highlight}&\\fscx112\\fscy112}}{t}{{\\r}}")
                else:
                    parts.append(t)
            pop = "{\\fscx90\\fscy90\\t(0,80,\\fscx100\\fscy100)}" if wi == 0 else ""
            events.append(f"Dialogue: 0,{ass_time(s)},{ass_time(e2)},Cap,,0,0,0,,{pop}{' '.join(parts)}")
    return hdr + "\n".join(events) + "\n"


def video_filter(layout: str, opts) -> str:
    if layout == "crop":
        x = f"(iw-{W})*{opts.crop_x}"
        return f"[0:v]scale=-2:{H},crop={W}:{H}:{x}:0,setsar=1[v0]"
    if layout == "split":
        if not opts.facecam:
            sys.exit("--layout split needs --facecam X:Y:W:H (the webcam box in source pixels)")
        fx, fy, fw, fh = opts.facecam.split(":")
        top_h = 640
        return (f"[0:v]split[a][b];"
                f"[a]crop={fw}:{fh}:{fx}:{fy},scale={W}:{top_h}:force_original_aspect_ratio=increase,"
                f"crop={W}:{top_h}[top];"
                f"[b]scale=-2:{H - top_h},crop={W}:{H - top_h}:(iw-{W})*{opts.crop_x}:0[bot];"
                f"[top][bot]vstack,setsar=1[v0]")
    # blur (default): whole frame, readable, with a blurred fill behind it
    return (f"[0:v]split[a][b];"
            f"[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=24:2,"
            f"eq=brightness=-0.08[bg];"
            f"[b]scale={int(W * opts.zoom)}:-2,crop=min(iw\\,{W}):ih[fg];"
            f"[bg][fg]overlay=(W-w)/2:(H-h)/2-{opts.fg_offset},setsar=1[v0]")


def render_one(source: str, c: dict, out_dir: str, opts) -> str:
    start, end = float(c["start"]), float(c["end"])
    length = end - start
    slug = re.sub(r"[^a-z0-9]+", "-", (c.get("hook") or "clip").lower()).strip("-")[:40] or "clip"
    name = f"{c['id']:02d}-{slug}"
    ass_path = os.path.join(out_dir, name + ".ass")
    with open(ass_path, "w", encoding="utf-8") as f:
        f.write(build_ass(c.get("words") or [], start, length, (c.get("hook") or "").strip(), opts))
    out = os.path.join(out_dir, name + ".mp4")

    vf = video_filter(opts.layout, opts) + f";[v0]ass={os.path.basename(ass_path)},fps=30[v]"
    inputs = ["-ss", f"{start:.2f}", "-t", f"{length:.2f}", "-i", os.path.abspath(source)]
    voice = (c.get("commentary_audio") or "").strip()
    if voice:
        voice = os.path.abspath(os.path.join(os.path.dirname(out_dir), voice)) \
            if not os.path.isabs(voice) else voice
        vlen = probe_duration(voice)
        inputs += ["-i", voice]
        af = (f"[0:a]volume='if(lt(t,{vlen:.2f}),{opts.duck},1)':eval=frame[src];"
              f"[src][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
        fc = vf + ";" + af
        amap = ["-map", "[a]"]
    else:
        fc = vf
        amap = ["-map", "0:a?"]
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", fc, "-map", "[v]", *amap,
           "-c:v", "libx264", "-preset", opts.preset, "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart",
           os.path.basename(out)]
    run(cmd, cwd=out_dir)
    return out


def cmd_render(args) -> None:
    need("ffmpeg")
    source = find_source(args.work)
    path = os.path.join(args.work, "candidates.json")
    if not os.path.exists(path):
        sys.exit("No candidates.json yet. Run 'find' first.")
    with open(path, encoding="utf-8") as f:
        cands = json.load(f)
    only = {int(x) for x in args.only.split(",")} if args.only else None
    out_dir = os.path.join(args.work, "clips")
    os.makedirs(out_dir, exist_ok=True)
    done = []
    for c in cands:
        if not c.get("keep", True) or (only and c["id"] not in only):
            continue
        print(f"\nRendering #{c['id']} ({c['start_hms']}, {c['length']}s): {c.get('hook', '')}")
        done.append(render_one(source, c, out_dir, args))
    print(f"\n{len(done)} clip(s) in {out_dir}")
    for p in done:
        print("  " + p)


def cmd_run(args) -> None:
    cmd_fetch(args)
    cmd_find(args)
    cmd_render(args)


# ---------------------------------------------------------------- CLI


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add_find(sp):
        sp.add_argument("--count", type=int, default=8, help="how many clips to keep (default 8)")
        sp.add_argument("--length", type=float, default=22, help="target clip length in seconds (default 22)")
        sp.add_argument("--post", type=float, default=4, help="seconds to keep after the peak (default 4)")
        sp.add_argument("--min-gap", type=int, default=60, help="min seconds between clips (default 60)")
        sp.add_argument("--chat-delay", type=int, default=4, help="how far chat lags the stream (default 4s)")
        sp.add_argument("--no-whisper", dest="whisper", action="store_false",
                        help="don't transcribe windows that have no YouTube captions")
        sp.add_argument("--whisper-model", default="small.en", help="faster-whisper model (default small.en)")

    def add_render(sp):
        sp.add_argument("--layout", choices=["blur", "crop", "split"], default="blur",
                        help="blur: full frame on blurred fill (default); crop: fill screen; "
                             "split: facecam on top, gameplay below")
        sp.add_argument("--facecam", help="webcam box in source pixels as X:Y:W:H (for --layout split)")
        sp.add_argument("--crop-x", type=float, default=0.5, help="horizontal crop position 0..1 (default 0.5)")
        sp.add_argument("--zoom", type=float, default=1.0,
                        help="blur layout: enlarge the frame (e.g. 1.3; crops the sides, where facecams usually are)")
        sp.add_argument("--fg-offset", type=int, default=120, help="blur layout: lift the frame up (px)")
        sp.add_argument("--font", default="Inter Black", help="caption font (default Inter Black)")
        sp.add_argument("--caption-size", type=int, default=86)
        sp.add_argument("--caption-y", type=int, default=520, help="caption distance from bottom (px)")
        sp.add_argument("--words-per-line", type=int, default=3)
        sp.add_argument("--highlight", default="00E5FF", help="active-word colour as ASS BBGGRR (default yellow)")
        sp.add_argument("--no-uppercase", dest="uppercase", action="store_false")
        sp.add_argument("--hook-seconds", type=float, default=3.0, help="how long the hook shows (default 3s)")
        sp.add_argument("--hook-whole", action="store_true", help="keep the hook on screen the whole clip")
        sp.add_argument("--watermark", default="@SouthSidePetty", help="corner tag ('' to turn off)")
        sp.add_argument("--duck", type=float, default=0.25, help="stream volume under your commentary")
        sp.add_argument("--preset", default="veryfast", help="x264 preset (veryfast/medium/slow)")
        sp.add_argument("--only", help="render only these ids, e.g. 1,3,4")

    def add_fetch(sp):
        sp.add_argument("url", help="YouTube or Twitch VOD / stream URL")
        sp.add_argument("--section", help="only download part of a long VOD, e.g. 1:30:00-2:15:00")
        sp.add_argument("--record-minutes", type=float, help="record a LIVE stream for N minutes from now")

    sp = sub.add_parser("fetch", help="download a VOD with captions and chat replay")
    sp.add_argument("work", help="work folder for this stream, e.g. work/speed-launch")
    add_fetch(sp)
    sp.set_defaults(func=cmd_fetch)

    sp = sub.add_parser("find", help="score the stream and pick the best moments")
    sp.add_argument("work")
    add_find(sp)
    sp.set_defaults(func=cmd_find)

    sp = sub.add_parser("render", help="render candidates.json into vertical captioned clips")
    sp.add_argument("work")
    add_render(sp)
    sp.set_defaults(func=cmd_render)

    sp = sub.add_parser("run", help="fetch + find + render")
    sp.add_argument("work")
    add_fetch(sp)
    add_find(sp)
    add_render(sp)
    sp.set_defaults(func=cmd_run)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
