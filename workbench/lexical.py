from workbench.policy import DOCS, DAY, visible


def split(text, width):
    pieces = []
    for start in range(0,len(text),width):
        pieces.append([start,text[start:start+width]])
    return pieces


def rank(question, rows):
    scores = []
    for row in rows:
        score = 0
        for term in ["退货","几天","运费","签收","未拆封",row["id"]]:
            if term in question and (term in row["text"] or term == row["id"]):
                score = score + 1
        if score:
            scores.append((score,row["id"]))
    return sorted(scores, reverse=True)


if __name__ == "__main__":
    rows = visible(DOCS,"north",DAY)
    print(split(rows[0]["text"],8))
    print(rank("退货运费",rows))
