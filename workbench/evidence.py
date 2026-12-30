from workbench.policy import DAY, DOCS, visible


def validate(rows,shop,day,topic,answer):
    if not isinstance(answer,dict):
        return None
    group = []
    for row in visible(rows,shop,day):
        if row["topic"] == topic:
            group.append(row)
    if len(group)!=1:
        return None
    source = group[0]
    if answer.get("id") != source["id"]:
        return None
    if answer.get("quote") != source["text"]:
        return None
    return {"id":source["id"], "quote":source["text"]}


def suggestion(rows):
    if not rows:
        return {}
    return {"id":rows[0]["id"],"quote":rows[0]["text"]}


if __name__ == "__main__":
    print(validate(DOCS,"north",DAY,"退货",suggestion([DOCS[1]])))
    print(validate(DOCS,"north",DAY,"退货",suggestion([DOCS[2]])))
