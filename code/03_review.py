# 합계와 구구단 (가상 연습)
dan = 3
total = 0
for i in range(1, 10):
    result = dan * i
    total = total + result
    print(f"{dan} x {i} = {result}")
print(f"{dan}단의 합계: {total}")

even_sum = 0
for n in range(1, 101):
    if n % 2 == 0:
        even_sum += n
print("1~100 짝수의 합:", even_sum)
