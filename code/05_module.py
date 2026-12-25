# import와 표준 라이브러리 맛보기
import math
import statistics
from collections import Counter
from datetime import date
from pathlib import Path

print(math.sqrt(16), math.pi)
print(statistics.mean([1, 2, 3, 4]))
print(date(2026, 12, 25).strftime("%Y-%m-%d"), date(2026, 12, 25).weekday())
print(Counter("가나가다가").most_common(1))
print(Path("폴더") / "파일.txt")
