import sys
import time

print(sys.argv[1:])
start = time.perf_counter()
elapsed = time.perf_counter() - start
print(elapsed >= 0)
print(round(0.125 * 1000))
