import http.client

conn = http.client.HTTPConnection("127.0.0.1", 8000, timeout=3)
try:
    print(conn.timeout)
    raise TimeoutError("演示")
except TimeoutError:
    print("未及时返回")
finally:
    conn.close()
    print("已关闭")
