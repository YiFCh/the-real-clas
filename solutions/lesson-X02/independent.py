import math


def draw(scores, temperature, p, point):
    for value in [temperature, p, point]:
        if type(value) not in (int, float) or not math.isfinite(value):
            raise ValueError("参数必须是有限数")
    if not scores or not 0.1 <= temperature <= 5:
        raise ValueError("温度或分数")
    if not 0 < p <= 1 or not 0 <= point < 1:
        raise ValueError("截断或抽样点")
    weights = []
    for score in scores:
        weights.append(math.exp((score - scores[0]) / temperature))
    total = sum(weights)
    kept = []
    mass = 0.0
    for value in weights:
        kept.append(value)
        mass += value
        if mass >= p * total:
            break
    probabilities = []
    for value in kept:
        probabilities.append(value / mass)
    index = 0
    edge = 0.0
    for prob in probabilities:
        edge += prob
        if point < edge:
            return {"probabilities": probabilities, "index": index}
        index += 1
    return {"probabilities": probabilities, "index": len(kept) - 1}
