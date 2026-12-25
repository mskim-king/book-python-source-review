# 오류가 나는 코드: 어디가 문제일까요? (가상 데이터)
prices = ["1,200", "3500", "abc"]
total = 0
for text in prices:
    total += int(text)
print("합계:", total)
