import subprocess
from pathlib import Path
from gtts import gTTS

BASE = Path.home() / "sureya_ai"
OUT = BASE / "videos"
OUT.mkdir(exist_ok=True)

messages = [
    "Welcome to Sureya Global. We share knowledge and inspiration.",
    "Every day is a chance to learn something new.",
    "Think bigger. Explore ideas. Build your future.",
    "Sureya Global. Global vision, global future.",
    "Thank you for watching. Follow Sureya Global."
]

for i, text in enumerate(messages, 1):
    audio = BASE / f"speech_{i}.mp3"
    video = OUT / f"SG_PRESENTER_{i}.mp4"

    print(f"Preparing message {i}...")
    gTTS(text=text, lang="en").save(str(audio))

    subprocess.run([
        "ffmpeg", "-y",
        "-loop", "1",
        "-i", str(BASE / "background.png"),
        "-i", str(audio),
        "-vf", "scale=720:1280,format=yuv420p",
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-c:a", "aac",
        "-b:a", "128k",
        "-shortest",
        "-movflags", "+faststart",
        str(video)
    ], check=True)

    print("Created:", video.name)

print("SUREYA GLOBAL PRESENTER 2.0 COMPLETE")
