from pathlib import Path
from getpass import getpass
import subprocess
import shutil
import sys

BASE = Path.home() / "sureya_ai"
VIDEO = BASE / "SUREYA_GLOBAL_CONTINUOUS.mp4"

print("SUREYA GLOBAL SECURE STREAM")

if not shutil.which("ffmpeg"):
    sys.exit("ERROR: Install ffmpeg first.")

if not VIDEO.exists():
    sys.exit("ERROR: Video file missing: " + str(VIDEO))

key = getpass("YouTube Stream Key (hidden): ").strip()

if not key:
    sys.exit("ERROR: Empty stream key.")

url = "rtmp://a.rtmp.youtube.com/live2/" + key

print("Connecting to YouTube...")

try:
    subprocess.run([
        "ffmpeg", "-re", "-stream_loop", "-1",
        "-i", str(VIDEO),
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "128k",
        "-f", "flv", url
    ], check=True)
except KeyboardInterrupt:
    print("\nStream stopped.")
except subprocess.CalledProcessError:
    print("\nStream failed. Check video and YouTube Studio.")
finally:
    key = None
    url = None
