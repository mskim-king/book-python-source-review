# 문법 한눈에: 이 책에서 쓴 문법을 한 파일에 모았습니다
name, age = "민수", 29                       # 변수 (02-2)
print(f"{name}님은 {age}살")                  # f-문자열 (02-4)
print(7 // 2, 7 % 2, 2 ** 3, round(2.675, 2))  # 숫자 연산 (02-3)

score = 72
if score >= 90:                              # 판단 (03-1)
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"
print(grade)

total = 0
for n in range(1, 4):                        # 반복 (03-2)
    total += n
print(total)

fruits = ["사과", "배"]                       # 리스트 (04-1)
fruits.append("귤")
person = {"이름": "민수", "나이": 29}         # 딕셔너리 (04-2)
print(fruits[-1], person["이름"], person.get("전화", "없음"))


def add(a, b=10):                            # 함수 (05-1, 05-2)
    return a + b


print(add(1), add(1, 2))

try:                                         # 오류 대비 (07-2)
    int("abc")
except ValueError:
    print("숫자가 아닙니다")

print([x * 2 for x in [1, 2, 3]])            # 리스트 한 줄로 만들기 (09-1)
