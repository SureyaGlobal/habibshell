import os, re
from pathlib import Path
ENV = Path.home() / "sureya_ai" / ".env"

def load_key():
    k = os.environ.get("YT_STREAM_KEY", "")
    if not k and ENV.exists():
        for l in ENV.read_text(encoding="utf-8-sig").splitlines():
            if l.startswith("YT_STREAM_KEY="):
                k = l.split("=", 1)[1]
    k = k.strip().strip("\"'")
    if not re.fullmatch(r"[A-Za-z0-9-]{16,40}", k):
        raise SystemExit("ERROR: valid YT_STREAM_KEY missing. Run: python setkey.py")
    return k

def mask(text, k):
    return text.replace(k, "****")
