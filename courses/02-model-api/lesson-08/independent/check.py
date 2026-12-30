import http.client
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from secrets import token_hex
from threading import Thread
from unittest.mock import Mock
import pytest


def test_loopback(w):
    seen = []
    payload = {"编号":token_hex(7), "history":["甲"]}
    path = "/mock/" + token_hex(4)
    expected = {"响应":token_hex(11)}
    body = json.dumps(expected, ensure_ascii=False).encode()

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            raw = self.rfile.read(int(self.headers["Content-Length"]))
            seen.append((self.path, self.headers["Content-Type"], json.loads(raw.decode())))
            self.send_response(200)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            pass

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever, kwargs={"poll_interval":0.01}, daemon=True)
        thread.start()
        try:
            conn = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=2)
            assert w.exchange(conn, path, payload, len(body)) == expected
            assert seen == [(path, "application/json", payload)]
        finally:
            server.shutdown()
            thread.join(3)


def test_status(w):
    for status in (401, 403, 429, 504):
        conn = Mock()
        res = conn.getresponse.return_value
        res.status = status
        res.read.return_value = b"secret"
        with pytest.raises(ValueError) as error:
            w.exchange(conn, "/read", {}, 7)
        assert str(error.value) == f"HTTP {status}"
        res.read.assert_not_called()
        conn.close.assert_called_once()
        assert conn.request.call_count == conn.getresponse.call_count == 1


def test_limit(w):
    for data, size, label in [(b"{}", 2, None), (b"{} ",2,"响应过长"), (b"[]",2,"响应格式错误"),
                              (bytes([255]),3,"响应格式错误"), (b"{",8,"响应格式错误"),
                              (b"",3,"响应格式错误"), (b"null",5,"响应格式错误")]:
        conn = Mock()
        res = conn.getresponse.return_value
        res.status = 200
        res.read.return_value = data
        if label:
            with pytest.raises(ValueError) as exc:
                w.exchange(conn,"/demo",{},size)
            assert str(exc.value) == label
        else:
            assert w.exchange(conn,"/demo",{},size) == {}
        res.read.assert_called_once_with(size+1)
        conn.close.assert_called_once()


def test_cleanup(w):
    for step in ("request", "getresponse", "read"):
        conn = Mock()
        res = conn.getresponse.return_value
        res.status = 200
        target = res.read if step == "read" else getattr(conn, step)
        target.side_effect = TimeoutError
        with pytest.raises(TimeoutError):
            w.exchange(conn, "/check", {"q":"hi"}, 3)
        conn.request.assert_called_once()
        conn.close.assert_called_once()
