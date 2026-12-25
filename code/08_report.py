# 텍스트 보고서 자동으로 만들기 (가상 데이터)
import csv
from pathlib import Path

totals = {}
for file in sorted(Path("data").glob("sales_*.csv")):
    with open(file, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            amount = int(row["qty"]) * int(row["price"])
            totals[row["product"]] = totals.get(row["product"], 0) + amount

lines = ["[월간 매출 보고서 (가상 데이터)]", "-" * 24]
for product, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
    lines.append(f"{product:<6}{total:>10,}원")
lines.append("-" * 24)
lines.append(f"{'합계':<6}{sum(totals.values()):>10,}원")

report = "\n".join(lines) + "\n"
Path("practice_out").mkdir(exist_ok=True)
Path("practice_out/report.txt").write_text(report, encoding="utf-8")
print(report)
