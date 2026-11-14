from pathlib import Path
from getpass import getpass
import subprocess
import shutil

BASE = Path.home() / "sureya_ai"
VIDEO_DIRS = [BASE / "exports", BASE / "videos"]

videos = []
for folder in VIDEO_DIRS:
    if folder.exists():
        videos.extend(folder.glob("*.mp4"))

videos = sorted(set(videos))

if not shutil.which("ffmpeg"):
    print("ERROR: FFmpeg not installed.")
    raise SystemExit(1)

if not videos:
    print("ERROR: No MP4 video found.")
    raise SystemExit(1)

video = videos[0]
print("SUREYA GLOBAL STREAM")
print("Video:", video.name)

key = getpass("Enter YouTube Stream Key: ").strip()

if not key or any(c.isspace() for c in key):
    print("Invalid stream key.")
    raise SystemExit(1)

print("Starting stream. Press CTRL+C to stop.")

url = "rtmps://a.rtmps.youtube.com:443/live2/" + key

try:
    subprocess.run([
        "ffmpeg", "-hide_banner", "-re",
        "-stream_loop", "-1", "-i", str(video),
        "-c:v", "libx264", "-preset", "ultrafast",
        "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "128k",
        "-f", "flv", url
    ])
except KeyboardInterrupt:
    print("\nStream stopped.")
finally:
    key = None
    url = None

