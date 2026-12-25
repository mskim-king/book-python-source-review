# 이 장에서 자주 만나는 오류를 일부러 만들어 봅니다.
echo "--- ① 따옴표 없이 글자를 씀"
python3 -I -c 'print(안녕)'
echo "--- ② 이름이 숫자로 시작함"
python3 -I -c '1st = 1'
echo "--- ③ 대소문자가 다름"
python3 -I -c 'age = 1
print(Age)'
echo "--- ④ 글자와 숫자를 더함"
python3 -I -c 'print("나이: " + 29)'
