# 외부 서비스 호출 읽기: 이 컴퓨터 안의 가짜 서버로 연습합니다 (인터넷 사용 안 함)
import json
import os
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer


class FakeService(BaseHTTPRequestHandler):
    def do_GET(self):
        auth = self.headers.get("Authorization", "")
        if auth.startswith("Bearer ") and len(auth) > 7:
            self.send_response(200)
            body = {"ok": True, "items": [1, 2, 3]}
        else:
            self.send_response(401)
            body = {"error": "unauthorized"}
        data = json.dumps(body).encode("utf-8")
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


server = HTTPServer(("127.0.0.1", 0), FakeService)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{server.server_port}/items"

opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
key = os.environ.get("FAKE_API_KEY")
headers = {"Authorization": f"Bearer {key}"} if key else {}
request = urllib.request.Request(url, headers=headers)

try:
    with opener.open(request, timeout=5) as response:
        body = json.loads(response.read().decode("utf-8"))
        print("상태:", response.status, "항목:", body["items"])
except urllib.error.HTTPError as e:
    print("상태:", e.code, "→ 인증 실패. 키를 확인하세요")
print("키가 설정되어 있나:", key is not None)
