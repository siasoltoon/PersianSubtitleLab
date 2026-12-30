"""Start the static local UI on loopback only."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB), **kwargs)

    def log_message(self, fmt, *args):
        print("[PersianSubtitleLab] " + (fmt % args))


if __name__ == "__main__":
    os.chdir(WEB)
    server = ThreadingHTTPServer(("127.0.0.1", 8765), Handler)
    print("PersianSubtitleLab: http://127.0.0.1:8765")
    print("Only this computer can access the server. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping...")
    finally:
        server.server_close()
