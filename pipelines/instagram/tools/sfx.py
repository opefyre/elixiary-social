"""Generate one ElevenLabs sound effect into Elixiary's own SFX library.

usage: python sfx.py elx-name "prompt" SECONDS [--influence 0.55]
Writes pipelines/instagram/skits/assets/sfx/<name>.wav (mono, 44.1 kHz). Never writes outside this repo.
Key: $ELEVENLABS_API_KEY, else the key file in $ELEVENLABS_KEY_FILE. Never print it.
"""
import argparse, json, os, subprocess, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.normpath(os.path.join(HERE, "../skits/assets/sfx"))

ap = argparse.ArgumentParser()
ap.add_argument("name"); ap.add_argument("prompt"); ap.add_argument("seconds", type=float)
ap.add_argument("--influence", type=float, default=.55)
a = ap.parse_args()
if not a.name.startswith("elx-"):
    a.name = "elx-" + a.name

key = os.environ.get("ELEVENLABS_API_KEY")
if not key and os.environ.get("ELEVENLABS_KEY_FILE"):
    key = open(os.path.expanduser(os.environ["ELEVENLABS_KEY_FILE"])).read().strip()
if not key:
    raise SystemExit("set ELEVENLABS_API_KEY or ELEVENLABS_KEY_FILE")

out = os.path.join(OUT_DIR, a.name)
if os.path.exists(out + ".wav"):
    raise SystemExit(f"{a.name}.wav already exists; pick a new name")
body = json.dumps({"text": a.prompt, "duration_seconds": a.seconds, "prompt_influence": a.influence}).encode()
req = urllib.request.Request("https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_128", data=body,
                             headers={"xi-api-key": key, "Content-Type": "application/json"})
open(out + ".mp3", "wb").write(urllib.request.urlopen(req).read())
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", out + ".mp3", "-ac", "1", "-ar", "44100", out + ".wav"], check=True)
os.remove(out + ".mp3")
print("wrote", out + ".wav")
