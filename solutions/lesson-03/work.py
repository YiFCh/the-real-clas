books = [
    {"title": "风", "copies": 2, "pages": "10"},
    {"title": "云", "copies": 0, "pages": "7"},
    {"title": "风", "copies": 1, "pages": "13"},
]
titles = []
total = 0
for book in books:
    if book["copies"] > 0:
        titles.append(book["title"])
        total = total + int(book["pages"])
print(titles)
print(total)
