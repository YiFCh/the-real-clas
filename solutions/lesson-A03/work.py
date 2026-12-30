def usable(owner, actor, expires, now):
    return owner == actor and now < expires
