# 작은 확인 코드: assert (가상 데이터)
def apply_discount(price, rate):
    if not 0 <= rate <= 1:
        raise ValueError("할인율은 0~1 사이여야 합니다")
    return round(price * (1 - rate))


assert apply_discount(1000, 0.1) == 900
assert apply_discount(1000, 0) == 1000
print("확인 통과")

try:
    apply_discount(12000, 10)
except ValueError as e:
    print("막힘:", e)
