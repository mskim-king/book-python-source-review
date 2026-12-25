# if: 조건에 따라 가르기 (가상 값)
score = 72
if score >= 90:
    print("A")
elif score >= 70:
    print("B")
else:
    print("C")
print(score >= 70, score == 72, score != 72)

age = 20
has_ticket = True
if age >= 19 and has_ticket:
    print("입장 가능")
if not has_ticket or age < 19:
    print("입장 불가")
