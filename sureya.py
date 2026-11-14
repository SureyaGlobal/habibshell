from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from gtts import gTTS
import subprocess
import shutil
import textwrap
import os

BASE = Path.home() / "sureya_ai"
OUT = BASE / "exports"
OUT.mkdir(parents=True, exist_ok=True)

def font(size):
    for f in ["/system/fonts/Roboto-Regular.ttf",
              "/system/fonts/DroidSans.ttf"]:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def make_background(title):
    w, h = 1080, 1920
    img = Image.new("RGB", (w, h))
    px = img.load()

    for y in range(h):
        for x in range(w):
            t = y / h
            px[x, y] = (
                int(8 + 10*t),
                int(20 + 15*t),
                int(65 + 90*t)
            )

    draw = ImageDraw.Draw(img)
    draw.text((w//2, 360), "SUREYA GLOBAL",
              font=font(76), fill="#FFD76A", anchor="mm")
    draw.text((w//2, 480), "GLOBAL VISION",
              font=font(48), fill="white", anchor="mm")

    lines = textwrap.wrap(title, width=24)
    y = 850
    for line in lines[:5]:
        draw.text((w//2, y), line,
                  font=font(54), fill="white", anchor="mm")
        y += 90

    draw.text((w//2, 1580),
              "KNOWLEDGE • INSPIRATION • OPPORTUNITY",
              font=font(27), fill="#FFD76A", anchor="mm")
    draw.text((w//2, 1740), "FOLLOW SUREYA GLOBAL",
              font=font(40), fill="white", anchor="mm")

    path = BASE / "background.png"
    img.save(path)
    return path

def create_video():
    print("\n--- NEW SUREYA GLOBAL VIDEO ---")
    title = input("Video title: ").strip() or "Welcome to Sureya Global"
    message = input("What should the presenter say? ").strip()

    if not message:
        print("Please enter a speech.")
        return

    language = input("Language (en = English / am = Amharic): ").strip().lower()
    if language not in ("en", "am"):
        language = "en"

    bg = make_background(title)
    audio = BASE / "voice.mp3"
    temp = BASE / "video_temp.mp4"

    try:
        print("\nCreating AI voice...")
        gTTS(text=message, lang=language).save(str(audio))

        print("Creating vertical video...")
        subprocess.run([
            "ffmpeg", "-y",
            "-loop", "1", "-framerate", "30", "-i", str(bg),
            "-i", str(audio),
            "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,"
                   "pad=1080:1920:(ow-iw)/2:(oh-ih)/2,format=yuv420p",
            "-c:v", "libx264", "-preset", "ultrafast",
            "-tune", "stillimage", "-c:a", "aac",
            "-b:a", "128k", "-shortest",
            "-movflags", "+faststart", str(temp)
        ], check=True)

        safe = "".join(c if c.isalnum() or c in "-_" else "_"
                       for c in title)[:35]
        yt = OUT / f"SUREYA_YOUTUBE_{safe}.mp4"
        tt = OUT / f"SUREYA_TIKTOK_{safe}.mp4"

        shutil.copy2(temp, yt)
        shutil.copy2(temp, tt)

        caption = OUT / f"CAPTION_{safe}.txt"
        caption.write_text(
            f"{title}\n\n"
            "🌍 SUREYA GLOBAL\n"
            "Knowledge • Inspiration • Opportunity\n\n"
            "#SureyaGlobal #Inspiration #Knowledge #GlobalVision",
            encoding="utf-8"
        )

        temp.unlink(missing_ok=True)
        print("\nSUCCESS! Video files created:")
        print(yt)
        print(tt)
        print(caption)

        phone_folder = Path.home() / "storage/shared/Movies/SUREYA_GLOBAL"
        if phone_folder.parent.exists():
            phone_folder.mkdir(parents=True, exist_ok=True)
            shutil.copy2(yt, phone_folder / yt.name)
            shutil.copy2(tt, phone_folder / tt.name)
            shutil.copy2(caption, phone_folder / caption.name)
            print("\nCopied to phone Movies/SUREYA_GLOBAL")

    except Exception as e:
        print("\nERROR:", e)
        print("Check internet connection and FFmpeg installation.")

def show_files():
    files = list(OUT.glob("*"))
    if not files:
        print("\nNo files yet. Create your first video.")
        return
    print("\n--- YOUR SUREYA GLOBAL FILES ---")
    for f in files:
        print(f.name, f"{f.stat().st_size // 1024} KB")

def open_folder():
    folder = Path.home() / "storage/shared/Movies/SUREYA_GLOBAL"
    if folder.exists():
        subprocess.run(["termux-open", str(folder)])
    else:
        print("Files are saved in:", OUT)

def menu():
    while True:
        print("""
================================
       SUREYA GLOBAL
        VIDEO CENTER
================================
  1. Create YouTube + TikTok video
  2. View saved videos
  3. Open phone video folder
  4. Show save location
  0. Exit
================================
""")
        choice = input("SELECT > ").strip()

        if choice == "1":
            create_video()
        elif choice == "2":
            show_files()
        elif choice == "3":
            open_folder()
        elif choice == "4":
            print("Internal:", OUT)
            print("Phone: Movies/SUREYA_GLOBAL")
        elif choice == "0":
            print("SUREYA GLOBAL closed.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    menu()
