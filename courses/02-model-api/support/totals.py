def summarize(rows):
    line = 0
    total = 0
    errors = []
    for row in rows:
        line = line + 1
        try:
            if row["state"] == "done":
                raw = row["minutes"]
                if not isinstance(raw, str):
                    raise ValueError("类型")
                if not raw.isdecimal():
                    raise ValueError("格式")
                total = total + int(raw)
        except KeyError:
            errors.append([line, "缺键"])
        except ValueError:
            errors.append([line, "坏数字"])
    return {"total": total, "errors": errors}


if __name__ == "__main__":
    rows = [{"state": "done", "minutes": "4"}, {}, {"state": "done", "minutes": "x"}]
    print(summarize(rows))
