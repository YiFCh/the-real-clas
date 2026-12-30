from threading import RLock

lock = RLock()
with lock:
    with lock:
        print("同一线程可再次进入")
