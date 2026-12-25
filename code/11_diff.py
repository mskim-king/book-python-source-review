# 두 코드의 차이를 +/- 로 보여 줍니다
import difflib
from pathlib import Path

before = Path("ai_average.py").read_text(encoding="utf-8").splitlines()
after = Path("ai_average_fixed.py").read_text(encoding="utf-8").splitlines()
for line in difflib.unified_diff(before, after, "초안", "고친 코드", lineterm=""):
    print(line)
