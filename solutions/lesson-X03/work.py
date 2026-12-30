def usable(rows):
    result = []
    for row in rows:
        if row[1].strip() not in ["待识别",""]:
            result.append(row)
    return result
