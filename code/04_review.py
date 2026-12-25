# 장바구니 합계 (가상 데이터)
cart = [
    {"name": "펜", "price": 1200, "qty": 3},
    {"name": "노트", "price": 3500, "qty": 2},
    {"name": "가방", "price": 12000, "qty": 1},
]
total = 0
for item in cart:
    subtotal = item["price"] * item["qty"]
    total += subtotal
    print(f'{item["name"]}: {item["price"]} x {item["qty"]} = {subtotal}')
print("합계:", total)
