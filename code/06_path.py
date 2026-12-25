# 경로와 폴더: pathlib
from pathlib import Path

p = Path("data") / "sales_jan.csv"
print(p)
print(p.name, p.stem, p.suffix, p.parent)
print(p.exists(), Path("data/없는파일.csv").exists())
print(Path("data").is_dir(), p.is_file())

for item in sorted(Path("data").glob("*.csv")):
    print(item.name)

new_dir = Path("practice_out") / "sub"
new_dir.mkdir(parents=True, exist_ok=True)
print(new_dir.exists())
