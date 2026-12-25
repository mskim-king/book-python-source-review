# CSV 읽고 쓰기 (가상 데이터)
import csv
from pathlib import Path

total = 0
with open("data/sales_jan.csv", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        print(row)
        total += int(row["qty"]) * int(row["price"])
print("1월 매출:", total)

out = Path("practice_out")
out.mkdir(exist_ok=True)
with open(out / "summary.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["month", "total"])
    writer.writerow(["jan", total])
print((out / "summary.csv").read_text(encoding="utf-8"))
