"""할인 계산 모듈 (가상 연습)"""


def apply_discount(price, rate):
    """가격에서 할인율(0~1)만큼 깎은 값을 돌려줍니다."""
    return round(price * (1 - rate))


def total_after_discount(prices, rate):
    """가격 목록의 할인 후 합계를 돌려줍니다."""
    total = 0
    for price in prices:
        total += apply_discount(price, rate)
    return total


if __name__ == "__main__":
    print("직접 실행됨:", apply_discount(1000, 0.1))
