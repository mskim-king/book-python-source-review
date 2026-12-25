# 월별 매출 분석: 합계, 지난달 대비 증가율, 가장 좋았던 달 (가상 데이터)
import csv
from collections import defaultdict

by_month = defaultdict(int)
with open("data/monthly_sales.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        by_month[row["month"]] += int(row["amount"])

months = sorted(by_month)
previous = None
for month in months:
    total = by_month[month]
    if previous is None:
        print(f"{month} {total:>8,} (기준 달)")
    else:
        rate = (total - previous) / previous * 100
        print(f"{month} {total:>8,} ({rate:+.1f}%)")
    previous = total

best = max(by_month, key=by_month.get)
print("가장 좋았던 달:", best, f"{by_month[best]:,}")
