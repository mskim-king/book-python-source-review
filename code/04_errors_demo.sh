# 이 장에서 자주 만나는 오류를 일부러 만들어 봅니다.
echo "--- ① 없는 번호로 꺼냄"
python3 -I -c 'fruits = ["사과", "배"]
print(fruits[5])'
echo "--- ② 없는 이름표로 꺼냄"
python3 -I -c 'person = {"이름": "민수"}
print(person["전화"])'
echo "--- ③ 튜플의 값을 바꾸려 함"
python3 -I -c 'point = (3, 4)
point[0] = 1'
