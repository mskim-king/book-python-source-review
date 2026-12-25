# print 디버깅: 평균이 이상합니다 (가상 데이터)
def average(nums):
    total = 0
    for n in nums:
        total += n
        print("  n =", n, "total =", total)
    count = len(nums) + 1
    print("  total =", total, "count =", count)
    return total / count


print("평균:", average([80, 90, 100]))
