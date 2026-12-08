import http.server
import json
from http.server import ThreadingHTTPServer
import os
import re
import urllib.parse
import webbrowser

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "предложения.txt")
VOCAB = os.path.join(BASE, "vocabulary.json")
PORT = 8000


def load_sentences():
    with open(DATA, encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    pairs = []
    seen = set()
    for i in range(0, len(lines) - 1, 2):
        en = re.sub(r"^\d+\.\s*", "", lines[i])
        ru = lines[i + 1]
        if ru in seen:
            continue
        seen.add(ru)
        pairs.append({"en": en, "ru": ru})
    return pairs


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE, **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_json(self, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path
        if path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        if path == "/api/sentences":
            self.send_json(load_sentences())
            return
        if path == "/api/vocabulary":
            with open(VOCAB, encoding="utf-8") as f:
                self.send_json(json.load(f))
            return
        super().do_GET()


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", PORT), Handler) as httpd:
        url = "http://localhost:%d/" % PORT
        print("Server: " + url)
        print("Stop: Ctrl+C in this window")
        webbrowser.open(url)
        httpd.serve_forever()
