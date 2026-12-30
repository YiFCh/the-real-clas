def select(rows, ticket):
    result = []
    for row in rows:
        if row["ticket"] == ticket:
            text = row["text"].strip()
            if text:
                result.append(text)
    return result
