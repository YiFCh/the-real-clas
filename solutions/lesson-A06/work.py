def prefer(simple,team):
    for old,new in zip(simple,team,strict=True):
        if old and not new:
            return False
    return sum(team)>sum(simple)
