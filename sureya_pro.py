from pathlib import Path
from datetime import datetime
from PIL import Image, ImageDraw, ImageFont
from gtts import gTTS
import subprocess
import re

BASE = Path.home() / "sureya_ai"
OUT = BASE / "exports"
OUT.mkdir(parents=True, exist_ok=True)

LESSONS = {
    "1": ("YouTube Monetization",
          "YouTube monetization requires meeting the eligibility "
          "requirements of the YouTube Partner Program."),
    "2": ("Grow Your YouTube Channel",
          "Welcome to Sureya Global. Choose a clear topic "
          "and publish useful original videos consistently."),
    "3": ("Shorts and TikTok Strategy",
          "Make every short video clear and useful. "
          "Start with an interesting question."),
    "4": ("Sureya Global Introduction",
          "Welcome to Sureya Global. Knowledge, inspiration and opportunity.")
}

def get_font(size):
    for f in ("/system/fonts/Roboto-Regular.ttf",
              "/system/fonts/DroidSans.ttf"):
        try:
            return ImageFont.truetype(f, size)
        except Exception:
            pass
    return ImageFont.load_default()

def background():
    img = Image.new("RGB", (720, 1280), (8, 22, 75))
    d = ImageDraw.Draw(img)
    big = get_font(60)
    small = get_font(40)
    d.rectangle((35, 35, 685, 1245), outline=(220, 180, 75), width=4)
    d.text((360, 280), "SUREYA GLOBAL", fill=(255, 215, 100), anchor="mm", font=big)
    d.text((360, 400), "AI PRESENTER", fill="white", anchor="mm", font=big)
    d.text((360, 950), "GLOBAL VISION", fill=(255, 215, 100), anchor="mm", font=big)
    d.text((360, 1030), "KNOWLEDGE - INSPIRATION", fill="white", anchor="mm", font=small)
    path = BASE / "presenter_bg.png"
    img.save(path)
    return path

def create_video(title, speech, lang):
    if not speech.strip():
        print("Speech is empty.")
        return
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe = re.sub(r"[^a-zA-Z0-9_-]", "_", title)[:30]
    audio = BASE / "presenter_voice.mp3"
    image = background()
    output = OUT / f"SUREYA_{safe}_{stamp}.mp4"
    try:
        print("Creating presenter voice...")
        gTTS(text=speech, lang=lang).save(str(audio))
        print("Creating video...")
        subprocess.run([
            "ffmpeg", "-y", "-loop", "1", "-framerate", "25",
            "-i", str(image), "-i", str(audio),
            "-c:v", "libx264", "-preset", "ultrafast",
            "-tune", "stillimage", "-c:a", "aac", "-b:a", "128k",
            "-pix_fmt", "yuv420p", "-shortest", "-movflags", "+faststart",
            str(output)
        ], check=True)
        print("\nVIDEO CREATED SUCCESSFULLY")
        print(output)
    except Exception as error:
        print("Could not create video:", error)

def training():
    print("\nMONETIZATION TRAINING")
    for key, value in LESSONS.items():
        print(key + ".", value[0])
    choice = input("Choose lesson: ").strip()
    if choice not in LESSONS:
        print("Invalid lesson.")
        return
    title, speech = LESSONS[choice]
    lang = input("Voice: 1 English / 2 Amharic: ").strip()
    create_video(title, speech, "am" if lang == "2" else "en")

def custom():
    title = input("Presenter title: ").strip() or "Sureya Global"
    speech = input("Enter presenter speech: ").strip()
    lang = input("Voice: 1 English / 2 Amharic: ").strip()
    create_video(title, speech, "am" if lang == "2" else "en")

def show_files():
    files = sorted(OUT.glob("*.mp4"))
    if not files:
        print("No videos created yet.")
    for f in files:
        print(f.name, f"{f.stat().st_size // 1024} KB")

def main():
    while True:
        print("\n1. Training\n2. Custom\n3. Shorts\n4. TikTok\n5. Show videos\n0. Exit")
        choice = input("SELECT > ").strip()
        if choice == "1":
            training()
        elif choice in ("2", "3", "4"):
            custom()
        elif choice == "5":
            show_files()
        elif choice == "0":
            break
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()
