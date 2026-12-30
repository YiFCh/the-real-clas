"""教师提供的单机假服务，既不代理请求也不记录正文。"""
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(min(int(self.headers.get("Content-Length", "0")), 4096))
        ok = self.path == "/demo"
        self.send_response(200 if ok else 404)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(b'{"ok":true}' if ok else b'{"ok":false}')

    def log_message(self, *args):
        pass


def start_demo():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    Thread(target=server.serve_forever, kwargs={"poll_interval":0.01}, daemon=True).start()
    return server


if __name__ == "__main__":
    print("仅供本机演示")
