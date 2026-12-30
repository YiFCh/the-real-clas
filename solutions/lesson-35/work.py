def compare(before,after):
    up=down=0
    for a,b in zip(before,after,strict=True):
        if a and not b:
            down+=1
        elif b and not a:
            up+=1
    return [up,down]
