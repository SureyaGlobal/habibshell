from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from gtts import gTTS
import subprocess

base = Path.home() / "sureya_ai"
out = base / "exports"
out.mkdir(parents=True, exist_ok=True)

title = "SUREYA GLOBAL"
speech = (
    "Welcome to Sureya Global. "
    "Knowledge, inspiration and opportunity. "
    "Learn something new every day. "
    "Think bigger and keep growing. "
    "Sureya Global, global vision, global future."
)

bg = Image.new("RGB", (1080, 1920), (10, 25, 85))
draw = ImageDraw.Draw(bg)
draw.text((540, 500), title, fill="gold", anchor="mm")
draw.text((540, 650), "GLOBAL VISION", fill="white", anchor="mm")
draw.text((540, 1300), "KNOWLEDGE • INSPIRATION", fill="gold", anchor="mm")
bg_path = base / "auto_background.png"
bg.save(bg_path)

audio = base / "auto_voice.mp3"
gTTS(speech, lang="en").save(str(audio))

video = out / "SUREYA_GLOBAL_AUTO.mp4"
subprocess.run([
    "ffmpeg", "-y", "-loop", "1", "-framerate", "30",
    "-i", str(bg_path), "-i", str(audio),
    "-vf", "scale=1080:1920,format=yuv420p",
    "-c:v", "libx264", "-preset", "ultrafast",
    "-c:a", "aac", "-shortest", "-movflags", "+faststart",
    str(video)
], check=True)

print("VIDEO READY:", video)
