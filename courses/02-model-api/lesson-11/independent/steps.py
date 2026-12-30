"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_null():
    import json
    for raw in ['null', '"null"', 'true', '1']:
        value = json.loads(raw)
        print(value, type(value).__name__)


def step_pairs():
    import json
    text = '{"color":"蓝","color":"红"}'
    print(json.loads(text))
    print(json.loads(text, object_pairs_hook=list))


def step_match():
    import re
    for code in ["N8", "n8", "N８", "N8 "]:
        print(re.fullmatch(r"[A-Z][0-9]{1,5}", code) is not None)


def step_special():
    import json
    def reject(word):
        raise ValueError("非标准")

    try:
        json.loads("NaN", parse_constant=reject)
    except ValueError as error:
        print(str(error))


if __name__ == "__main__":
    steps = {'null': step_null, 'pairs': step_pairs, 'match': step_match, 'special': step_special}
    steps[sys.argv[1]]()
