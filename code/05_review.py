# 할인 계산 모듈 가져다 쓰기 (가상 데이터)
import discount

prices = [12000, 3500, 800]
print(discount.apply_discount(12000, 0.1))
print(discount.total_after_discount(prices, 0.1))
print(discount.total_after_discount(prices, 0))
