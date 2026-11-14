from pathlib import Path
import getpass

base = Path.home() / "sureya_ai"
video = base / "exports" / "SUREYA_GLOBAL_MONETIZATION_TRAINING.mp4"
secret = base / ".stream_key"

print("SUREYA GLOBAL STREAM SETUP")

if not video.exists():
    print("Video not found:", video)
    raise SystemExit(1)

key = getpass.getpass("Stream key (hidden input): ").strip()

if not key:
    print("No key entered.")
    raise SystemExit(1)

secret.write_text(key)
secret.chmod(0o600)

print("Stream key saved privately.")
print("Video:", video)
print("Setup complete.")
print("Do not share your stream key.")
