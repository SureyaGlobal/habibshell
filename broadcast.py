import os
import subprocess
import getpass
from pathlib import Path

base = Path.home() / "sureya_ai"
video = base / "SUREYA_GLOBAL_CONTINUOUS.mp4"

if not video.exists():
    print("Video not found. Run continuous.py first.")
    raise SystemExit(1)

key = getpass.getpass("Your authorized RTMP stream key: ").strip()

if not key:
    print("Stream key is required.")
    raise SystemExit(1)

url = "rtmp://a.rtmp.youtube.com/live2/" + key

print("Preparing broadcast. Press CTRL+C to stop.")

subprocess.run([
    "ffmpeg", "-re",
    "-stream_loop", "-1",
    "-i", str(video),
    "-c:v", "libx264",
    "-preset", "ultrafast",
    "-c:a", "aac",
    "-b:a", "128k",
    "-f", "flv", url
])
