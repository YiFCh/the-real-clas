from workbench.tables import history


def actions(db,uid,since):
    return [row[2] for row in history(db,uid,since)]
