"""Local preview of the built site: like GitHub Pages, /page opens page.html."""
import http.server, os
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1] / ".cache" / "site-public"
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=str(ROOT), **k)
    def translate_path(self, path):
        p = super().translate_path(path)
        return p + ".html" if not os.path.exists(p) and os.path.exists(p + ".html") else p
    def log_message(self, *a): pass
print("http://localhost:8790", flush=True)
http.server.ThreadingHTTPServer(("127.0.0.1", 8790), H).serve_forever()
