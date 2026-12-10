from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from chatbot import get_reply

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        # baca ukuran body dari header "Content-Length"
        content_length = int(self.headers.get("Content-Length", 0))
        # baca body + json load
        body_bytes = self.rfile.read(content_length)
        data = json.loads (body_bytes.decode("utf-8"))
        # ambil message dari data
        msg = data.get("message") or ""
        # reply
        reply_text = get_reply(msg)

        response_data = json.dumps({"reply": reply_text})
        # respon
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.end_headers()
        self.wfile.write(response_data.encode("utf-8"))

server = HTTPServer(("127.0.0.1", 5000), Handler)
print("bot ready on http://127.0.0.1:5000")
server.serve_forever()