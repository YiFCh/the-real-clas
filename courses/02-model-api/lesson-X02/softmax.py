import math


def probabilities(scores, temperature):
    if not temperature > 0:
        raise ValueError("需要正温度")
    weights = []
    total = 0
    for score in scores:
        weight = math.exp(score / temperature)
        weights.append(weight)
        total = total + weight
    result = []
    for weight in weights:
        result.append(round(weight / total, 3))
    return result


print(probabilities([2, 1, 0], 1))
print(probabilities([2, 1, 0], 0.5))
