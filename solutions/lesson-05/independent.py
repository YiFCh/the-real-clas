def audit(rows):
    total = 0
    errors = []
    line = 0
    for row in rows:
        line = line + 1
        if not isinstance(row, dict):
            errors.append([line, "结构"])
        else:
            try:
                state = row["state"]
                if state == "done":
                    text = row["minutes"]
                    if not isinstance(text, str) or len(text) > 4:
                        errors.append([line, "格式"])
                    elif not text.isascii() or not text.isdecimal():
                        errors.append([line, "格式"])
                    elif int(text) > 1440:
                        errors.append([line, "超限"])
                    else:
                        total = total + int(text)
                elif state != "cancelled":
                    errors.append([line, "状态"])
            except KeyError:
                errors.append([line, "缺键"])
    return {"total": total, "errors": errors}
