# 이 장에서 자주 만나는 오류를 일부러 만들어 봅니다.
echo "--- ① 인자를 빠뜨림"
python3 -I -c 'def add(a, b):
    return a + b
print(add(1))'
echo "--- ② 함수 안의 이름을 밖에서 씀"
python3 -I -c 'def f():
    inner = 1
f()
print(inner)'
echo "--- ③ 값을 바꾸려다 이름이 꼬임"
python3 -I -c 'n = 1
def f():
    n = n + 1
f()'
