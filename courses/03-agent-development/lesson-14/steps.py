"""每次只运行一个独立实验，在命令末尾给出步骤名。"""
import sys



def step_layers():
    data = {"tool_calls":[{"id":"r3","function":{"name":"arrival"}}]}
    items = data["tool_calls"]
    print(type(items).__name__, len(items))
    one = items[0]
    print(one["id"], one["function"]["name"])


def step_inner():
    import json
    obj = {"arguments":'{"parcel":"F4"}'}
    raw = obj["arguments"]
    print(type(raw).__name__)
    value = json.loads(raw)
    print(type(value).__name__, value["parcel"])


def step_collision():
    import json
    text = '{"parcel":"F4","parcel":"K7"}'
    print(json.loads(text))
    print(json.loads(text, object_pairs_hook=list))


def step_scope():
    used = {"r3"}
    for key in ("r3","r4"):
        print(key, key in used, "F4")


if __name__ == "__main__":
    steps = {'layers': step_layers, 'inner': step_inner, 'collision': step_collision, 'scope': step_scope}
    steps[sys.argv[1]]()
