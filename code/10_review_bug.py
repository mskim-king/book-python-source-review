# 결과를 JSON으로 내보내는 스크립트: 어디가 문제일까요? (가상 데이터)
import json

values = [10, 20, 30]
print("계산 중...")
print(json.dumps({"sum": sum(values)}))
