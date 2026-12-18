# 教学故障样本。计费系统传回的是只含十进制数字的文本。
def total_tokens(records):
    total = 0
    for record in records:
        total = total + record["tokens"]
    return total


usage = [{"tokens": "12"}, {"tokens": "3"}]
print(total_tokens(usage))
