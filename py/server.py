import json
import signal
from http.server import BaseHTTPRequestHandler, HTTPServer
import saitohkosuke

HOST = "127.0.0.1"
PORT = 8000


def request_shutdown(signal_number, frame):
    raise KeyboardInterrupt


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/api/postOCR":
            self.send_json(404, {"error": "Not Found"})
            return
        print("受け取り")

        length = int(self.headers.get("Content-Length", "0"))
        body = self.rfile.read(length)

        try:
            data = json.loads(body.decode("utf-8"))
            gameId = data["gameId"]
            userId = data["userId"]
            images = data["images"]
        except (UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError):
            self.send_json(400, {"error": "Invalid request"})
            return

        """if not isinstance(message_text, str) or not message_text.strip():
            self.send_json(400, {"error": "message is required"})
            return"""

        responseOCR = saitohkosuke.createResponse(gameId, userId, images, "solo")

        print(responseOCR)

        self.send_json(201, responseOCR)


server = HTTPServer((HOST, PORT), Handler)
server.timeout = 0.5
signal.signal(signal.SIGINT, request_shutdown)

print(f"POST API Serverを開始しました: http://localhost:{PORT}/api/messages")
print("Ctrl+Cで終了します")

try:
    while True:
        server.handle_request()

except KeyboardInterrupt:
    print("\nCtrl+Cを受け取りました")

finally:
    server.server_close()
    print("POST API Serverを終了しました")
