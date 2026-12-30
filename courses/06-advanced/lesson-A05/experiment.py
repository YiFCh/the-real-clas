def bind(label):
    def ask(text):
        return label + text
    return ask


one = bind("甲")
two = bind("乙")
print(one("查"), two("查"))
