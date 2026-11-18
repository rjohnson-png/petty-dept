# Clipper

Turns a long GTA 6 stream into finished vertical Shorts (1080×1920) with word-by-word captions, an on-screen hook, a corner watermark, and an optional voiceover from you.

It finds moments by scoring every second of the stream on three signals:

| Signal | Where it comes from | What it catches |
|---|---|---|
| Loudness spikes | the stream audio | yelling, screaming, sudden noise |
| Chat spikes | YouTube live-chat replay | the moments chat reacted to (spam, 💀, LMAO) |
| Hype words | YouTube auto-captions, or Whisper | "no way", "clip that", bleeped swears, laughter |

Chat is the strongest signal, so **YouTube VODs with chat replay give the best picks.** Twitch VODs and live recordings rely on loudness and Whisper only.

## Setup (once)

You need Python 3.10+ and ffmpeg.

- **Windows:** `winget install Gyan.FFmpeg` (or download from ffmpeg.org and add it to PATH)
- **Mac:** `brew install ffmpeg`
- **Linux:** `sudo apt install ffmpeg`

Then, from this repo:

```bash
pip install -r clipper/requirements.txt
```

Optional: install the **Inter** font (free, from Google Fonts) for the intended caption look. Otherwise pass `--font "Arial Black"`, or any bold font you have.

The first time a clip needs Whisper, it downloads a speech model (about 500 MB for `small.en`).

## Use

One command, once a stream has ended and its VOD is up:

```bash
python clipper/clipper.py run work/speed-launch "https://www.youtube.com/watch?v=VIDEO_ID"
```

For a 6-hour stream, only grab the part you care about:

```bash
python clipper/clipper.py run work/speed-launch "URL" --section 0:45:00-2:15:00
```

### Recommended: review before rendering

```bash
python clipper/clipper.py fetch  work/speed-launch "URL"
python clipper/clipper.py find   work/speed-launch --count 10
# open work/speed-launch/candidates.json and edit it (see below)
python clipper/clipper.py render work/speed-launch
```

The finished clips land in `work/speed-launch/clips/`.

In `candidates.json`, for each moment:

- `hook`: the text banner shown for the first 3 seconds. It starts as the most hyped line from the clip; **rewrite it as your take** (e.g. `SPEED THOUGHT THE COPS WERE REAL 💀`).
- `keep`: set to `false` to skip a moment.
- `start` / `end`: nudge the cut points (seconds into the stream).
- `commentary_audio`: path to a voice clip you recorded, relative to the work folder (e.g. `vo/01.m4a`). It plays at the start of the clip with the stream audio turned down underneath.

Then re-render just the ones you changed with `render work/speed-launch --only 1,4`.

### Layouts

| Flag | Looks like | Use when |
|---|---|---|
| `--layout blur` (default) | Full frame in the middle, blurred fill behind | Any stream; nothing gets cropped |
| `--layout split --facecam X:Y:W:H` | Streamer's face on top, gameplay below | Streams with a webcam (the standard clip format) |
| `--layout crop --crop-x 0.5` | Fills the screen, sides cut off | Gameplay-only moments |

For `split`, `X:Y:W:H` is the webcam box in the source video's pixels. Grab a frame (`ffmpeg -ss 60 -i work/NAME/source.mp4 -frames:v 1 frame.png`), open it in any image editor, and read off the box. For example, a 1080p stream with a cam in the top-right is often around `1500:40:400:300`.

### Live streams

Downloading a stream while it's live only works by recording it:

```bash
python clipper/clipper.py fetch work/live "URL" --record-minutes 45
python clipper/clipper.py find work/live
python clipper/clipper.py render work/live --layout split --facecam 1500:40:400:300
```

There's no chat replay this way, so picks are less accurate. If the streamer's VOD will be up within a few hours, waiting for it gives better clips.

### Other options

`python clipper/clipper.py render --help` lists them all. Useful ones:
- `--length 18` makes shorter clips; `find` defaults to about 22 seconds.
- `--hook-whole` keeps the hook banner on screen the whole time.
- `--watermark ""` turns off the corner tag.
- `--no-uppercase` uses normal-case captions.
- `--preset medium` gives better quality for a slower render.

## Before you post

- **Add your own commentary:** a voiceover or a rewritten hook at minimum. Channels that only repost other people's stream clips risk being turned down for YouTube monetization under its reused-content policy, and clips with commentary also hold attention better.
- **Credit the streamer** in the title or description, and remove clips if a streamer asks (your channel description already promises this).
- **Watch every clip before posting.** The picker finds loud and hyped moments, not necessarily good ones, and auto-captions can mishear words.
- Downloading videos may be against a platform's terms of service. Many clip channels do it anyway, but the risk is yours. Some streamers explicitly allow clipping, and those are the safest to use.
