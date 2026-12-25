# 1월·2월 매출 CSV를 합쳐 상품별 합계를 만듭니다 (가상 데이터, 원본은 읽기만 함)
import csv
from pathlib import Path

totals = {}
for file in sorted(Path("data").glob("sales_*.csv")):
    with open(file, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            amount = int(row["qty"]) * int(row["price"])
            totals[row["product"]] = totals.get(row["product"], 0) + amount

out = Path("practice_out")
out.mkdir(exist_ok=True)
with open(out / "sales_all.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["product", "total"])
    for product, total in totals.items():
        writer.writerow([product, total])

print(totals)
print("전체:", sum(totals.values()))
