import http.client

from local_server import start_demo

server = start_demo()
conn = http.client.HTTPConnection("127.0.0.1", server.server_port, timeout=3)
try:
    conn.request("POST", "/demo", body="{}", headers={"Content-Type": "application/json"})
    response = conn.getresponse()
    print(response.status)
    print(response.read().decode("utf-8"))
finally:
    conn.close()
    server.shutdown()
    server.server_close()
