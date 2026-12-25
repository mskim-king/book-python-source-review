# 중첩 자료 읽기: JSON 모양 (가상 값)
import json

orders = [
    {"id": 1, "items": ["펜", "노트"], "price": 3500},
    {"id": 2, "items": ["가방"], "price": 12000},
]
print(orders[0]["items"][1])
for order in orders:
    print(order["id"], len(order["items"]), order["price"])

text = json.dumps(orders[0], ensure_ascii=False)
print(text)
print(type(text))
back = json.loads(text)
print(back["price"] + 1)
