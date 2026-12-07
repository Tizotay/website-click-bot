
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json

BASE = Path(__file__).resolve().parent

class Server(BaseHTTPRequestHandler):

    total = 0

    def do_GET(self):

        if self.path != "/":
            self.send_error(404)
            return

        content = (BASE / "index.html").read_bytes()

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(content)

    def do_POST(self):

        if self.path != "/test-click":
            self.send_error(404)
            return

        Server.total += 1

        result = json.dumps({
            "success": True,
            "total": Server.total
        }).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(result)


server = HTTPServer(("127.0.0.1", 8000), Server)

print("Local testing server started")
print("Open http://127.0.0.1:8000")

server.serve_forever()
