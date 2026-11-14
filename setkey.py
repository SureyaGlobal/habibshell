import os, re, getpass
from pathlib import Path
k = getpass.getpass("Stream key: ").strip().strip("\"'")
if not re.fullmatch(r"[A-Za-z0-9-]{16,40}", k):
    raise SystemExit("Invalid key (ASCII letters, digits, - only)")
p = Path.home() / "sureya_ai" / ".env"
fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
with os.fdopen(fd, "w") as f:
    f.write("YT_STREAM_KEY=" + k + "\n")
print("Saved:", k[:4] + "****", len(k), "chars")
