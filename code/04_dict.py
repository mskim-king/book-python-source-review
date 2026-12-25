# 딕셔너리: 이름표로 담기 (가상 값)
person = {"이름": "민수", "나이": 29}
print(person["이름"])
person["나이"] = 30
person["부서"] = "기획"
print(person)
print(person.get("전화", "없음"))
for key, value in person.items():
    print(key, "→", value)
print("부서" in person)
del person["부서"]
print(len(person))
