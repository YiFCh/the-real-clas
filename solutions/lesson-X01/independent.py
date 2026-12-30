import copy


def handoff(rows, session):
    result = []
    for row in rows:
        if row["session"] == session and row["public"]:
            note = {"body": row["body"], "tags": copy.deepcopy(row["tags"])}
            result.append(note)
    return result
