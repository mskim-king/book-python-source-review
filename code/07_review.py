# 고친 코드: 쉼표를 지우고, 숫자가 아닌 값은 건너뛰며 알려 줍니다 (가상 데이터)
prices = ["1,200", "3500", "abc"]
total = 0
skipped = []
for text in prices:
    cleaned = text.replace(",", "")
    try:
        total += int(cleaned)
    except ValueError:
        skipped.append(text)
print("합계:", total)
print("건너뜀:", skipped)
