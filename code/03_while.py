# while과 break, continue
count = 3
while count > 0:
    print("남은 횟수:", count)
    count = count - 1
print("끝")

n = 0
while True:
    n += 1
    if n == 2:
        continue
    if n > 4:
        break
    print("n =", n)
