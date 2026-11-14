from pathlib import Path
from getpass import getpass
import subprocess, shutil, threading, queue, time
from gtts import gTTS

BASE = Path.home() / "sureya_ai"
VIDEO_DIRS = [BASE / "exports", BASE / "videos"]
SCRIPT = BASE / "script.txt"  # የምታነበው ጽሑፍ እዚህ

RATE = 44100
CHUNK = RATE // 10 * 2  # 0.1 ሰከንድ

if not shutil.which("ffmpeg"):
    raise SystemExit("ERROR: FFmpeg not installed.")
if not SCRIPT.exists():
    raise SystemExit(f"ERROR: {SCRIPT} አልተገኘም። ጽሑፉን እዚያ አስቀምጥ።")

videos = []
for folder in VIDEO_DIRS:
    if folder.exists():
        videos.extend(folder.glob("*.mp4"))
videos = sorted(set(videos))
if not videos:
    raise SystemExit("ERROR: No MP4 video found.")

lines = [l.strip() for l in SCRIPT.read_text(encoding="utf-8").splitlines() if l.strip()]
key = getpass("YouTube stream key: ").strip()

lst = BASE / "playlist.txt"
lst.write_text("".join(f"file '{v}'\n" for v in videos))

cmd = [
    "ffmpeg", "-re", "-stream_loop", "-1", "-f", "concat", "-safe", "0", "-i", str(lst),
    "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "pipe:0",
    "-map", "0:v", "-map", "1:a",
    "-vf", "scale=1280:720", "-c:v", "libx264", "-preset", "veryfast",
    "-b:v", "2500k", "-maxrate", "2500k", "-bufsize", "5000k",
    "-g", "60", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
    "-f", "flv", f"rtmp://a.rtmp.youtube.com/live2/{key}",
]
ff = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                      stdout=subprocess.DEVNULL, stderr=open("ffmpeg.log", "w"))

q = queue.Queue()

def audio_writer():
    buf, nxt = b"", time.time()
    while ff.poll() is None:
        if not buf:
            try:
                buf = q.get_nowait()
            except queue.Empty:
                pass
        data, buf = buf[:CHUNK].ljust(CHUNK, b"\0"), buf[CHUNK:]
        try:
            ff.stdin.write(data)
            ff.stdin.flush()
        except Exception:
            break
        nxt += 0.1
        time.sleep(max(0, nxt - time.time()))

def speak(text):
    gTTS(text=text, lang="am").save("out.mp3")
    pcm = subprocess.run(
        ["ffmpeg", "-v", "quiet", "-i", "out.mp3", "-f", "s16le",
         "-ar", str(RATE), "-ac", "1", "-"],
        capture_output=True).stdout
    q.put(pcm)
    return len(pcm) / (RATE * 2)  # የድምፁ ርዝመት በሰከንድ

threading.Thread(target=audio_writer, daemon=True).start()

print("✅ Stream ተጀምሯል። ለማቆም Ctrl+C")
try:
    while ff.poll() is None:  # ጽሑፉ ሲያልቅ እንደገና ከመጀመሪያ
        for line in lines:
            if ff.poll() is not None:
                break
            print("🗣", line)
            secs = speak(line)
            time.sleep(secs + 1.5)  # መስመሩ እስኪያልቅ + ትንሽ እረፍት
finally:
    ff.terminate()
