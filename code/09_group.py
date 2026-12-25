# 묶어 세기: 지역별·상품별·월별 합계 (가상 데이터)
import csv
from collections import Counter, defaultdict

with open("data/monthly_sales.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))

by_region = defaultdict(int)
by_product = defaultdict(int)
by_month = defaultdict(int)
for row in rows:
    amount = int(row["amount"])
    by_region[row["region"]] += amount
    by_product[row["product"]] += amount
    by_month[row["month"]] += amount

print(dict(by_region))
print(dict(by_product))
print(dict(by_month))
print(Counter(row["region"] for row in rows))
print(max(by_month, key=by_month.get))
