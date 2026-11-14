from pathlib import Path
from getpass import getpass
import subprocess
import shutil
import sys

BASE = Path.home() / "sureya_ai"
FOLDERS = [
    BASE / "exports",
    BASE / "videos"
]

def find_videos():
    files = []
    for folder in FOLDERS:
        if folder.exists():
            files.extend(folder.glob("*.mp4"))
    return sorted(set(files))

def show_videos():
    videos = find_videos()
    if not videos:
        print("\nNo MP4 videos found.")
        return []

    print("\n--- AVAILABLE VIDEOS ---")
    for i, video in enumerate(videos, 1):
        print(f"{i}. {video.name}")
    return videos

def stream_youtube():
    if not shutil.which("ffmpeg"):
        print("ERROR: FFmpeg is not installed.")
        return

    videos = show_videos()
    if not videos:
        print("Create a video first.")
        return

    choice = input("\nSelect video number: ").strip()
    if not choice.isdigit():
        print("Invalid selection.")
        return

    index = int(choice) - 1
    if index < 0 or index >= len(videos):
        print("Video number not found.")
        return

    video = videos[index]

    print("\nYouTube RTMPS stream")
    print("Your stream key will be hidden while typing.")
    print("Never share your stream key with anyone.")

    key = getpass("Enter YouTube Stream Key: ").strip()

    if not key or any(c.isspace() for c in key):
        print("Invalid or empty stream key.")
        return

    confirm = input(
        "\nStart sending this video to your YouTube stream? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("Cancelled.")
        return

    destination = "rtmps://a.rtmps.youtube.com:443/live2/" + key

    command = [
        "ffmpeg",
        "-hide_banner",
        "-re",
        "-stream_loop", "-1",
        "-i", str(video),
        "-c:v", "libx264",
        "-preset", "ultrafast",
        "-tune", "zerolatency",
        "-pix_fmt", "yuv420p",
        "-r", "30",
        "-c:a", "aac",
        "-b:a", "128k",
        "-ar", "44100",
        "-f", "flv",
        destination
    ]

    print("\nStarting stream. Press CTRL+C to stop.")
    print("The stream key is not saved by this program.")

    try:
        subprocess.run(command, check=False)
    except KeyboardInterrupt:
        print("\nStream stopped.")
    except Exception as error:
        print("\nStream error:", error)
    finally:
        key = None
        destination = None
        command = None

def menu():
    while True:
        print("""
====================================
       SUREYA GLOBAL
         STREAM CENTER
====================================
  1. Start YouTube stream
  2. Show available videos
  3. Check FFmpeg
  0. Exit
====================================
""")
        option = input("SELECT > ").strip()

        if option == "1":
            stream_youtube()
        elif option == "2":
            show_videos()
        elif option == "3":
            print("FFmpeg:", shutil.which("ffmpeg") or "NOT FOUND")
        elif option == "0":
            print("SUREYA GLOBAL CLOSED.")
            break
        else:
            print("Choose 1, 2, 3 or 0.")

if __name__ == "__main__":
    menu()
