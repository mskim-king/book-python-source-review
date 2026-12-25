# 함수 만들기
def greet(name):
    return f"안녕하세요, {name}님"


def add(a, b):
    return a + b


print(greet("민수"))
print(add(3, 4))
result = add(10, 20)
print(result)


def show(msg):
    print("출력:", msg)


r = show("안녕")
print(r)
