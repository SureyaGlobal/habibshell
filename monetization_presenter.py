from pathlib import Path
import subprocess
import shutil
import sys
import tempfile

BASE = Path.home() / "sureya_ai"
OUTPUT = BASE / "SUREYA_GLOBAL_MONETIZATION_TRAINING.mp4"
AUDIO = BASE / "monetization_voice.mp3"
IMAGE = BASE / "monetization_background.png"

print("=" * 45)
print("       SUREYA GLOBAL")
print("   YOUTUBE MONETIZATION PRESENTER")
print("=" * 45)

if not shutil.which("ffmpeg"):
    sys.exit("FFmpeg missing. Run: pkg install ffmpeg -y")

try:
    from gtts import gTTS
except ImportError:
    sys.exit("gTTS missing. Run: pip install gTTS")

lessons = [
    "Welcome to Sureya Global. Today we learn about YouTube monetization.",
    "First, create original and useful videos. Avoid copying other creators' content.",
    "Second, follow YouTube community guidelines and copyright rules.",
    "Third, grow your audience with consistent and helpful videos.",
    "For full advertising revenue, the general YouTube Partner Program threshold is one thousand subscribers and either four thousand valid public watch hours in twelve months or ten million valid public Shorts views in ninety days. Requirements can vary by country and program.",
    "YouTube also reviews your channel before approving monetization. Meeting the numbers does not guarantee approval.",
    "If you are under eighteen, an approved adult parent or guardian must handle the AdSense for YouTube account according to Google's rules. Never use false identity or age information.",
    "Check whether the YouTube Partner Program is available in your country before making plans.",
    "Thank you for watching. This is Sureya Global. Learn, create, and grow."
]

text = " ".join(lessons)

print("\nCreating Amharic-friendly English training voice...")
gTTS(text=text, lang="en", slow=False).save(str(AUDIO))

print("Creating presentation background...")
try:
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (720, 1280), (18, 24, 65))
    draw = ImageDraw.Draw(img)
    draw.rectangle((30, 30, 690, 1250), outline=(220, 180, 70), width=5)
    draw.text((90, 250), "SUREYA GLOBAL", fill="white")
    draw.text((90, 350), "YOUTUBE TRAINING", fill=(255, 210, 90))
    draw.text((90, 450), "MONETIZATION GUIDE", fill="white")
    draw.text((90, 1100), "LEARN • CREATE • GROW", fill=(255, 210, 90))
    img.save(IMAGE)
except ImportError:
    print("Installing Pillow...")
    subprocess.run([sys.executable, "-m", "pip", "install", "pillow"], check=True)
    from PIL import Image, ImageDraw
    img = Image.new("RGB", (720, 1280), (18, 24, 65))
    draw = ImageDraw.Draw(img)
    draw.text((90, 250), "SUREYA GLOBAL", fill="white")
    draw.text((90, 400), "MONETIZATION GUIDE", fill=(255, 210, 90))
    img.save(IMAGE)

print("Rendering MP4 video...")

cmd = [
    "ffmpeg", "-y",
    "-loop", "1", "-i", str(IMAGE),
    "-i", str(AUDIO),
    "-c:v", "libx264",
    "-tune", "stillimage",
    "-pix_fmt", "yuv420p",
    "-c:a", "aac",
    "-b:a", "128k",
    "-shortest",
    "-vf", "scale=720:1280",
    str(OUTPUT)
]

result = subprocess.run(cmd)

if result.returncode != 0 or not OUTPUT.exists():
    sys.exit("Video creation failed. Check FFmpeg output.")

print("\nVIDEO READY:", OUTPUT)
print("Starting presenter...")

subprocess.run([
    "ffplay", "-autoexit", "-loglevel", "warning", str(OUTPUT)
])

print("\nSUREYA GLOBAL PRESENTATION COMPLETE")
