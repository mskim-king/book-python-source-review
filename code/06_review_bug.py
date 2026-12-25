# 결과 파일에 한 파일 분량만 남는 합치기: 어디가 틀렸을까요? (가상 데이터)
import csv
from pathlib import Path

out = Path("practice_out")
out.mkdir(exist_ok=True)
for file in sorted(Path("data").glob("sales_*.csv")):
    with open(file, encoding="utf-8", newline="") as src:
        rows = list(csv.reader(src))
    with open(out / "merged_bug.csv", "w", encoding="utf-8", newline="") as dst:
        csv.writer(dst).writerows(rows)

print((out / "merged_bug.csv").read_text(encoding="utf-8"))
