# 증가율이 이상한 분석: 어디가 틀렸을까요? (가상 데이터)
by_month = {"2026-01": 47200, "2026-02": 57800, "2026-03": 55300}
months = sorted(by_month)
for i in range(1, len(months)):
    previous = by_month[months[i - 1]]
    total = by_month[months[i]]
    rate = (total - previous) / total * 100
    print(months[i], f"{rate:+.1f}%")
