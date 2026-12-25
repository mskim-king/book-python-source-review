# CSV 합치기: 머리글이 같은지 확인하고 파일 이름 칸을 더합니다 (원본은 읽기만)
import csv
from pathlib import Path

files = sorted(Path("data").glob("sales_*.csv"))
rows = []
header = None
for file in files:
    with open(file, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        first = next(reader)
        if header is None:
            header = first
        elif first != header:
            raise ValueError(f"머리글이 다릅니다: {file.name}")
        for row in reader:
            rows.append(row + [file.name])

out = Path("practice_out")
out.mkdir(exist_ok=True)
with open(out / "merged.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header + ["source"])
    writer.writerows(rows)

print("파일", len(files), "개, 데이터 행", len(rows), "개")
print((out / "merged.csv").read_text(encoding="utf-8"))
