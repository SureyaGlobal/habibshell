
def last_errors():
    try:
        t = LOG.read_text(errors="ignore").splitlines()[-6:]
        return "\n".join(x.replace(KEY, "****") for x in t)
    except Exception:
        return ""

make_image()
AUD = make_audio()
URL = "rtmp://a.rtmp.youtube.com/live2/" + KEY
CMD = ["ffmpeg", "-y", "-loglevel", "warning", "-nostats", "-re",
    "-loop", "1", "-framerate", "10", "-i", str(B / "bg.png"),
    "-stream_loop", "-1", "-i", str(AUD),
    "-c:v", "libx264", "-preset", "ultrafast", "-tune", "stillimage",
    "-pix_fmt", "yuv420p", "-r", "10", "-g", "20", "-keyint_min", "20",
    "-b:v", "800k", "-maxrate", "800k", "-bufsize", "1600k",
    "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-ac", "2",
    "-f", "flv", URL]

wait = 5
try:
    while True:
        if not online():
            print("No connection to YouTube. Waiting %ds..." % wait)
            time.sleep(wait)
            wait = min(wait * 2, 60)
            continue
        print("LIVE - Ctrl+C to stop")
        t0 = time.time()
        with open(LOG, "w") as lg:
            subprocess.run(CMD, stderr=lg)
        ran = int(time.time() - t0)
        print("Stopped after %ds. Last log:" % ran)
        print(last_errors())
        wait = 5 if ran > 60 else min(wait * 2, 60)
        print("Reconnecting in %ds..." % wait)
        time.sleep(wait)
except KeyboardInterrupt:
    print("\nSTOPPED")
