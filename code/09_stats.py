# 요약 통계 구하기 (가상 데이터)
import csv
import statistics

with open("data/monthly_sales.csv", encoding="utf-8", newline="") as f:
    amounts = [int(row["amount"]) for row in csv.DictReader(f)]

print("행 수:", len(amounts))
print("합계:", sum(amounts))
print("평균:", round(statistics.mean(amounts), 1))
print("중앙값:", statistics.median(amounts))
print("최소·최대:", min(amounts), max(amounts))

small = [10, 11, 12, 13, 14]
with_outlier = small + [1000]
print("평균:", statistics.mean(small), "→", round(statistics.mean(with_outlier), 1))
print("중앙값:", statistics.median(small), "→", statistics.median(with_outlier))
