def parts():
    yield "开始"
    yield "结束"

job=parts()
print(next(job))
print(list(job))
