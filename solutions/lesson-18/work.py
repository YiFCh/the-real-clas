from workbench.measure import grade


def exact(row, text):
    return grade(row,text)[-1]
