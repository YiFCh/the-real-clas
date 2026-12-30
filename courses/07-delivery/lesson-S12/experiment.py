import subprocess
import sys

result = subprocess.run([sys.executable,"-c","raise SystemExit(3)"])
print(result.returncode)
