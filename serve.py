"""Preview the published URLs locally with python3 serve.py."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import os

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
REDIRECTS = {}
for line in (ROOT / "_redirects").read_text().splitlines():
    fields = line.split()
    if len(fields) == 3 and fields[2] == "301":
        REDIRECTS[fields[0]] = fields[1]


class PreviewHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path
        if path in REDIRECTS:
            self.send_response(301)
            self.send_header("Location", REDIRECTS[path])
            self.end_headers()
            return
        if path != "/" and not path.endswith(("/", ".html")) and "." not in Path(path).name:
            if (ROOT / (path.lstrip("/") + ".html")).is_file():
                self.path = path + ".html"
        super().do_GET()


if __name__ == "__main__":
    ThreadingHTTPServer(("127.0.0.1", 8000), PreviewHandler).serve_forever()
