class Card:
    color = "蓝"


class SmallCard(Card):
    size = 3


item = SmallCard()
print(item.color, item.size)
print(isinstance(item, Card))
