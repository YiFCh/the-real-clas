def hit(ranking,key):
    return key in [row[1] for row in ranking[:3]]
