"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_shift():
    import math
    scores = [10000, 9999]
    for x in scores:
        print(round(math.exp(x - max(scores)), 3))


def step_normalize():
    retained = [0.5, 0.25]
    mass = sum(retained)
    for value in retained:
        print(round(value / mass, 3))


def step_tie():
    print(0.5 >= 0.5)
    print(0.5 < 0.5)
    print(0.5 < 1.0)


if __name__ == "__main__":
    steps = {'shift': step_shift, 'normalize': step_normalize, 'tie': step_tie}
    steps[sys.argv[1]]()
