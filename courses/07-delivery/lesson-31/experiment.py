import re

for q in ("查A7","A7 和 B2","订单"):
    print(re.findall(r"[A-Z][0-9]+", q))
