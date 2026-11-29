#!/usr/bin/env python3
"""Static site server + tiny CMS API.

GET  /api/content  -> current content JSON
POST /api/save     -> write data/content.json and rebuild every static page
POST /api/reset    -> restore the built-in defaults and rebuild
"""
import http.server
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "content.json")
ALLOWED = {"settings", "counters", "eyebrow", "people", "office_staff",
           "notices", "news", "events", "links", "forms", "pages", "gallery"}


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, fmt, *args):
        pass

    def _json(self, payload, code=200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?")[0] == "/api/content":
            try:
                with open(DATA, encoding="utf-8") as f:
                    return self._json(json.load(f))
            except Exception as exc:
                return self._json({"ok": False, "error": str(exc)}, 500)
        return super().do_GET()

    def do_POST(self):
        path = self.path.split("?")[0]
        if path not in ("/api/save", "/api/reset"):
            return self._json({"ok": False, "error": "not found"}, 404)
        try:
            length = int(self.headers.get("Content-Length") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            if path == "/api/save":
                data = json.loads(raw.decode("utf-8"))
                if not isinstance(data, dict):
                    raise ValueError("payload must be an object")
                unknown = set(data) - ALLOWED
                if unknown:
                    raise ValueError("unknown keys: %s" % ", ".join(sorted(unknown)))
                os.makedirs(os.path.dirname(DATA), exist_ok=True)
                with open(DATA, "w", encoding="utf-8") as f:
                    json.dump(data, f, indent=1, ensure_ascii=False)
            else:
                if os.path.exists(DATA):
                    os.remove(DATA)
            proc = subprocess.run([sys.executable, "build.py"], cwd=ROOT,
                                  capture_output=True, text=True, timeout=120)
            if proc.returncode != 0:
                return self._json({"ok": False, "error": proc.stderr[-800:]}, 500)
            return self._json({"ok": True, "rebuilt": True})
        except Exception as exc:
            return self._json({"ok": False, "error": str(exc)}, 400)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8017
    http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler).serve_forever()
