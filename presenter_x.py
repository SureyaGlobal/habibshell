import os
import subprocess
from pathlib import Path
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont

BASE = Path.home() / "sureya_ai"
OUTPUT = BASE / "videos"
OUTPUT.mkdir(parents=True, exist_ok=True)

WIDTH, HEIGHT = 720, 1280

MESSAGES = [
    "Welcome to Sureya Global. Knowledge, inspiration and opportunity.",
    "Your future begins with learning. Keep growing every day.",
    "Think globally. Discover new ideas. Build a better tomorrow.",
    "Thank you for watching Sureya Global. Follow us for more."
]

def make_background():
    img = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = img.load()

    for y in range(HEIGHT):
        for x in range(WIDTH):
            blend = y / HEIGHT
            pixels[x, y] = (
                int(10 + blend * 10),
                int(25 + blend * 15),
                int(55 + blend * 35)
            )

    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype(
            "/system/fonts/Roboto-Regular.ttf", 58
        )
        small = ImageFont.truetype(
            "/system/fonts/Roboto-Regular.ttf", 28
        )
    except OSError:
        font = ImageFont.load_default()
        small = font

    title = "SUREYA GLOBAL"
    box = draw.textbbox((0, 0), title, font=font)
    x = (WIDTH - (box[2] - box[0])) // 2

    draw.text((x, 450), title, fill=(255, 210, 80), font=font)
    draw.text((160, 550), "GLOBAL VISION", fill="white", font=small)
    draw.text((125, 610), "GLOBAL FUTURE", fill="white", font=small)
    draw.text((110, 1100), "KNOWLEDGE • INSPIRATION",
              fill=(255, 215, 100), font=small)

    img.save(BASE / "background.png")
    print("Background created.")

def make_video(number, message):
    audio = BASE / f"voice_{number}.mp3"
    video = OUTPUT / f"SUREYA_GLOBAL_{number}.mp4"

    print(f"Creating voice {number}...")
    gTTS(text=message, lang="en").save(str(audio))

    print(f"Creating video {number}...")

    command = [
        "ffmpeg", "-y",
        "-loop", "1",
        "-framerate", "25",
        "-i", str(BASE / "background.png"),
        "-i", str(audio),
        "-vf", "scale=720:1280,format=yuv420p",
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-tune", "stillimage",
        "-c:a", "aac",
        "-b:a", "128k",
        "-shortest",
        "-movflags", "+faststart",
        str(video)
    ]

    subprocess.run(command, check=True)
    print(f"Finished: {video}")

def main():
    make_background()

    for number, message in enumerate(MESSAGES, 1):
        make_video(f"{number:02}", message)

    print("\nALL VIDEOS CREATED SUCCESSFULLY!")
    print("Location:", OUTPUT)

if __name__ == "__main__":
    main()
