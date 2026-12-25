# 입력(표준 입력)·출력(표준 출력)·로그(표준 오류) 나누기
import json
import sys

try:
    data = json.load(sys.stdin)
    numbers = data["numbers"]
except (json.JSONDecodeError, KeyError) as e:
    print("입력 오류:", type(e).__name__, file=sys.stderr)
    sys.exit(1)

print("계산 중...", file=sys.stderr)
print(json.dumps({"count": len(numbers), "sum": sum(numbers)}, ensure_ascii=False))
