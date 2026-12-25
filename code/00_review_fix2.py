# 고쳐 보기 ②: 평균도 출력해 보기 (가상 데이터)
prices = [1200, 3500, 800]
total = 0
for price in prices:
    total = total + price
print("합계:", total)
print("평균:", total / len(prices))
