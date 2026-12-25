# 변수의 범위
count = 0


def add_one():
    count = 1
    return count


print(add_one(), count)


def read_outer():
    return count + 10


print(read_outer())


def change_outer():
    global count
    count = count + 1


change_outer()
print(count)
