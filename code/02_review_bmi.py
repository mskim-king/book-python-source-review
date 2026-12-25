# 체질량지수(BMI) 계산기 (가상 값, 계산 연습용)
height_cm = 170
weight_kg = 65
height_m = height_cm / 100
bmi = weight_kg / (height_m ** 2)
print(f"키 {height_cm}cm, 몸무게 {weight_kg}kg")
print(f"BMI: {bmi:.1f}")
