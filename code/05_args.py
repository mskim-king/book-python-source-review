# 인자와 반환값
def price_with_tax(price, rate=0.1):
    return round(price * (1 + rate))


print(price_with_tax(1000))
print(price_with_tax(1000, 0.05))
print(price_with_tax(rate=0.2, price=1000))


def min_max(values):
    return min(values), max(values)


low, high = min_max([30, 10, 20])
print(low, high)


def total(*nums):
    return sum(nums)


print(total(1, 2, 3))
