from workbench.approval import authorized


def allowed(draft, actor, active, now):
    return authorized(draft,draft,actor,now,active,True)
