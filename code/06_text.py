# 텍스트 파일 읽고 쓰기 (연습용 폴더 practice_out 에만 만듭니다)
from pathlib import Path

out = Path("practice_out")
out.mkdir(exist_ok=True)
memo = out / "memo.txt"

with open(memo, "w", encoding="utf-8") as f:
    f.write("첫째 줄\n")
    f.write("둘째 줄\n")

with open(memo, "a", encoding="utf-8") as f:
    f.write("셋째 줄(덧붙임)\n")

with open(memo, "r", encoding="utf-8") as f:
    text = f.read()
print(repr(text))

with open(memo, "r", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.strip())
