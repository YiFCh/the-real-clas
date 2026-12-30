"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_returning():
    def show_size(items):
        print(len(items))

    result = show_size(["A", "B"])
    print(result)


def step_combine():
    def size(items):
        return len(items)

    first = size(["A", "B"])
    second = size([])
    print(first, second, first + second)


def step_indent():
    def sum_ready(numbers):
        result = 0
        for number in numbers:
            result = result + number
        return result

    print(sum_ready([0, 6, 1]), sum_ready([]))


if __name__ == "__main__":
    steps = {'returning': step_returning, 'combine': step_combine, 'indent': step_indent}
    steps[sys.argv[1]]()
