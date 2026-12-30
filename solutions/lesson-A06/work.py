def prefer(simple,team):
    if len(simple) != len(team):
        raise ValueError("题数不同")
    for old,new in zip(simple,team,strict=True):
        if old and not new:
            return False
    return sum(team)>sum(simple)
