def clause(key, shop, start, end, topic, text):
    return {"id":key, "shop":shop, "start":start, "end":end,
            "topic":topic, "text":text}


DOCS = [
    clause("N1","north","2025-01-01","2026-01-01","退货","未拆封商品签收后3天内可退货。"),
    clause("N2","north","2026-01-01","2027-01-01","退货","未拆封商品签收后7天内可退货。"),
    clause("N3","north","2026-01-01","2027-01-01","运费","退货运费由买家承担。"),
    clause("S1","south","2026-01-01","2027-01-01","退货","未拆封商品签收后14天内可退货。"),
]
DAY = "2026-06-01"


def visible(docs, shop, day):
    result = []
    for d in docs:
        if d["shop"] == shop:
            if d["start"] <= day < d["end"]:
                result.append(d)
    return result


if __name__ == "__main__":
    for d in visible(DOCS,"north",DAY):
        print(d["id"],d["text"])
