from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(2) as pool:
    job = pool.submit(len, ["A", "B"])
    print(job.result())
