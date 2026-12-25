# 표로 보기: 월 × 지역 표 (표준 라이브러리만)
import csv
from collections import defaultdict

table = defaultdict(lambda: defaultdict(int))
with open("data/monthly_sales.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        table[row["month"]][row["region"]] += int(row["amount"])

print(f"{'월':<8}{'서울':>10}{'부산':>10}{'합계':>10}")
for month in sorted(table):
    seoul, busan = table[month]["서울"], table[month]["부산"]
    print(f"{month:<8}{seoul:>10,}{busan:>10,}{seoul + busan:>10,}")
