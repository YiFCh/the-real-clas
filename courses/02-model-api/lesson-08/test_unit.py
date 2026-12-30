import unittest
from check import load_work

work = load_work("lesson-08")


import http.client
from unittest.mock import Mock
from local_server import start_demo
from support.wire import send, unpack


class Transport(unittest.TestCase):
    def test_loopback(self):
        server = start_demo()
        try:
            conn = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=3)
            packet = send(conn, "/demo", {"Content-Type":"application/json"}, {"n":1})
            self.assertEqual(unpack(packet), {"ok": True})
        finally:
            server.shutdown()
            server.server_close()

    def test_timeout_cleanup(self):
        conn = Mock()
        conn.getresponse.side_effect = TimeoutError
        with self.assertRaises(TimeoutError):
            send(conn, "/", {}, {})
        conn.close.assert_called_once()

    def test_bad_status_first(self):
        with self.assertRaisesRegex(ValueError, "401"):
            unpack({"status":401, "body":b"{"})
        with self.assertRaisesRegex(ValueError,"太长"):
            unpack({"status":200,"body":b"x"*1048577})

    def test_route(self):
        self.assertEqual([work.action(s) for s in [200,401,429,503,None,403]],
                         ["read","auth","later","later","unknown","stop"])
