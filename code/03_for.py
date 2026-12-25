# for: 반복하기
fruits = ["사과", "배", "귤"]
for fruit in fruits:
    print(fruit)

for i in range(3):
    print("번호", i)

for i in range(1, 4):
    print(i, end=" ")
print()

total = 0
for n in range(1, 6):
    total += n
print("1부터 5까지 합:", total)

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)
