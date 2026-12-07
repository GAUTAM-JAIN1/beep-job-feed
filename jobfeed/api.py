"""Serve the fictional job feed with Python's standard library."""
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

from .feed import load, search

JOBS = load(Path(__file__).resolve().parents[1] / "data" / "jobs.json")


class JobsHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path != "/jobs":
            self.send_json(404, {"error": "Use GET /jobs"})
            return
        params = parse_qs(url.query)
        flag = params.get("fresher_only", ["true"])[0].casefold()
        if flag not in {"true", "false"}:
            self.send_json(400, {"error": "fresher_only must be true or false"})
            return
        results = search(JOBS, params.get("city", [None])[0],
                         params.get("q", [None])[0], flag == "true")
        self.send_json(200, results)

    def send_json(self, status, value):
        body = json.dumps(value).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("0.0.0.0", int(os.getenv("PORT", "8000"))), JobsHandler) as server:
        server.serve_forever()
