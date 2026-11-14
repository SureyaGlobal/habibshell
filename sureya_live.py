import subprocess, time
from pathlib import Path
from gtts import gTTS
from PIL import Image, ImageDraw, ImageFont

B = Path.home() / "sureya_ai"
from keyload import load_key
KEY = load_key()
print("Key loaded:", KEY[:4] + "****")
IMG = B / "live_bg.png"
AUD = B / "live_audio.mp3"

def font(s):
    try:
        return ImageFont.truetype("/system/fonts/Roboto-Regular.ttf", s)
    except Exception:
        return ImageFont.load_default()

def make_img():
    im = Image.new("RGB", (1280, 720), (8, 22, 75))
    d = ImageDraw.Draw(im)
    d.text((640, 300), "SUREYA GLOBAL", fill=(255, 215, 100), anchor="mm", font=font(90))
    d.text((640, 420), "LIVE AI PRESENTER", fill="white", anchor="mm", font=font(50))
    im.save(IMG)

def make_audio():
    t = (B / "script.txt").read_text(encoding="utf-8")
    gTTS(text=t, lang="am").save(str(AUD))

def stream():
    subprocess.run(["ffmpeg", "-re", "-loop", "1", "-framerate", "10", "-i", str(IMG),
        "-stream_loop", "-1", "-i", str(AUD),
        "-c:v", "libx264", "-preset", "ultrafast", "-tune", "stillimage",
        "-pix_fmt", "yuv420p", "-g", "30", "-b:v", "800k",
        "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
        "-f", "flv", "rtmp://a.rtmp.youtube.com/live2/" + KEY])

print("START")
make_img()
make_audio()
while True:
    print("LIVE STARTED - Ctrl+C to stop")
    stream()
    print("Retrying in 5s...")
    time.sleep(5)
