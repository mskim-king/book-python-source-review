# 그래프 그리기 맛보기: 글자로 그리는 막대그래프 (표준 라이브러리만)
import csv
from collections import defaultdict

by_month = defaultdict(int)
with open("data/monthly_sales.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        by_month[row["month"]] += int(row["amount"])

biggest = max(by_month.values())
for month in sorted(by_month):
    value = by_month[month]
    bar = "█" * round(value / biggest * 20)
    print(f"{month} {bar} {value:,}")
