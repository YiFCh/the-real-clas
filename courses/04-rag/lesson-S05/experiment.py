scores={}
for key in ["A","B","A"]:
    scores[key]=scores.get(key,0)+1
print(sorted(scores.items()))
