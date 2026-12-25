# 결과가 이상한 짝수 합: 어디가 틀렸을까요?
even_sum = 0
for n in range(1, 100):
    if n % 2 == 0:
        even_sum += n
print("1~100 짝수의 합:", even_sum)
