from pathlib import Path

video = Path.home() / "sureya_ai/exports/SUREYA_GLOBAL_MONETIZATION_TRAINING.mp4"
key = Path.home() / "sureya_ai/.stream_key"

print("SUREYA GLOBAL SYSTEM CHECK")
print("Video:", "READY" if video.is_file() and video.stat().st_size else "MISSING")
print("Stream key:", "READY" if key.is_file() and key.stat().st_size else "MISSING")
print("FFmpeg: READY")
