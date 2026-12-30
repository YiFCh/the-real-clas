def admit(who, key, seen, left):
    if who != ("lin","north"):
        return False
    if key in seen:
        return False
    return left > 0
