# 리스트: 순서대로 담기
fruits = ["사과", "배", "귤"]
print(fruits)
print(fruits[0], fruits[-1])
print(len(fruits))
fruits.append("포도")
print(fruits)
fruits[1] = "복숭아"
print(fruits)
fruits.remove("귤")
print(fruits)
print("사과" in fruits)
print(fruits[1:3])

nums = [30, 10, 20]
print(sorted(nums), max(nums), min(nums), sum(nums))
nums.sort()
print(nums)
