def keep(text):
    return text


def clean(text):
    return text.strip()


def length(text, transform=keep):
    return len(transform(text))


print(length(" 蓝 "))
print(length(" 蓝 ", clean))
