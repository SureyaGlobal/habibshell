import subprocess
from pathlib import Path

BASE = Path.home() / "sureya_ai"
VIDEO_DIR = BASE / "videos"
OUTPUT = BASE / "SUREYA_GLOBAL_CONTINUOUS.mp4"

videos = sorted(VIDEO_DIR.glob("*.mp4"))

if not videos:
    print("No MP4 videos found!")
    raise SystemExit(1)

playlist = BASE / "playlist.txt"

with playlist.open("w") as f:
    for video in videos:
        safe_path = str(video).replace("'", "'\\''")
        f.write(f"file '{safe_path}'\n")

print("Joining", len(videos), "videos...")

subprocess.run([
    "ffmpeg", "-y",
    "-f", "concat", "-safe", "0",
    "-i", str(playlist),
    "-c", "copy",
    "-movflags", "+faststart",
    str(OUTPUT)
], check=True)

print("DONE:", OUTPUT)
