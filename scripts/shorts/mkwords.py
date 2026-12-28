"""Convert ElevenLabs word timings into the vo_words.json format the builder reads.
usage: python3 mkwords.py name1=words1.json name2=words2.json ... > vo_words.json
Each words file: a JSON list of {"text"|"word", "start", "end"} (seconds), as the flow status returns.
A short "$" token (under 0.6 s) followed by a long word (over 0.9 s) gets its boundary moved to the
next word's end minus 0.35 s, so "$1,720" captions don't flash."""
import json, sys

def line(words):
    w = [[(x.get("text") or x.get("word")).strip(), float(x["start"]), float(x["end"])] for x in words]
    w = [x for x in w if x[0]]
    for i in range(len(w) - 1):
        a, b = w[i], w[i + 1]
        if a[0].startswith("$") and a[2] - a[1] < 0.6 and b[2] - b[1] > 0.9:
            a[2] = b[1] = round(b[2] - 0.35, 2)
    return " ".join(f"{s:.2f}-{e:.2f} {t}" for t, s, e in w)

out = {}
for arg in sys.argv[1:]:
    name, path = arg.split("=", 1)
    out[name] = line(json.load(open(path)))
print(json.dumps(out))
