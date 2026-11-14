import subprocess
from pathlib import Path
from gtts import gTTS

BASE = Path.home() / "sureya_ai"
OUT = BASE / "videos"
OUT.mkdir(exist_ok=True)

messages = [
    ("EN", "Welcome to Sureya Global. Knowledge, inspiration and opportunity.", "en"),
    ("AM", "እንኳን ወደ ሱሪያ ግሎባል በደህና መጡ። እውቀት፣ መነሳሳት እና እድል።", "am"),
    ("EN", "Keep learning, keep growing. Your future starts today.", "en"),
    ("AM", "በየቀኑ አዲስ ነገር ይማሩ። ለወደፊትዎ ዛሬ ይዘጋጁ።", "am")
]

for name, text, lang in messages:
    audio = BASE / f"{name}_voice.mp3"
    video = OUT / f"SG_{name}_PRESENTER.mp4"

    print("Creating", name, "voice...")
    gTTS(text=text, lang=lang).save(str(audio))

    print("Creating video...")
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

print("SUREYA GLOBAL PRESENTER 3.0 READY")
